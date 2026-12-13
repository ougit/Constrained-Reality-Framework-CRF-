#!/usr/bin/env python3
# ============================================================================
# zc192_v2_probe.py -- companion to ZC192 v2
# CLASS: Probe (Manifest §0). Exact rational/integer arithmetic. No engine.
#
# PRE-COMMITTED (written before running):
#
#  KILL-E1  The fifth allocation must be sourced to a Part, verbatim, with the
#           reading that Part gives it. If it exists only as arithmetic
#           assembled here, it is not an allocation and does not enter.
#  KILL-E2  It must classify under ZC192's OWN taxonomy (split vs comparison).
#           If it classifies under neither, the taxonomy is incomplete and that
#           is the finding -- do not invent a third species to house it.
#
#  -- the unimodular pair (GIFT-5), tested BEFORE any fence (PWA-47) --
#  KILL-U1  |ad - bc| = 1 for the REDUCED fractions is the whole claim.
#           The companion facts (difference = 1/35; 35 = n_m(n-1)) are
#           restatements: a/b - c/d = (ad-bc)/(bd). They are NOT independent
#           evidence and must not be counted as such.
#  KILL-U2  Reduction to lowest terms is not a polynomial operation. So the
#           testable structural statement is about the UNREDUCED determinant.
#           If the unreduced determinant equals exactly the product of the two
#           gcds, unimodularity is a consequence of that; if not, the reduced
#           value is an artefact of reduction and the pair is fenced.
#  KILL-U3  Genericity: if the determinant condition holds identically in
#           (d, n), it selects nothing.
#  KILL-U4  ORIENTATION: 17/7 is matter-over-space INSIDE the 72 budget;
#           12/5 is whole-budget-over-matter-sector. These are different
#           levels and opposite orientations. If the pairing needs the two
#           read in the same orientation to work, it is a coincidence of
#           bookkeeping and is refused.
# ============================================================================

import sympy as sp
from math import gcd

d, n = sp.symbols('d n', positive=True)
nm = n - d
GAUGE = {d: 3, n: 8}

print("="*74); print("ZC192 v2 -- the fifth allocation and the unimodular pair")
print("="*74)

# ---------------------------------------------------------------- allocations
print("\n-- the five allocations of 72 at the gauge --")
tot   = n*(n+1)              # 72   inclusive budget
excl  = n*(n-1)              # 56   exclusive pair budget
space = d*(n-1)              # 21   w_1, space share (ZC191)
matt  = tot - space          # 51   matter share inside the budget
msec  = nm*(nm+1)            # 30   matter-sector budget (Part B)
for lbl, e in [("n(n+1)  total", tot), ("n(n-1)  exclusive", excl),
               ("d(n-1)  space share", space), ("72-21   matter share", matt),
               ("n_m(n_m+1) matter sector", msec)]:
    print(f"   {lbl:28s} = {int(e.subs(GAUGE))}")

print("\n-- allocation E (the fifth): Part B ratio --")
print("   n(n+1) / [n_m(n_m+1)] = 72/30 =", sp.Rational(72,30))
print("   KILL-E1: sourced to Part B (space sector 72 vs matter sector 30). PASS")
print("   KILL-E2: ZC192 species = COMPARISON (type B), not a split --")
print("            it sets two different numbers side by side; it does not")
print("            divide one. Same species as 72:56. PASS")

# ------------------------------------------------------------ unimodular pair
print("\n" + "-"*74)
print("THE UNIMODULAR PAIR (GIFT-5) -- tested, per PWA-47, before fencing")
print("-"*74)

R1 = sp.Rational(51, 21)     # matter / space, inside 72
R2 = sp.Rational(72, 30)     # total / matter sector
print(f"   R1 = 51/21 -> reduced {R1}   (matter over space, INSIDE the budget)")
print(f"   R2 = 72/30 -> reduced {R2}   (whole budget over matter sector)")
a, b = R1.p, R1.q
c, e_ = R2.p, R2.q
det = a*e_ - c*b
print(f"\n   reduced determinant |{a}*{e_} - {c}*{b}| = {abs(det)}")
print(f"   difference R1 - R2 = {R1 - R2}   ; b*d = {b*e_} = n_m*(n-1) = {5*7}")
print("   KILL-U1: the difference and the 35 are RESTATEMENTS of the")
print("            determinant, not independent facts. Recorded as such.")

print("\n   -- KILL-U2: the unreduced determinant --")
A, B = 51, 21
C, D = 72, 30
undet = A*D - C*B
print(f"   |A*D - C*B| = |{A}*{D} - {C}*{B}| = {abs(undet)}")
print(f"   gcd(A,B) = {gcd(A,B)} ; gcd(C,D) = {gcd(C,D)} ; product = {gcd(A,B)*gcd(C,D)}")
print(f"   unreduced det == product of gcds ? {abs(undet) == gcd(A,B)*gcd(C,D)}")
print("   -> reduced |det| = 1 IS a consequence of that equality, nothing more.")

print("\n   -- the same quantity, symbolically, n free --")
A_s = sp.expand(tot - space)
B_s = sp.expand(space)
C_s = sp.expand(tot)
D_s = sp.expand(msec)
und_s = sp.factor(sp.expand(A_s*D_s - C_s*B_s))
print("   A = n(n+1) - d(n-1)  =", sp.factor(A_s))
print("   B = d(n-1)           =", sp.factor(B_s))
print("   C = n(n+1)           =", sp.factor(C_s))
print("   D = n_m(n_m+1)       =", sp.factor(D_s))
print("   A*D - C*B            =", und_s)
print("   at gauge             =", sp.simplify(und_s.subs(GAUGE)))

print("\n   -- KILL-U3: genericity --")
print("   is A*D - C*B identically zero?", sp.simplify(und_s) == 0)
print("   is it constant in (d,n)?      ", und_s.free_symbols == set())

print("\n   -- KILL-U4: orientation --")
print("   R1 = matter/space    (numerator is the MATTER side)")
print("   R2 = total/matter    (denominator is the MATTER side)")
print("   The matter side sits in the numerator of one and the denominator")
print("   of the other. To read them as a Farey pair they must be written")
print("   in the same orientation, which no structural statement licenses.")
print("   Test the OTHER orientation and see whether unimodularity survives:")
R1p = sp.Rational(21, 51)
print(f"   R1' = 21/51 -> {R1p} ; det with R2 = "
      f"{abs(R1p.p*R2.q - R2.p*R1p.q)}")
R2p = sp.Rational(30, 72)
print(f"   R2' = 30/72 -> {R2p} ; det with R1 = "
      f"{abs(R1.p*R2p.q - R2p.p*R1.q)}")

print("\n   -- are the two ratios even at the same level? --")
print("   R1 partitions ONE object (the 72) into two shares: 21 + 51 = 72 ->",
      21+51 == 72)
print("   R2 compares TWO objects (72 and 30):  72 - 30 = 42, not a share ->",
      72-30)
print("   So R1 is a split and R2 is a comparison: ZC192's own two species.")

print("\n" + "="*74)
print("VERDICT ON GIFT-5")
print("  U1 fires as a bookkeeping caution: 3 facts, 1 content.")
print("  U2: reduced |det|=1 is a consequence of unreduced det = gcd product.")
print("  U3: the determinant is NOT identically zero and NOT constant --")
print("      so it is a genuine function of (d,n), not a tautology.")
print("  U4 FIRES: the two ratios are of different SPECIES (split vs")
print("      comparison) and opposite orientation on the matter side.")
print("  => the pairing is a comparison across levels that the corpus's own")
print("     taxonomy separates. NOT admitted as a structure.")
print("="*74)
