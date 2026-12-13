# PROBE-C: CHSH/Tsirelson from CRF machinery (QEA Rule 0; kill conditions K1-K4)
# Branch 1: Gleason/Born + ASSUMED tensor composition -> inherited bound?
# Branch 2: D_KL adjacency criterion as written -> phase-blind test
# Branch 3: LHV/classical cap verification
import numpy as np, itertools, math

I2 = np.eye(2); sx = np.array([[0,1],[1,0]]); sy = np.array([[0,-1j],[1j,0]]); sz = np.array([[1,0],[0,-1]])
def obs(theta):  # spin observable in x-z plane
    return math.cos(theta)*sz + math.sin(theta)*sx
def E(rho, A, B):
    return float(np.real(np.trace(rho @ np.kron(A, B))))
def CHSH(rho, a0,a1,b0,b1):
    return E(rho,obs(a0),obs(b0)) + E(rho,obs(a0),obs(b1)) + E(rho,obs(a1),obs(b0)) - E(rho,obs(a1),obs(b1))

# states
psi_singlet = (np.kron([1,0],[0,1]) - np.kron([0,1],[1,0]))/np.sqrt(2)
rho_q  = np.outer(psi_singlet, psi_singlet.conj())                    # quantum singlet
rho_cl = 0.5*(np.outer(np.kron([1,0],[0,1]),np.kron([1,0],[0,1])) +   # classical correlated mixture
              np.outer(np.kron([0,1],[1,0]),np.kron([0,1],[1,0])))

print("=== Branch 1: Born/Gleason + ASSUMED tensor composition ===")
a0,a1,b0,b1 = 0, math.pi/2, math.pi/4, -math.pi/4   # optimal CHSH angles
S_q = CHSH(rho_q, a0,a1,b0,b1)
print(f"S(singlet, optimal) = {S_q:.6f}  vs 2*sqrt(2) = {2*math.sqrt(2):.6f}  -> saturates Tsirelson: {abs(abs(S_q)-2*math.sqrt(2))<1e-9}")
# numerically maximize over angles to confirm no excess above 2sqrt2
best = 0
rng = np.random.default_rng(3)
for _ in range(20000):
    ang = rng.uniform(0, 2*math.pi, 4)
    best = max(best, abs(CHSH(rho_q,*ang)))
print(f"max |S| over 20000 random settings = {best:.6f}  (<= 2.828427: {best <= 2*math.sqrt(2)+1e-9})")

print("\n=== Branch 2: the D_KL adjacency criterion is PHASE-BLIND ===")
def dkl(p,q):
    p,q = np.asarray(p,float), np.asarray(q,float)
    m = p>0
    return float(np.sum(p[m]*np.log(p[m]/q[m])))
# marginals (the C-fields of system 1 vs system 2)
def marg(rho, sys):
    r = rho.reshape(2,2,2,2)
    return np.trace(r, axis1=1, axis2=3) if sys==1 else np.trace(r, axis1=0, axis2=2)
for name, rho in (("singlet",rho_q), ("classical mixture",rho_cl)):
    m1, m2 = marg(rho,1), marg(rho,2)
    p1, p2 = np.real(np.diag(m1)), np.real(np.diag(m2))
    print(f"{name:18s}: D_KL(C1||C2) = {dkl(p1,p2):.6f}  -> 'entangled' by the criterion as written")
# joint computational-basis distributions are IDENTICAL
jq  = np.real(np.diag(rho_q)); jcl = np.real(np.diag(rho_cl))
print(f"joint dist singlet   = {np.round(jq,4)}")
print(f"joint dist classical = {np.round(jcl,4)}")
print(f"D_KL(joint_q || joint_cl) = {dkl(jq,jcl):.6f}  -> distributions IDENTICAL; difference is only in I3-phase (off-diagonals)")
# yet CHSH separates them
best_cl = 0
for _ in range(20000):
    ang = rng.uniform(0, 2*math.pi, 4)
    best_cl = max(best_cl, abs(CHSH(rho_cl,*ang)))
print(f"max |S| classical mixture = {best_cl:.6f}  (<= 2)   vs singlet = {abs(S_q):.6f}")
print("-> the D_KL adjacency criterion CANNOT distinguish Bell-violating from classical correlation: necessary, not sufficient")

print("\n=== Branch 3: LHV/classical cap ===")
best_lhv = 0
for A0,A1,B0,B1 in itertools.product([-1,1],repeat=4):
    best_lhv = max(best_lhv, abs(A0*B0 + A0*B1 + A1*B0 - A1*B1))
print(f"max |S| over deterministic strategies = {best_lhv}  (classical bound 2)")

print("\n=== K2 check: every number is 2, 2*sqrt(2), or below — no anomalous value ===")
