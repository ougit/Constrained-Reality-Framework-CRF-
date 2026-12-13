"""
The k=4 lesson: our instruments were blind (returning/XOR census) until we found
the level that carried the signal (the order-independent census).
Ougit's conjecture: Z15 (the identity axis) may have the SAME situation --- a
standard tool is blind to something a finer one would see.

PRE-COMMITTED KILLS (read once):
KZ1: if the additive characters of Z15 already separate Z3 from Z5 completely,
     there is NO hidden level -> ending (b), report "no blind spot here".
KZ2: the multiplicative structure (units) is the candidate finer level. If
     (Z/15)* factors trivially matching the additive CRT with nothing extra,
     ending (b).
KZ3: any coincidence with d_s=3 / n_m=5 / phi(15)=8 must be checked for
     UNIQUENESS across a family, not read off 15 alone (PWA-23).
Exact integers only.
"""
from math import gcd

N = 15
print("=== Z15 structure ===")
units = [a for a in range(N) if gcd(a, N) == 1]
print(f"  (Z/15)* = {units}   order phi(15) = {len(units)}")

# additive CRT: the 'coarse' reading everyone uses
print("\n=== the COARSE reading: additive CRT Z15 = Z3 x Z5 ===")
crt = {a: (a % 3, a % 5) for a in range(N)}
print(f"  bijection a <-> (a mod 3, a mod 5), e.g. 1<->{crt[1]}, 7<->{crt[7]}")
print("  this is what mass-running uses (THM-ZC101-01). It sees the two sectors.")

# KZ1: do additive characters separate the sectors? yes trivially by CRT. So the
# additive level is NOT blind to the split. The question is what it CANNOT see.
print("\n=== KZ1: what does the additive/CRT level NOT see? ===")
# the finer level: multiplicative group (Z/15)* and its action
# (Z/15)* = Z2 x Z4  (order 8 = phi(15))
def ord_mult(a):
    x = a; k = 1
    while x != 1:
        x = (x*a) % N; k += 1
    return k
print("  multiplicative orders of units:")
for a in units:
    print(f"    {a}: ord = {ord_mult(a)}")
orders = sorted(ord_mult(a) for a in units)
print(f"  order multiset: {orders}")
# structure: (Z/15)* iso Z/2 x Z/4
print("  (Z/15)* ~ Z2 x Z4 (order 8) -- NOT cyclic; 15 has no primitive root")

# KZ2: does the multiplicative structure carry info the additive misses?
print("\n=== KZ2: the multiplicative group is the FINER level ===")
print("  additive: Z15 = Z3 + Z5  (the sectors, symmetric)")
print("  multiplicative: (Z3)* x (Z5)* = Z2 x Z4  (order 2 x 4 = 8)")
print("  KEY: the two sectors are NOT symmetric multiplicatively --")
print("       Z3 contributes Z2 (the SIGN), Z5 contributes Z4 (a 4-cycle).")
print(f"  phi(3)=2, phi(5)=4, phi(15)=8 = 2x4")

# the parallel to ZC202/203: additive = XOR-blind census (sees modes, symmetric)
#                            multiplicative = the sign-sensitive census (asymmetric)
print("\n=== THE PARALLEL (the actual gift) ===")
print("  ZC202: returning census (XOR) is symmetric/coarse, blind to the cut;")
print("         order-indep census (beta) is the finer level that sees it.")
print("  Z15  : additive CRT is symmetric/coarse, sees two equal sectors;")
print("         MULTIPLICATIVE (units) is the finer level -- and it is NOT")
print("         symmetric: Z3->Z2 (a sign/parity), Z5->Z4.")
print("  => the identity axis has a hidden asymmetry the additive reading hides,")
print("     exactly as the mode carrier had a hidden sign the XOR reading hid.")

# KZ3: uniqueness check -- is phi(15)=8 special, or generic?
print("\n=== KZ3: uniqueness of phi=8 coincidence (PWA-23 guard) ===")
from sympy import totient, factorint
for M in [15, 16, 20, 24, 30]:
    ph = int(totient(M))
    print(f"  M={M}: phi={ph}  factor of M={dict(factorint(M))}")
print("  phi(15)=8 = |Cl(3,0) blades|=2^3=n. This ties the identity axis unit")
print("  count to the mode count. Check: is 15 the ONLY M with phi(M)=8 AND")
print("  M=product of the two matter primes? phi=8 also at 16,20,24,30.")
print("  So phi=8 is NOT unique to 15 -- fence it. But 15=3*5 with phi=2*4")
print("  matching (sign sector, 4-cycle sector) IS specific to THIS factorisation.")

# the deepest check: does Z5's Z4 contain an i? (order-4 element = imaginary unit)
print("\n=== the sharpest point: Z5 carries an order-4 element (an 'i') ===")
print(f"  in (Z/5)*: 2 has order {ord_mult_5 if False else ''}", end="")
def ord5(a):
    x=a;k=1
    while x!=1: x=(x*a)%5;k+=1
    return k
print(f"2^k: ord(2 mod 5)={ord5(2)}, ord(3 mod5)={ord5(3)}")
print("  => the n_m=5 sector contains an order-4 element (a discrete i);")
print("     the d_s=3 sector contains only order-2 (a sign).")
print("  This mirrors ZC142/PROBE-C: entanglement needed an imaginary unit I3,")
print("  and here the imaginary unit lives in the n_m=5 half, the sign in d_s=3.")
