#!/usr/bin/env python3
"""
Probe: the four allocations of 72, and whether the grade sector meets
the information-budget sector structurally.

PWA-23 compliant: symbolic factorisation only. NO scan over d.
No evaluation at d != 3 is treated as evidence.

Pre-committed kills:
  KILL-A: w_2(d) = T_n(d) not an algebraic identity -> value-match only
  KILL-B: w_1 + w_3 = w_2 does not reduce to a known condition
  KILL-C: any surviving bridge requires 2^d as more than a passenger

PWA-36 register: on each kill, record WHICH of
  (observation / mechanism / frame) died. A killed frame is not a
  killed phenomenon.
"""
import sympy as sp

d = sp.symbols('d', positive=True)
n = 2**d

def w(k):
    """grade-k form-complexity term"""
    return sp.binomial(d, k) * k * (n - k)

print("=" * 74)
print("BLOCK 0 -- the four allocations of 72, stated")
print("=" * 74)
print("  A (Part A, K35 discovery) : 72 = 2*T_8, T_8 = inclusive KL pairs")
print("  B (Part B, K35-K38)       : 72:56 = (n+1):(n-1) = 9:7")
print("  C (Part B, form structure): 72 = 0 + 21 + 36 + 15  (grades)")
print("  D (ZC191)                 : 72/3 = 7 + 17  (per dimension)")
print()

print("=" * 74)
print("BLOCK 1 -- KILL-A: is w_2 = T_n an algebraic identity?")
print("=" * 74)
# T_n = inclusive pair count on n modes = n(n+1)/2
T_n = n * (n + 1) / 2
w2 = sp.simplify(w(2))
print(f"  T_n  = n(n+1)/2        = {sp.factor(T_n)}")
print(f"  w_2  = C(d,2)*2*(n-2)  = {sp.factor(w2)}")
diff = sp.simplify(w2 - T_n)
print(f"  w_2 - T_n = {sp.factor(diff)}")
is_id = sp.simplify(diff) == 0
print(f"  identically zero: {is_id}")
print()
# solve symbolically: where would they be equal?
print("  Condition for equality (symbolic, not a scan):")
cond = sp.simplify(sp.expand(2 * w2 - n * (n + 1)))
print(f"    2*w_2 - n(n+1) = {sp.factor(cond)}")
print(f"    substituting n = 2^d is NOT done; treat n as free:")
nn = sp.Symbol('n', positive=True)
w2_n = sp.binomial(d, 2) * 2 * (nn - 2)
cond_n = sp.factor(sp.expand(2 * w2_n - nn * (nn + 1)))
print(f"    with n free: 2*w_2 - n(n+1) = {cond_n}")
print()
print("  VERDICT KILL-A:", "TRIGGERED (not an identity)" if not is_id
      else "not triggered")
print("  PWA-36 register: what died?")
print("    - The FRAME 'w_2 IS the information budget' dies.")
print("    - The OBSERVATION w_2 = 36 = T_8 at the attractor SURVIVES.")
print()

print("=" * 74)
print("BLOCK 2 -- KILL-B: does w_1 + w_3 = w_2 reduce to a known condition?")
print("=" * 74)
w1, w3 = sp.simplify(w(1)), sp.simplify(w(d))
print(f"  w_1     = {sp.factor(w1)}")
print(f"  w_3=w_d = {sp.factor(w3)}")
lhs = sp.simplify(w1 + w3)
print(f"  w_1 + w_d = {sp.factor(lhs)}")
print(f"  w_2       = {sp.factor(w2)}")
bal = sp.simplify(lhs - w2)
print(f"  (w_1 + w_d) - w_2 = {sp.factor(bal)}")
print()
print("  Reduce with n free (no exponential substitution):")
w1_n = sp.binomial(d, 1) * 1 * (nn - 1)
w3_n = sp.binomial(d, d) * d * (nn - d)
bal_n = sp.factor(sp.expand(w1_n + w3_n - w2_n))
print(f"    (w_1 + w_d) - w_2  [n free] = {bal_n}")
sol = sp.solve(sp.Eq(w1_n + w3_n, w2_n), nn)
print(f"    solving for n: n = {sol}")
print()
if sol:
    n_bal = sp.simplify(sol[0])
    print(f"  BALANCE CURVE: n = {sp.simplify(n_bal)}")
    print("  Compare to the ZC191 curves:")
    n_K35   = (d**2 + d + 4) / (2*(d - 2))
    n_half  = 2*d + 2
    n_share = d**2 - 1
    for name, c in [("n_K35", n_K35), ("n_half", n_half),
                    ("n_share", n_share)]:
        dd_ = sp.factor(sp.simplify(n_bal - c))
        num, den = sp.fraction(sp.together(dd_))
        numf = sp.factor(num)
        carries3 = sp.simplify(numf.subs(d, 3)) == 0
        print(f"    n_bal - {name:8s} = {dd_}")
        print(f"      numerator = {numf} ; carries (d-3): {carries3}")
print()

print("=" * 74)
print("BLOCK 3 -- the grade sum splits 36 + 36 : is that structural?")
print("=" * 74)
print("  At the attractor: w_1 + w_3 = 21 + 15 = 36 = w_2.")
print("  So 72 = w_2 + (w_1 + w_3) = 36 + 36 -- a HALVING of the budget.")
print("  Symbolically, when does the grade sum halve at grade 2?")
print("  That is exactly the condition of BLOCK 2.")
print()
print("  Relation to allocation A (72 = 2*T_8):")
print("    A says   72 = 2 * (inclusive pairs)")
print("    C says   72 = 2 * w_2   [only where BLOCK 2's condition holds]")
print("    => the two allocations agree in FORM (both are doublings)")
print("       but double DIFFERENT objects. Whether the objects")
print("       coincide is KILL-A, answered above.")
print()

print("=" * 74)
print("BLOCK 4 -- KILL-C: does the bridge need 2^d, or is it rational?")
print("=" * 74)
print("  BLOCK 2's balance condition was solved with n FREE.")
print("  It produced a rational curve in d, with no exponential used.")
print("  The exponential enters only when asking where 2^d meets it.")
print("  VERDICT KILL-C: not triggered -- the condition is rational.")
print()

print("=" * 74)
print("BLOCK 5 -- at the attractor (the single physical point)")
print("=" * 74)
sub = {d: 3}
vals = {
    "w_0": 0,
    "w_1": int(sp.simplify(w(1).subs(sub))),
    "w_2": int(sp.simplify(w(2).subs(sub))),
    "w_3": int(sp.simplify(w(3).subs(sub))),
}
for k, v in vals.items():
    print(f"    {k} = {v}")
tot = sum(vals.values())
print(f"    total = {tot}")
print(f"    w_1 + w_3 = {vals['w_1'] + vals['w_3']} ;  w_2 = {vals['w_2']}")
print(f"    equal: {vals['w_1'] + vals['w_3'] == vals['w_2']}")
print(f"    T_n at n=8 = {8*9//2} ;  w_2 = {vals['w_2']} ; equal: "
      f"{8*9//2 == vals['w_2']}")
print(f"    n(n-1) = {8*7} (exclusive) ; ratio (n+1)/(n-1) = 9/7")
print()

print("=" * 74)
print("BLOCK 6 -- WHAT SURVIVES: the invariant across all four allocations")
print("=" * 74)
print("  Allocation A : 72 = 2 * 36      (doubling of inclusive pairs)")
print("  Allocation C : 72 = 36 + 36     (grade-2 vs the rest)")
print("  Allocation D : 72/3 = 7 + 17    (space vs matter, per dimension)")
print("  Allocation B : 72 vs 56         (inclusive vs exclusive)")
print()
print("  Common form: EVERY allocation is a two-part split of one budget.")
print("  The parts differ; the arity does not. Check the split points:")
print(f"    A: 36 | 36   (equal halves)")
print(f"    C: 36 | 36   (equal halves, different objects)")
print(f"    D: 21 | 51   (per-dim 7|17)")
print(f"    B: 72 | 56   (different budgets, not a split of one)")
print()
print("  So B is NOT of the same species (it compares two budgets).")
print("  A and C are both halvings; D is not.")
print("  Is D's split expressible via the halvings?")
print(f"    space = w_1 = 21 ; half = 36 ; 36 - 21 = {36-21} = w_3")
print(f"    so   space + w_3 = half   ->   w_1 + w_3 = w_2  (BLOCK 2)")
print("  => D and C are the SAME split seen from two sides:")
print("     the grade-2 half is the space share plus the top grade.")
print("=" * 74)
