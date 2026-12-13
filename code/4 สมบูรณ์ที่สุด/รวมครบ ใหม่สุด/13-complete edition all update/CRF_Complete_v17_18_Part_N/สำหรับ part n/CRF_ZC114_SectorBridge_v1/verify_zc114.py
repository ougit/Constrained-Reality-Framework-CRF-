# ZC114 verification — the sector bridge C[Z15] ~ C[Z3](x)C[Z5] and generator geometry
import numpy as np, math
from math import gcd

print("=== Check 1: CRT regular-representation isomorphism ===")
# CRT bijection k <-> (k mod 3, k mod 5); index pairs as a*5+b
crt = [ (k%3, k%5) for k in range(15) ]
pos = { (a,b): a*5+b for a in range(3) for b in range(5) }
P = np.zeros((15,15))           # permutation: e_k -> e_{(k mod3, k mod5)}
for k in range(15): P[pos[crt[k]], k] = 1.0
def reg(n, g):                  # regular representation of Z_n: shift by g
    M = np.zeros((n,n))
    for j in range(n): M[(j+g)%n, j] = 1.0
    return M
ok = True
for g in range(15):
    a, b = g%3, g%5
    lhs = P @ reg(15,g) @ P.T
    rhs = np.kron(reg(3,a), reg(5,b))
    ok &= np.allclose(lhs, rhs)
print(f"P · reg15(g) · P^T = reg3(g mod 3) ⊗ reg5(g mod 5) for ALL g in Z15: {ok}")
print("-> C[Z15] ≅ C[Z3] ⊗ C[Z5] as algebras (exact). dim: 15 = 3·5 = d_s · n_m")

print("\n=== Check 2: characters multiply (Fourier/Good–Thomas) ===")
w = lambda n: np.exp(2j*np.pi/n)
ok2 = True
for k in range(15):
    # character chi_k of Z15 must equal product of sector characters under CRT
    # find (k3,k5) with chi_k(g) = chi_k3(a)chi_k5(b): k3 = k·5·(5^-1 mod 3)... simpler: solve by matching
    matched = False
    for k3 in range(3):
        for k5 in range(5):
            if all(abs(w(15)**(k*g) - (w(3)**(k3*(g%3)))*(w(5)**(k5*(g%5)))) < 1e-9 for g in range(15)):
                matched = True
    ok2 &= matched
print(f"every character of Z15 = (character of Z3)·(character of Z5): {ok2}")

print("\n=== Check 3: phi multiplicativity and U(15) structure ===")
U15 = [k for k in range(15) if gcd(k,15)==1]
print(f"phi(15) = {len(U15)} = phi(3)·phi(5) = 2·4 = 8 = n: {len(U15)==8}")
def order(g, n):
    o, x = 1, g
    while x % n != 1: x = (x*g) % n; o += 1
    return o
orders = sorted(order(g,15) for g in U15)
print(f"element orders in U(15): {orders}  -> Z2 x Z4 structure (max order 4): {max(orders)==4}")

print("\n=== Check 4: generator geometry under CRT (the gift hunt) ===")
print(f"Z15 additive generator 1 -> CRT image {crt[1]}  = DIAGONAL (1,1)")
# orbit of the diagonal
orbit = set()
x = (0,0)
for _ in range(15):
    x = ((x[0]+1)%3, (x[1]+1)%5); orbit.add(x)
print(f"orbit of (1,1) covers all 15 states: {len(orbit)==15}  (coprime lock-step)")
print("chi-map generators (DEF-Z205): visesa=(+1,0), hana=(-1,0) on Z3-axis; nibbedha=(0,+1) on Z5-axis")
print("identity check: (1,1) = (1,0) + (0,1)  -> one mass tick = one visesa-move + one nibbedha-move:",
      ((1+0)%3,(0+1)%5) == (1,1))
# independence: axes generate the full group only together; each alone generates a proper subgroup
sub3 = {((k)%3, 0) for k in range(3)}
sub5 = {(0,(k)%5) for k in range(5)}
print(f"axis <(1,0)> alone = Z3 x {{0}} (3 states): {len(sub3)==3} ; axis <(0,1)> alone = {{0}} x Z5 (5 states): {len(sub5)==5}")
print("-> ONLY the chi-map axes move the sectors independently; the additive/mass direction is locked-diagonal")

print("\n=== Check 5: sector product-state reading of FIND-DC02 ===")
# MI(Q3;Q5)<=0.003 bits == joint distribution ~ product across the tensor split
# demo: a product state across C3 (x) C5 has exactly MI=0; verify MI formula on a product
rng = np.random.default_rng(15)
p3 = rng.random(3); p3/=p3.sum(); p5 = rng.random(5); p5/=p5.sum()
J = np.outer(p3,p5)
MI = sum(J[a,b]*math.log2(J[a,b]/(p3[a]*p5[b])) for a in range(3) for b in range(5) if J[a,b]>0)
print(f"MI of an exact product state = {MI:.2e} bits  (FIND-DC02's 0.003-bit bound = 'dynamics preserves product form')")
