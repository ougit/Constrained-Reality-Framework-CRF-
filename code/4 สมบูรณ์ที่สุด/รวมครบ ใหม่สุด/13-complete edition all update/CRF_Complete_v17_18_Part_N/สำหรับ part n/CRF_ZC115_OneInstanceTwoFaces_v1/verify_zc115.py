# ZC115 verification — instance identification + relabeling invariance
import numpy as np, math
from math import gcd

print("=== Check 1: subgroup lattice of Z15 and ZC101's chain ===")
# subgroups of Z15 = divisors of 15
divs = [d for d in range(1,16) if 15%d==0]
print(f"subgroup orders of Z15: {divs}")
chain = [15,5,3]
RH = [15//h for h in chain]
import functools
prod = functools.reduce(lambda a,b:a*b, RH)
print(f"ZC101 chain |H| in {chain} ⊂ lattice: {all(h in divs for h in chain)}; prod R_H = prod{RH} = {prod} = |Z15|: {prod==15}")

print("\n=== Check 2: automorphism invariance of the diagonal/axis split ===")
U15 = [u for u in range(15) if gcd(u,15)==1]
ax_ok, diag_ok = True, True
for u in U15:
    u3, u5 = u%3, u%5
    # automorphism x -> ux maps axis (a,0) -> (u3*a, 0): stays axis; (0,b) -> (0, u5*b): stays axis
    ax_ok &= (u3 != 0) and (u5 != 0)   # needed so axes map to axes bijectively
    # generator 1 -> u: CRT image (u3,u5), both nonzero?
    diag_ok &= (u3 != 0) and (u5 != 0)
print(f"every u in U(15) has (u mod 3, u mod 5) both nonzero: {diag_ok}")
print("-> every automorphism maps axes to axes AND every additive generator has BOTH sector components nonzero")
print("-> 'mass generator moves both sectors; chi-axes move one' is Aut-invariant")

print("\n=== Check 3: any element with a zero component generates a PROPER subgroup ===")
def gen_order(a,b):
    return math.lcm(3 if a%3 else 1, 5 if b%5 else 1) if (a%3 or b%5) else 1
import math
bad = [(a,b) for a in range(3) for b in range(5) if (a==0 or b==0)]
print("orders of axis-type elements:", sorted({gen_order(a,b) for (a,b) in bad}), "-> never 15")
full = [(a,b) for a in range(3) for b in range(5) if a!=0 and b!=0]
print("orders of both-nonzero elements:", sorted({gen_order(a,b) for (a,b) in full}), "-> always 15 (all are generators)")

print("\n=== Check 4: Pontryagin duality maps sector axes to sector axes ===")
# pairing <(k3,k5),(a,b)> = exp(2pi i (k3 a/3 + k5 b/5))
# annihilator of axis Z3x{0} = characters trivial on it = {(0,k5)} = the dual 5-axis
w3, w5 = np.exp(2j*np.pi/3), np.exp(2j*np.pi/5)
def pair(k3,k5,a,b): return (w3**(k3*a))*(w5**(k5*b))
ann3 = [(k3,k5) for k3 in range(3) for k5 in range(5)
        if all(abs(pair(k3,k5,a,0)-1)<1e-12 for a in range(3))]
ann5 = [(k3,k5) for k3 in range(3) for k5 in range(5)
        if all(abs(pair(k3,k5,0,b)-1)<1e-12 for b in range(5))]
print(f"annihilator of 3-axis = {{(0,k5)}}: {sorted(ann3)==[(0,k) for k in range(5)]}")
print(f"annihilator of 5-axis = {{(k3,0)}}: {sorted(ann5)==[(k,0) for k in range(3)]}")
print("-> duality G <-> G^ exchanges the two axes as wholes; never mixes a 3-axis into a 5-axis")
print("-> the diagonal/axis picture is invariant under G ~ G^ relabeling (generator choice)")

print("\n=== Check 5: DEF-Z203 collapse consistency ===")
# (g mod 3, g mod 5) phase action composes as a single Z15 rotation: action(g)action(h)=action(g+h)
ok = True
for g in range(15):
    for h in range(15):
        lhs3 = np.exp(2j*np.pi*((g%3)+(h%3))/3); rhs3 = np.exp(2j*np.pi*(((g+h)%15)%3)/3)
        lhs5 = np.exp(2j*np.pi*((g%5)+(h%5))/5); rhs5 = np.exp(2j*np.pi*(((g+h)%15)%5)/5)
        ok &= abs(lhs3-rhs3)<1e-12 and abs(lhs5-rhs5)<1e-12
print(f"phase action is a true Z15 representation (action(g)action(h)=action(g+h) for all 225 pairs): {ok}")
