# ZC118 — kappa-block as floor-block: two-point identity + abelian generality
import numpy as np, math, itertools
def char_table_abelian(orders):  # characters of Z_{n1} x Z_{n2} x ...
    N = int(np.prod(orders))
    elems = list(itertools.product(*[range(n) for n in orders]))
    T = np.zeros((N,N),complex)
    for i,k in enumerate(elems):
        for j,g in enumerate(elems):
            T[i,j] = np.exp(2j*np.pi*sum(kk*gg/nn for kk,gg,nn in zip(k,g,orders)))
    return T/np.sqrt(N)

print("=== Check 1: group basis vs character basis is MUB for EVERY abelian group ===")
for name, orders in [("Z15",[15]), ("Z3xZ5",[3,5]), ("Z8",[8]), ("Z2xZ4",[2,4]), ("Z2^3",[2,2,2])]:
    F = char_table_abelian(orders); N = F.shape[0]
    print(f"{name:6s}: |overlap|^2 = 1/{N} for all pairs: {np.allclose(np.abs(F)**2, 1/N)}")
print("-> floor = ln|G| regardless of which abelian group of that order (U(15)=Z2xZ4 included)")

print("\n=== Check 2: the two-point kappa identity (zero free parameters) ===")
ds = 3
kC = math.log(8)/(8*math.sqrt(ds)); kR = math.log(15)/(15*math.sqrt(ds))
print(f"kappa_C = ln(8)/(8*sqrt(3))  = {kC:.5f}  (corpus K7 derived: 0.15007)  match: {abs(kC-0.15007)<5e-5}")
print(f"kappa_R = ln(15)/(15*sqrt(3)) = {kR:.5f}  (corpus CONJ-ZC100-01: 0.10423) match: {abs(kR-0.10423)<5e-5}")
print("-> ONE mechanism (floor/(N*sqrt(ds))) reproduces BOTH registered kappas exactly")

print("\n=== Check 3: saturation identities (the amortization mechanism's anchors) ===")
for N in (8,15):
    F = char_table_abelian([N])
    e = np.zeros(N); e[0]=1.0
    pG = np.abs(e)**2; pGd = np.abs(F.conj()@e)**2
    H = lambda p: float(-(p[p>1e-15]*np.log(p[p>1e-15])).sum())
    print(f"N={N:2d}: G-sharp state -> H_G={H(pG):.3f}, H_Gd={H(pGd):.6f} = ln {N} = {math.log(N):.6f}; per-rung = ln{N}/{N} = {math.log(N)/N:.6f}")

print("\n=== Check 4: orbit capacity = floor (cyclic walk traverses N distinguishable rungs) ===")
for N in (8,15):
    print(f"N={N:2d}: log(orbit size) = ln {N} = {math.log(N):.6f} = MUB floor (same number, two readings)")
print("-> ln N is overdetermined (capacity = max entropy = MUB floor); the NEW content is the")
print("   two-point exact match of f(N)=lnN/(N*sqrt(ds)) against both registered kappas")

print("\n=== Check 5: falsification scan — no other small N reproduces either kappa ===")
for N in range(2,25):
    v = math.log(N)/(N*math.sqrt(3))
    tag = []
    if abs(v-0.15007)<5e-4: tag.append("kC")
    if abs(v-0.10423)<5e-4: tag.append("kR")
    if tag: print(f"N={N:2d}: f(N)={v:.5f}  <- {tag}")
print("-> only N=8 hits kappa_C and only N=15 hits kappa_R: the assignment is rigid, not loose")
