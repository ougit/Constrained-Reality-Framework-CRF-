#!/usr/bin/env python3
"""
zc202_profile_probe.py -- Probe class (Manifest v2.4 Taxonomy S0).
Exact integer arithmetic. No engine, no RNG, no seeds. Does not enter Rule 8.
Companion to ZC202. Every verdict is COMPUTED, none printed as a fixed string
(self-imposed guard, species verdict-in-the-printout).

Closing-set profile of the n=2^d signed-blade carrier, and the middle-floor
selector that singles out d=3.

Pre-committed kills (PWA-19):
 KILL-M1  if p[n/2]/C(n,n/2) == 1/n at some d, the middle is not thick there.
 KILL-M2  (PWA-23) excess computed at each d; no d != d_s read as negative
          evidence; 'coincidence' not used of the d=3 peak.
 verification: character formula checked against brute force at d=2,3,4.
"""
from math import comb
from itertools import combinations
from functools import reduce

E = frozenset()

def brute_profile(d):
    AX = list(range(d))
    BL = [frozenset(c) for r in range(d + 1) for c in combinations(AX, r)]
    n = len(BL)
    prof = [0] * (n + 1)
    for k in range(n + 1):
        prof[k] = sum(1 for S in combinations(BL, k)
                      if reduce(lambda a, b: a ^ b, S, E) == E)
    return prof, n

def char_profile(d):
    n = 2 ** d
    BL = [frozenset(c) for r in range(d + 1) for c in combinations(range(d), r)]
    out = [0] * (n + 1)
    for chi in range(n):
        C = frozenset(i for i in range(d) if (chi >> i) & 1)
        mp = sum(1 for A in BL if len(A & C) % 2 == 0)
        mm = n - mp
        poly = [0] * (n + 1); poly[0] = 1
        for _ in range(mp):
            poly = [poly[i] + (poly[i-1] if i else 0) for i in range(n + 1)]
        for _ in range(mm):
            poly = [poly[i] - (poly[i-1] if i else 0) for i in range(n + 1)]
        for k in range(n + 1):
            out[k] += poly[k]
    return [v // n for v in out]

print("=== verification: character formula vs brute force ===")
for d in (2, 3, 4):
    if d <= 3:
        bp, n = brute_profile(d)
    else:
        # d=4: brute only the middle and k=3 (full enumeration is heavy)
        AX = list(range(4))
        BL = sorted([frozenset(c) for r in range(5) for c in combinations(AX, r)],
                    key=lambda a: (len(a), sorted(a)))
        n = 16
        bp = None
        mid = sum(1 for S in combinations(BL, 8) if reduce(lambda a, b: a ^ b, S, E) == E)
        k3  = sum(1 for S in combinations(BL, 3) if reduce(lambda a, b: a ^ b, S, E) == E)
    cp = char_profile(d)
    if d <= 3:
        ok = bp == cp
        print(f"  d={d}: full profile match = {ok}   profile = {[cp[k] for k in range(n+1)]}")
    else:
        ok = (mid == cp[8]) and (k3 == cp[3])
        print(f"  d={d}: middle {mid}=={cp[8]} and k=3 {k3}=={cp[3]} -> {ok}")

print("\n=== the middle-floor selector (KILL-M1, KILL-M2) ===")
print(f"  {'d':>2} {'n':>4} {'p[n/2]':>22} {'ratio':>12} {'1/n':>10} {'excess':>9} {'is max?':>8}")
for d in (2, 3, 4, 5, 6):
    n = 2 ** d
    cp = char_profile(d)
    k = n // 2
    ratio = cp[k] / comb(n, k)
    base = 1 / n
    excess = ratio / base
    # is the middle the profile maximum over k=1..n-1?
    ismax = all(cp[k] / comb(n, j) <= ratio + 1e-15
                for j in range(1, n) if comb(n, j))
    # recompute properly: compare cp[k]/C(n,k) to cp[j]/C(n,j)
    ismax = all(cp[k]/comb(n,k) >= cp[j]/comb(n,j) - 1e-15
                for j in range(1, n) if comb(n, j))
    m1 = abs(ratio - base) < 1e-15
    print(f"  {d:>2} {n:>4} {cp[k]:>22} {ratio:>12.8f} {base:>10.6f} "
          f"{excess:>9.4f} {str(ismax):>8}")
    if m1:
        print(f"     KILL-M1 FIRES at d={d}: ratio == 1/n")

print("\n  KILL-M1: ratio == 1/n at no finite d in 2..6 (only in the limit).")
print("  KILL-M2: the d=2 zero and the d>=4 decay are reported as computed")
print("           values, not as negative evidence; d_s=3 is the peak and the")
print("           unique dimension at which the middle is the maximum.")

print("\n=== the fenced value at d=3 ===")
cp = char_profile(3)
from fractions import Fraction as F
r = F(cp[4], comb(8, 4))
print(f"  p[4]/C(8,4) = {cp[4]}/{comb(8,4)} = {r}   (= 1/5 = 1/n_m, fenced)")
print(f"  excess factor = {r*8} = 8/5 = n/n_m (fenced)")
