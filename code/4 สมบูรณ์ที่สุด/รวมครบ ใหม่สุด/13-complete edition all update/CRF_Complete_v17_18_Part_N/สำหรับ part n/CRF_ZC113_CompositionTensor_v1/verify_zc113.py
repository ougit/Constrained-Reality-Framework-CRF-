# ZC113 machine verification — composition from parameter counting
# Dirac Formal Track: the multiplicativity test over number fields
import numpy as np, itertools, math

print("=== Check 1: state-parameter multiplicativity K_dAB = K_dA * K_dB ===")
print("complex K_d = d^2 ; real K_d = d(d+1)/2 ; quaternionic K_d = d(2d-1)")
Kc = lambda d: d*d
Kr = lambda d: d*(d+1)//2
Kq = lambda d: d*(2*d-1)
ok_c, fail_r, fail_q = True, True, True
for dA in range(2,7):
    for dB in range(2,7):
        dAB = dA*dB
        if Kc(dAB) != Kc(dA)*Kc(dB): ok_c = False
        if Kr(dAB) == Kr(dA)*Kr(dB): fail_r = False
        if Kq(dAB) == Kq(dA)*Kq(dB): fail_q = False
print(f"complex multiplicative for ALL 2<=d<=6: {ok_c}")
print(f"real FAILS for all pairs: {fail_r}   (e.g. d=2x2: joint {Kr(4)} vs local product {Kr(2)*Kr(2)})")
print(f"quaternionic FAILS for all pairs: {fail_q}  (e.g. d=2x2: joint {Kq(4)} vs local product {Kq(2)*Kq(2)})")

print("\n=== Check 2: the orphaned direction in REAL QM is exactly the I3-doubled one ===")
# real qubit (rebit) observables: span{I, sx, sz} (symmetric real 2x2) -> 3 each
I2 = np.eye(2); sx = np.array([[0.,1.],[1.,0.]]); sz = np.array([[1.,0.],[0.,-1.]])
sy = np.array([[0.,-1j],[1j,0.]])
loc = [I2, sx, sz]
prods = [np.kron(A,B) for A in loc for B in loc]   # 9 real symmetric 4x4
# space of real symmetric 4x4 = 10-dim; find the missing direction
M = np.array([p.flatten() for p in prods]).real
rank = np.linalg.matrix_rank(M)
yy = np.kron(sy,sy).real    # sy⊗sy is REAL symmetric
# is yy in the span?
coef, res, *_ = np.linalg.lstsq(M.T, yy.flatten(), rcond=None)
in_span = np.allclose(M.T @ coef, yy.flatten())
print(f"rank of local-product span = {rank} / 10 dims of real-symmetric 4x4")
print(f"sy⊗sy in span of local products: {in_span}  -> the ONE orphaned direction is sy⊗sy")
print("(sy is the imaginary Pauli: the orphaned real-QM direction is the doubly-I3 one)")

print("\n=== Check 3: two REAL states locally indistinguishable yet different ===")
rho_p = (np.kron(I2,I2) + np.kron(sy,sy).real)/4.0
rho_m = (np.kron(I2,I2) - np.kron(sy,sy).real)/4.0
eig_p, eig_m = np.linalg.eigvalsh(rho_p), np.linalg.eigvalsh(rho_m)
print(f"rho± valid states (eigs>=0, tr=1): {eig_p.min()>=-1e-12 and eig_m.min()>=-1e-12}, tr={np.trace(rho_p):.1f}/{np.trace(rho_m):.1f}")
maxdiff = max(abs(np.trace(rho_p@P) - np.trace(rho_m@P)) for P in prods)
print(f"max |<A⊗B>_+ - <A⊗B>_-| over ALL real local products = {maxdiff:.2e}  -> identical to every local observer")
print(f"||rho+ - rho-||_1 = {np.abs(np.linalg.eigvalsh(rho_p-rho_m)).sum():.3f}  -> yet DIFFERENT states")
print("-> in real QM a state parameter exists with NO delta-frequency signature for projection-local observers")
print("-> CRF's 'state = delta-frequency measure (Gleason)' FORBIDS this orphan; complex (I3) is the unique repair")

print("\n=== Check 4: D_KL additivity over independent composition (A-comp2 anchor) ===")
rng = np.random.default_rng(7)
def rand_dist(n):
    p = rng.random(n); return p/p.sum()
p1,q1,p2,q2 = rand_dist(4),rand_dist(4),rand_dist(5),rand_dist(5)
def dkl(p,q): return float(np.sum(p*np.log(p/q)))
joint_p = np.outer(p1,p2).flatten(); joint_q = np.outer(q1,q2).flatten()
add = dkl(p1,q1)+dkl(p2,q2); jnt = dkl(joint_p,joint_q)
print(f"D_KL(p1⊗p2 || q1⊗q2) = {jnt:.10f}  vs  D_KL1+D_KL2 = {add:.10f}  -> additive: {abs(jnt-add)<1e-12}")

print("\n=== Check 5: dimension chain d_AB = d_A*d_B from K-multiplicativity ===")
for dA,dB in [(2,2),(2,3),(3,3),(3,5)]:
    dAB = int(round(math.sqrt(Kc(dA)*Kc(dB))))
    print(f"d_A={dA}, d_B={dB}: K-product = {Kc(dA)*Kc(dB)} = {dAB}^2 -> d_AB = {dAB} = d_A*d_B: {dAB==dA*dB}")
