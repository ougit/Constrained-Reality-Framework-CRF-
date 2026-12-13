#!/usr/bin/env python3
"""
Symbolic-only probe. PWA-23 compliant:
  - NO scanning over d
  - NO evaluation at d != 3 treated as evidence
  - ONLY symbolic factorisation of differences; (d-3) appears in the
    expression or it does not.
d_s=3 is an attractor output. Other d are not controls.
"""
import sympy as sp

d = sp.symbols('d', positive=True)
n = 2**d

print("=" * 74)
print("THE THREE RATIONAL CURVES (each says: 'n equals this function of d')")
print("=" * 74)
n_K35  = (d**2 + d + 4) / (2*(d - 2))     # K35 form-consistency
n_half = 2*d + 2                          # 2^(d-1) = d+1
n_sq   = d**2 - 1                         # from 2n+1 = n+d^2
print(f"  n_K35 (K35 form consistency) = {n_K35}")
print(f"  n_half (half-powerset)       = {n_half}")
print(f"  n_sq  (17 two-faces)         = {n_sq}")
print()
print("  Provenance of n_sq: the two candidate readings of 17 are")
print("    2n+1  and  n+d^2 .  Setting them equal:")
eq17 = sp.Eq(2*sp.Symbol('n') + 1, sp.Symbol('n') + d**2)
print(f"    {eq17}  =>  n = d^2 - 1")
print()

print("=" * 74)
print("PAIRWISE DIFFERENCES -- symbolic factorisation only")
print("=" * 74)
pairs = [
    ("n_K35 - n_half", n_K35 - n_half),
    ("n_K35 - n_sq",   n_K35 - n_sq),
    ("n_half - n_sq",  n_half - n_sq),
]
for name, expr in pairs:
    f = sp.factor(sp.simplify(expr))
    print(f"  {name:16s} = {f}")
    num, den = sp.fraction(sp.together(f))
    numf = sp.factor(num)
    print(f"  {'':16s}   numerator factored: {numf}")
    has3 = sp.simplify(numf.subs(d, 3)) == 0
    print(f"  {'':16s}   (d-3) divides numerator: {has3}")
    print()

print("=" * 74)
print("IS (d-3) A COMMON FACTOR OF ALL THREE NUMERATORS?")
print("=" * 74)
nums = []
for name, expr in pairs:
    num, den = sp.fraction(sp.together(sp.simplify(expr)))
    nums.append(sp.expand(num))
g = nums[0]
for x in nums[1:]:
    g = sp.gcd(g, x)
print(f"  gcd of the three numerators = {sp.factor(g)}")
print()

print("=" * 74)
print("THE THREE CURVES AT THE ATTRACTOR (d_s = 3), and 2^d there")
print("=" * 74)
print("  This is not a test across d. It is the single physical point.")
vals = {
    "2^d":    sp.simplify(n.subs(d, 3)),
    "n_K35":  sp.simplify(n_K35.subs(d, 3)),
    "n_half": sp.simplify(n_half.subs(d, 3)),
    "n_sq":   sp.simplify(n_sq.subs(d, 3)),
}
for k, v in vals.items():
    print(f"    {k:8s} = {v}")
print(f"  all four coincide: {len(set(vals.values())) == 1}")
print()

print("=" * 74)
print("WHAT 17 AND 7 ARE, AT THE ATTRACTOR")
print("=" * 74)
d0, n0 = 3, 8
space  = d0 * (n0 - 1)
S      = n0 * d0 * (2*n0 - d0 - 1) // 4
matter = S - space
print(f"  space  = d(n-1)          = {space}  = {d0} * {n0-1}")
print(f"  matter = S - space       = {matter}  = {d0} * {matter//d0}")
print(f"  ratio  = {matter}/{space} = {sp.Rational(matter, space)}")
print()
print(f"  7  = n - 1      = {n0-1}   (nonzero modes)")
print(f"  17 = 2n + 1     = {2*n0+1}")
print(f"     = n + d^2    = {n0 + d0**2}")
print(f"     = 2^d + d^2  = {2**d0 + d0**2}")
print("  These are ONE quantity with several faces, since n = d^2 - 1")
print("  holds at the attractor -- exactly the ZC185 situation.")
print()
print("  Check the two faces are algebraically the SAME under n=d^2-1:")
nn = sp.Symbol('n')
face_a = 2*nn + 1
face_b = nn + d**2
same = sp.simplify((face_a - face_b).subs(nn, d**2 - 1))
print(f"    (2n+1) - (n+d^2)  with n = d^2-1  =  {same}")
print(f"    -> identically zero: {same == 0}")
print()

print("=" * 74)
print("SUM RULE: does 17 + 7 mean anything structurally?")
print("=" * 74)
print(f"  17 + 7 = {17+7}")
print(f"  matter + space = S = {S} = n(n+1) = {n0*(n0+1)}  [K35]")
print(f"  (matter + space)/d = {S//d0} = {matter//d0} + {space//d0} = 17 + 7")
print(f"  so 24 = S/d = n(n+1)/d")
print(f"  and n(n+1)/d at attractor = {n0*(n0+1)}/{d0} = {n0*(n0+1)//d0}")
print()
print("  General symbolic form of S/d:")
S_sym = sp.simplify(n * d * (2*n - d - 1) / 4)
print(f"    S(d)/d = {sp.factor(sp.simplify(S_sym/d))}")
print(f"    at attractor = {sp.simplify((S_sym/d).subs(d,3))}")
print()
print("  So the space:matter split is a split of  n(n+1)/d  into (n-1) + rest.")
print(f"    (n-1) = {n0-1} ;  rest = {S//d0 - (n0-1)} = 17")
print(f"    rest = n(n+1)/d - (n-1)")
rest_sym = sp.simplify(sp.factor(S_sym/d - (n - 1)))
print(f"    rest(d) = {rest_sym}")
print(f"    at attractor: {sp.simplify(rest_sym.subs(d,3))}")
print("=" * 74)
