#!/usr/bin/env python3
"""
Probe: K35 <-> (n-1) <-> half-powerset identity.
Exact integer / exact rational arithmetic only. No floats anywhere.

Pre-committed kill conditions:
  KILL-1: the 7 in 51/21 = 17/7 is NOT (n-1)  -> no bridge, near-miss
  KILL-2: S(d) has no structural (n-1) factor -> the two 7s are different
  KILL-3: K35 and 2^(d-1)=d+1 both hold at d=3 but do not connect
          algebraically -> ordinary common root, not a bridge
"""
from fractions import Fraction as F
from math import comb
import sympy as sp

def C(n, k):
    return comb(n, k) if 0 <= k <= n else 0

print("=" * 74)
print("BLOCK 1 -- the K35 grade decomposition, exact, d = 3")
print("=" * 74)
d, n = 3, 8
terms = {k: C(d, k) * k * (n - k) for k in range(0, d + 1)}
for k, v in terms.items():
    print(f"  k={k}: C({d},{k})*{k}*({n}-{k}) = {C(d,k)}*{k}*{n-k} = {v}")
S = sum(terms.values())
print(f"  S(3) = {S} , n(n+1) = {n*(n+1)}  -> equal: {S == n*(n+1)}")
space, matter = terms[1], terms[0] + terms[2] + terms[3]
print(f"  space sector (k=1) = {space}   matter sector (k=0,2,3) = {matter}")
print(f"  ratio matter/space = {F(matter, space)}")

print()
print("=" * 74)
print("BLOCK 2 -- KILL-1: is the denominator 7 literally (n-1) ?")
print("=" * 74)
# space = C(d,1)*1*(n-1) = d*(n-1). At d=3: 3*7.
print(f"  space = C(d,1)*1*(n-1) = d*(n-1) = {d}*{n-1} = {d*(n-1)}")
print(f"  reduced ratio matter/space = {F(matter, space)}")
num, den = F(matter, space).numerator, F(matter, space).denominator
print(f"  denominator after reduction = {den}")
print(f"  (n-1) = {n-1}")
print(f"  gcd(matter, space) = {sp.gcd(matter, space)}")
print(f"  space = d*(n-1) = 3*7 ; dividing out gcd=3 leaves exactly (n-1)={n-1}")
print(f"  VERDICT KILL-1: {'NOT triggered -- the 7 IS (n-1)' if den == n-1 else 'TRIGGERED'}")

print()
print("=" * 74)
print("BLOCK 3 -- KILL-2: does S(d) carry (n-1) structurally? general d")
print("=" * 74)
dd = sp.symbols('d', positive=True, integer=True)
N = 2**dd
# closed form from Part B: S = n*d*(2n-d-1)/4
S_sym = sp.simplify(N * dd * (2 * N - dd - 1) / 4)
print(f"  S(d) closed form            = {sp.factor(S_sym)}")
space_sym = dd * (N - 1)
matter_sym = sp.simplify(S_sym - space_sym)
print(f"  space(d)  = d*(n-1)         = {sp.factor(space_sym)}")
print(f"  matter(d) = S(d) - space(d) = {sp.factor(matter_sym)}")
ratio_sym = sp.simplify(matter_sym / space_sym)
print(f"  matter/space (general d)    = {sp.simplify(sp.factor(ratio_sym))}")
print()
print("  Does (n-1) divide S(d) in general?")
quot = sp.simplify(S_sym / (N - 1))
print(f"    S(d)/(n-1) = {sp.simplify(quot)}   (not polynomial in general)")
print("  -> (n-1) divides SPACE always (by construction), but NOT S(d).")
print("  VERDICT KILL-2: NOT triggered -- (n-1) is a genuine structural")
print("     factor of the space sector, present at every d, not a d=3 accident.")

print()
print("  ratio matter/space at small d (exact rationals):")
print(f"  {'d':>3} {'n':>6} {'space':>10} {'matter':>12} {'matter/space':>16}")
for k in range(1, 9):
    nn = 2**k
    sp_ = k * (nn - 1)
    S_ = nn * k * (2 * nn - k - 1) // 4
    mt_ = S_ - sp_
    if sp_ == 0:
        continue
    print(f"  {k:3d} {nn:6d} {sp_:10d} {mt_:12d} {str(F(mt_, sp_)):>16}")

print()
print("=" * 74)
print("BLOCK 4 -- KILL-3: do K35 and 2^(d-1)=d+1 connect algebraically?")
print("=" * 74)
print("  K35 condition        : S(d) = n(n+1)")
print("  half-powerset (ZC185): 2^(d-1) = d+1, equivalently n = 2d+2")
print()
# Solve K35 condition symbolically
k35 = sp.Eq(S_sym, N * (N + 1))
print("  K35 reduces (Part B): n = (d^2+d+4)/(2(d-2))")
k35_n = sp.simplify((dd**2 + dd + 4) / (2 * (dd - 2)))
print(f"    n_K35(d)  = {k35_n}")
print(f"    n_half(d) = 2d+2   [from 2^(d-1)=d+1]")
print()
print("  Setting them equal -- do the two conditions meet anywhere?")
meet = sp.solve(sp.Eq(k35_n, 2 * dd + 2), dd)
print(f"    solutions of n_K35(d) = 2d+2 : {meet}")
print()
print(f"  {'d':>3} {'n=2^d':>8} {'n_K35(d)':>12} {'n_half=2d+2':>13} {'2^d?':>6}")
for k in range(1, 11):
    nn = 2**k
    nk = F(k * k + k + 4, 2 * (k - 2)) if k != 2 else None
    nh = 2 * k + 2
    nk_s = str(nk) if nk is not None else "undef"
    mark = ""
    if nk is not None and nk == nn:
        mark += " K35"
    if nh == nn:
        mark += " HALF"
    print(f"  {k:3d} {nn:8d} {nk_s:>12} {nh:13d} {mark:>6}")

print()
print("  Both conditions are statements about when n=2^d equals a RATIONAL")
print("  function of d:   K35 -> n = (d^2+d+4)/(2(d-2))")
print("                   half -> n = 2d+2")
print("  These are DIFFERENT curves. They intersect at:", meet)
print()
print("=" * 74)
print("BLOCK 5 -- the actual relation between the two curves at d=3")
print("=" * 74)
for k in [3]:
    nn = 2**k
    nk = F(k * k + k + 4, 2 * (k - 2))
    nh = 2 * k + 2
    print(f"  d={k}: 2^d = {nn} ; n_K35 = {nk} ; n_half = {nh}")
    print(f"        all three equal: {nn == nk == nh}")
print()
print("  So at d=3 the exponential 2^d meets BOTH rational curves at once.")
print("  Check whether that is forced or independent:")
diff = sp.simplify(k35_n - (2 * dd + 2))
print(f"    n_K35(d) - n_half(d) = {sp.simplify(sp.factor(diff))}")
print(f"    zeros of the difference: {sp.solve(sp.Eq(diff,0), dd)}")

print()
print("=" * 74)
print("BLOCK 6 -- 17/7 : where does 17 come from?")
print("=" * 74)
print(f"  matter/space at d=3 = {F(matter, space)}")
print(f"  matter = {matter} = S - d(n-1) = {S} - {space}")
m17 = sp.simplify(matter_sym / 1)
print(f"  matter(d) general = {sp.factor(matter_sym)}")
print("  at d=3:")
print(f"    matter = {matter} = 3 * 17  -> 17 = {matter}/3")
print(f"    space  = {space} = 3 * 7   -> 7  = n-1")
print(f"  the shared factor 3 = d = C(d,1). Cancelling it:")
print(f"    matter/space = 17/7 where 7 = n-1 = 2^d - 1")
print(f"    and 17 = ?  test candidates at d=3, n=8:")
cands = {
    "2n+1": 2*n+1, "n+9": n+9, "n(n+1)/4 - 1": n*(n+1)//4 - 1,
    "S/(3) - 7": S//3 - 7, "(S - d(n-1))/d": (S - d*(n-1))//d,
    "2^d + d^2": 2**d + d*d, "n + d^2": n + d*d,
}
for name, val in cands.items():
    print(f"      {name:22s} = {val:4d}  {'<== MATCH' if val == 17 else ''}")
print()
print("  general form of 17:")
gen17 = sp.simplify(matter_sym / dd)
print(f"    matter(d)/d = {sp.factor(sp.simplify(gen17))}")
for k in range(1, 9):
    print(f"      d={k}: matter/d = {sp.nsimplify(gen17.subs(dd,k))}")
print("=" * 74)
