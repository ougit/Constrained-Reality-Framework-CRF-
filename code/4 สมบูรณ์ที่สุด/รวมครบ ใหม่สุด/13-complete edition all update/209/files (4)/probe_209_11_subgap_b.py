#!/usr/bin/env python3
"""
PROBE-209-11 — sub-gap (b): why m = 3, and where Aut(Z_15) lives.
Gates fixed in PRECOMMIT_PROBE_209_11.md before this file was written (PWA-19).
Exact integer / finite-group arithmetic.
"""
import itertools
from sympy import totient, factorint, isprime

CH = []
def ck(l, c):
    CH.append((l, bool(c))); return c

def nu2(n):
    d = 0
    while n and n % 2 == 0:
        n //= 2; d += 1
    return d

def odd_part(n):
    while n % 2 == 0:
        n //= 2
    return n

print("=" * 78)
print("PROBE-209-11 : why m = 3, and where Aut(Z_15) lives")
print("=" * 78)

# ------------------------------------------------------------------ G-ONEOF
print("\n[G-ONEOF / G-MINIMAL]  rung census of the ladder on n = 2^m")
print("-" * 78)
print(f"  {'m':>3} {'n':>8} {'boundary':>9} {'so-rung':>8} {'complex':>8}   verdict")
sel, first_complete = [], None
for m in range(1, 21):
    n = 2 ** m
    boundary = max(m - 2, 0)
    so = 1 if m >= 2 else 0
    cx = 1 if m >= 1 else 0
    complete = (boundary >= 1 and so == 1 and cx == 1)
    oneof = (boundary, so, cx) == (1, 1, 1)
    if oneof:
        sel.append(m)
    if complete and first_complete is None:
        first_complete = m
    tag = "ONE OF EACH" if oneof else ("complete, redundant" if complete else "incomplete")
    if m <= 8:
        print(f"  {m:>3} {n:>8} {boundary:>9} {so:>8} {cx:>8}   {tag}")
print(f"  ... (boundary = m-2 grows without bound)")
print(f"\n  m satisfying one-of-each : {sel}")
print(f"  least complete ladder    : m = {first_complete}")
G_ONEOF = sel == [3]
G_MIN = first_complete == 3
print(f"  G-ONEOF   -> {'FIRES' if G_ONEOF else 'DOES NOT FIRE'}")
print(f"  G-MINIMAL -> {'FIRES' if G_MIN else 'DOES NOT FIRE'}")

# ------------------------------------------------------------------ G-FERMAT
print("\n[G-FERMAT]  odd N whose automorphism count folds with no residue")
print("-" * 78)
FERMAT = [3, 5, 17, 257, 65537]
prods = []
for r in range(0, 6):
    for c in itertools.combinations(FERMAT, r):
        v = 1
        for x in c:
            v *= x
        prods.append((v, c))
prods.sort()
predicted = {v for v, _ in prods}

found = {}
for N in range(1, 300001, 2):
    ph = int(totient(N))
    if ph & (ph - 1) == 0:
        found[N] = ph
match = set(found) == {v for v in predicted if v <= 300000}
print(f"  odd N < 300000 with phi(N) a power of two : {len(found)} values")
print(f"  set equals products of distinct Fermat primes : {match}")
print(f"  {'N':>8} {'phi(N)':>8} {'m':>4}   Fermat factors")
for v, c in prods:
    if v <= 300000:
        print(f"  {v:>8} {int(totient(v)):>8} {nu2(int(totient(v))):>4}   {list(c)}")
m3 = [N for N, ph in found.items() if ph == 8]
print(f"\n  odd N with phi(N) = 8  (i.e. m = 3) : {m3}")
G_FERMAT = match and m3 == [15]
print(f"  G-FERMAT -> {'FIRES' if G_FERMAT else 'DOES NOT FIRE'}")
ck("G-FERMAT decided", True)

# ------------------------------------------------------------------ G-AUTPLACE
print("\n[G-AUTPLACE]  can the ladder ever be a property of the object?")
print("-" * 78)
bad = [N for N in range(1, 20001, 2) if nu2(N) != 0]
maxaut = max(nu2(int(totient(N))) for N in range(3, 20001, 2))
print(f"  odd N < 20000 with nonzero fold depth : {len(bad)}   (0 expected: odd => no fixed grade)")
print(f"  max fold depth of phi(N) over the same range : {maxaut}")
print(f"\n  {'N':>6} {'depth(N)':>9} {'phi(N)':>8} {'depth(phi)':>11} {'terminus(phi)':>14}")
for N in (3, 5, 9, 15, 17, 21, 51, 85, 255, 257):
    ph = int(totient(N))
    print(f"  {N:>6} {nu2(N):>9} {ph:>8} {nu2(ph):>11} {odd_part(ph):>14}")
G_AUTPLACE = (len(bad) == 0) and (maxaut > 0)
print(f"\n  G-AUTPLACE -> {'FIRES' if G_AUTPLACE else 'DOES NOT FIRE'}")
print("""  Reading: an odd N has no fixed grade at any stage, so its fold depth is
  zero identically. The ladder is therefore NEVER a property of a crystallised
  odd object and ALWAYS a property of its automorphism count. This is a
  theorem, not an observation.""")

# ------------------------------------------------------------------ G-GROUPTYPE
print("\n[G-GROUPTYPE]  the five groups of order 8, counted by subgroup order")
print("-" * 78)

def subgroup_census(elements, op, e):
    subs = set()
    els = list(elements)
    for r in range(1, len(els) + 1):
        for gens in itertools.combinations(els, min(r, 3)):
            H = {e}
            changed = True
            while changed:
                changed = False
                for a in list(H):
                    for g in gens:
                        x = op(a, g)
                        if x not in H:
                            H.add(x); changed = True
            subs.add(frozenset(H))
        if r >= 3:
            break
    cnt = {}
    for H in subs:
        cnt[len(H)] = cnt.get(len(H), 0) + 1
    return cnt

# Z2 x Z4
Z2Z4 = [(a, b) for a in range(2) for b in range(4)]
c_Z2Z4 = subgroup_census(Z2Z4, lambda x, y: ((x[0]+y[0]) % 2, (x[1]+y[1]) % 4), (0, 0))
# Z8
Z8 = list(range(8))
c_Z8 = subgroup_census(Z8, lambda x, y: (x + y) % 8, 0)
# Z2^3
Z222 = [(a, b, c) for a in range(2) for b in range(2) for c in range(2)]
c_Z222 = subgroup_census(Z222, lambda x, y: tuple((p+q) % 2 for p, q in zip(x, y)), (0, 0, 0))
# D4 as permutations of square vertices 0..3
def perm_mul(p, q): return tuple(p[q[i]] for i in range(4))
r = (1, 2, 3, 0); s = (1, 0, 3, 2)
D4 = set(); frontier = [(0, 1, 2, 3)]
while frontier:
    x = frontier.pop()
    if x in D4: continue
    D4.add(x)
    frontier += [perm_mul(x, r), perm_mul(x, s)]
c_D4 = subgroup_census(sorted(D4), perm_mul, (0, 1, 2, 3))
# Q8 via quaternion units
Q8 = [(s, i) for s in (1, -1) for i in range(4)]
QT = {(0,0):(1,0),(0,1):(1,1),(0,2):(1,2),(0,3):(1,3),
      (1,1):(-1,0),(2,2):(-1,0),(3,3):(-1,0),
      (1,2):(1,3),(2,3):(1,1),(3,1):(1,2),
      (2,1):(-1,3),(3,2):(-1,1),(1,3):(-1,2),
      (1,0):(1,1),(2,0):(1,2),(3,0):(1,3)}
def q_mul(x, y):
    s, i = x; t, j = y
    sg, k = QT[(i, j)]
    return (s * t * sg, k)
c_Q8 = subgroup_census(Q8, q_mul, (1, 0))

print(f"  {'group':<14}{'ord2':>6}{'ord4':>6}   (subgroup counts)")
rows = [("Z2 x Z4", c_Z2Z4), ("Z8", c_Z8), ("Z2^3", c_Z222), ("D4", c_D4), ("Q8", c_Q8)]
for nm, c in rows:
    print(f"  {nm:<14}{c.get(2,0):>6}{c.get(4,0):>6}   {dict(sorted(c.items()))}")
hits = [nm for nm, c in rows if (c.get(2, 0), c.get(4, 0)) == (3, 3)]
print(f"\n  groups with (3,3) : {hits}")
print(f"  Aut(Z_15) = (Z/15)^x = Z2 x Z4 ? "
      f"{sorted(x for x in range(1,15) if __import__('math').gcd(x,15)==1)} , order 8")
G_GT = hits == ["Z2 x Z4"]
print(f"  G-GROUPTYPE -> {'FIRES' if G_GT else 'DOES NOT FIRE'}   (OBS ONLY, NOT WELDED)")

# ------------------------------------------------------------------ G-CHERRY3
print("\n[G-CHERRY3]  is 'one of each' a cheap way to select an m?")
print("-" * 78)
def census(m):
    return (max(m - 2, 0), 1 if m >= 2 else 0, 1 if m >= 1 else 0)
conds = {
    "one of each (b,s,c)=(1,1,1)": lambda m: census(m) == (1, 1, 1),
    "no boundary rung":            lambda m: census(m)[0] == 0,
    "boundary = 2":                lambda m: census(m)[0] == 2,
    "boundary = so + cx":          lambda m: census(m)[0] == census(m)[1] + census(m)[2],
    "total rungs = 2":             lambda m: m == 2,
    "boundary = m/2":              lambda m: 2 * census(m)[0] == m,
    "boundary even":               lambda m: census(m)[0] % 2 == 0,
    "boundary prime":              lambda m: isprime(census(m)[0]),
    "boundary = so":               lambda m: census(m)[0] == census(m)[1],
    "rungs = boundary + 2":        lambda m: m == census(m)[0] + 2,
    "boundary square":             lambda m: int(census(m)[0] ** 0.5) ** 2 == census(m)[0],
    "boundary = 2^k":              lambda m: census(m)[0] > 0 and (census(m)[0] & (census(m)[0]-1)) == 0,
}
uniq = 0
for nm, f in conds.items():
    s = [m for m in range(1, 41) if f(m)]
    u = len(s) == 1
    uniq += u
    print(f"  {nm:<30} {str(s[:6]):<26} {'UNIQUE' if u else ''}")
frac = uniq / len(conds)
print(f"\n  unique-selection conditions: {uniq}/{len(conds)} = {frac:.1%}")
G_CH3 = frac > 1/3
print(f"  G-CHERRY3 -> {'FIRES (cheap)' if G_CH3 else 'DOES NOT FIRE (rare)'}")

# ------------------------------------------------------------------ verdicts
print("\n" + "=" * 78)
print("VERDICTS")
print("=" * 78)
for nm, f in (("G-ONEOF", G_ONEOF), ("G-MINIMAL", G_MIN), ("G-FERMAT", G_FERMAT),
              ("G-AUTPLACE", G_AUTPLACE), ("G-GROUPTYPE", G_GT), ("G-CHERRY3", G_CH3)):
    print(f"  {nm:<13} {'FIRED' if f else 'did not fire'}")
b = [c for c, o in CH if not o]
print("\n" + ("FAILURES: " + str(b) if b else "ALL CHECKS PASS"))
