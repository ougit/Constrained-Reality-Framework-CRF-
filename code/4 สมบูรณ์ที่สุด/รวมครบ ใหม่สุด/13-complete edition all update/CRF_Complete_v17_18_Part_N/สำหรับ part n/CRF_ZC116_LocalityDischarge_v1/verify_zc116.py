# ZC116 verification — (1) all registered Z15 operations are product-form ->
# sector entanglement no-go; (2) local tomography holds over C (zero orphans)
# and fails over R on the actual 3x5 matter split; random-sequence MI test.
import numpy as np, math
from math import gcd
rng = np.random.default_rng(15)

def shift(n):  # cyclic shift X_n on C[Z_n]
    M = np.zeros((n,n)); 
    for j in range(n): M[(j+1)%n, j] = 1.0
    return M
def phase(n,g):  # Z_n phase rotation e^{2pi i g k/n} ... sector rotation acts as scalar on charge-g eigenspace; use clock op
    return np.diag([np.exp(2j*np.pi*g*k/n) for k in range(n)])

X3, X5 = shift(3), shift(5)
I3, I5 = np.eye(3), np.eye(5)

print("=== Check 1: ALL registered operation families are product-form on C3 (x) C5 ===")
# (a) mass additive walk: X15 ~ X3 (x) X5 (ZC114 Check 1, re-verified)
crt = [(k%3,k%5) for k in range(15)]; pos = {p:p[0]*5+p[1] for p in crt}
P = np.zeros((15,15))
for k in range(15): P[pos[crt[k]],k]=1.0
X15 = shift(15)
a = np.allclose(P@X15@P.T, np.kron(X3,X5))
# (b) chi axes: visesa = X3 (x) I, nibbedha = I (x) X5 (product by construction)
# (c) sector phase rotations (DEF-Z203): diag product
g = 7
ph = np.kron(phase(3,g%3), phase(5,g%5))   # product by construction
# (d) U(15) coupling action: k -> u*k permutation ~ perm3 (x) perm5
def umap(n,u):
    M = np.zeros((n,n))
    for j in range(n): M[(u*j)%n, j] = 1.0
    return M
b = all(np.allclose(P@umap(15,u)@P.T, np.kron(umap(3,u%3), umap(5,u%5)))
        for u in range(15) if gcd(u,15)==1)
print(f"(a) additive walk X15 = X3⊗X5 under CRT: {a}")
print(f"(b) chi axes product-form: by construction (X3⊗I, I⊗X5)")
print(f"(c) sector phases product-form: by construction (DEF-Z203)")
print(f"(d) all 8 U(15) couplings = perm3 ⊗ perm5: {b}")

print("\n=== Check 2: product operations cannot entangle (Schmidt-rank preservation) ===")
def schmidt_rank(psi, tol=1e-10):
    s = np.linalg.svd(psi.reshape(3,5), compute_uv=False)
    return int(np.sum(s > tol))
ops = [np.kron(X3,X5), np.kron(X3,I5), np.kron(I3,X5), ph] + \
      [np.kron(umap(3,u%3),umap(5,u%5)) for u in (2,4,7,8,11,13,14)]
psi = np.kron(rng.normal(size=3)+1j*rng.normal(size=3), rng.normal(size=5)+1j*rng.normal(size=5))
psi /= np.linalg.norm(psi)
ranks = set()
state = psi.copy()
for t in range(2000):
    state = ops[rng.integers(len(ops))] @ state
    state /= np.linalg.norm(state)
    ranks.add(schmidt_rank(state))
print(f"Schmidt rank after 2000 random registered ops from product start: {ranks} (1 = product, always)")
ent = ranks=={1}
print(f"-> NO registered sequence entangles the sectors: {ent}")

print("\n=== Check 3: contrast — a generic NON-product unitary entangles immediately ===")
H = rng.normal(size=(15,15)) + 1j*rng.normal(size=(15,15)); H = (H+H.conj().T)/2
import scipy.linalg as sla
U = sla.expm(1j*0.3*H)
print(f"Schmidt rank after one generic non-product unitary: {schmidt_rank(U@psi)} (>1)")

print("\n=== Check 4: local tomography over C on the ACTUAL split (3x5): zero orphans ===")
def herm_basis(d):
    B = []
    for i in range(d):
        E = np.zeros((d,d),complex); E[i,i]=1; B.append(E)
    for i in range(d):
        for j in range(i+1,d):
            E = np.zeros((d,d),complex); E[i,j]=E[j,i]=1; B.append(E)
            F = np.zeros((d,d),complex); F[i,j]=-1j; F[j,i]=1j; B.append(F)
    return B
BA, BB = herm_basis(3), herm_basis(5)
M = np.array([np.kron(A,B).flatten() for A in BA for B in BB])
rank_c = np.linalg.matrix_rank(M)
print(f"span of local products over C: rank {rank_c} / 225 = (15)^2 full: {rank_c==225} -> ZERO orphaned directions")

print("\n=== Check 5: the same split over R: 30 orphaned directions ===")
def sym_basis(d):
    B = []
    for i in range(d):
        E = np.zeros((d,d)); E[i,i]=1; B.append(E)
    for i in range(d):
        for j in range(i+1,d):
            E = np.zeros((d,d)); E[i,j]=E[j,i]=1; B.append(E)
    return B
SA, SB = sym_basis(3), sym_basis(5)   # 6 and 15
MR = np.array([np.kron(A,B).flatten() for A in SA for B in SB])
rank_r = np.linalg.matrix_rank(MR)
joint_r = 15*16//2
print(f"real local-product span: rank {rank_r} (= 6*15 = 90) vs joint real-symmetric dim {joint_r}")
print(f"-> orphaned real directions on the matter split: {joint_r - rank_r} = 30")
print("-> if the field were R, the matter split would hide 30 state parameters from every local observer;")
print("   over the corpus-derived C (I3), it hides NONE. Consistency selects C.")
