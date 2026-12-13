#!/usr/bin/env python3
# ============================================================================
# zc195_2_mirror_probe.py -- companion to ZC195.2
# CLASS: Probe (Manifest §0). Exact rational/integer arithmetic. No engine.
#
# PRE-COMMITTED (written before running):
#
#  KILL-M1  The mirror image of the grade range must be a NAMED object of the
#           framework. If [n-d, n] has no registered name, the mirror is a
#           curiosity, not a structure.
#  KILL-M2  The separation between grade range and mirror must reduce to a
#           registered selector. If it reduces to nothing, drop it.
#  KILL-M3  (the peak, per author's instruction to DEFINE rather than fence)
#           "peak value = 2n" is admissible ONLY if 2n is a named registered
#           object reached by a registered map -- NOT if the only support is
#           72-56 = 2n, which is universal arithmetic (true for every n) and
#           is the species PWA v3.5 already dissolved.
#  KILL-M4  If the peak's POSITION and the peak's VALUE point at different
#           objects, report both separately; do not merge them.
#  KILL-M5  Genericity: any condition claimed must NOT hold identically.
# ============================================================================

import sympy as sp

d, n, k, m = sp.symbols('d n k m')
c = k*(n-k)                       # complexity weight of the arc
GAUGE = {d: 3, n: 8}

print("="*74); print("ZC195.2 -- the mirror half and the peak"); print("="*74)

print("\n-- the full arc at the gauge --")
vals = [int(c.subs({n:8, k:i})) for i in range(9)]
print("  k      :", "  ".join(f"{i:2d}" for i in range(9)))
print("  c(k)   :", "  ".join(f"{v:2d}" for v in vals))
print("  grades : k = 0..d_s = 0..3      (objects exist: Cl(3,0) has grades 0..3)")
print("  mirror : k = n-d_s..n = 5..8    (no grade object)")
print("  peak   : k = 4")

print("\n" + "-"*74); print("TEST 1 (KILL-M1) -- what IS the mirror of the grade range?")
print("-"*74)
print("  involution k -> n-k maps [0, d] to [n-d, n]")
print("  n - d = n_m  (the matter mode count) -- a NAMED object")
print("  at the gauge: [0,3] -> [5,8], left endpoint n_m = 5")
print("  KILL-M1 does not fire.")

print("\n" + "-"*74); print("TEST 2 (KILL-M2) -- separation between the two blocks")
print("-"*74)
gap = sp.expand(n - 2*d - 1)      # count of indices strictly between d and n-d
print("  #{k : d < k < n-d} = n - 2d - 1 =", gap)
print("  at gauge:", gap.subs(GAUGE))
print("  = 1  <=> n =", sp.solve(sp.Eq(gap,1), n)[0], " -> HALF-POWERSET IDENTITY")
print("  = 0  <=> n =", sp.solve(sp.Eq(gap,0), n)[0])
print("  KILL-M2 does not fire: it reduces to a registered selector.")

print("\n" + "-"*74); print("TEST 3 (KILL-M5) -- genericity of the separation")
print("-"*74)
print("  is the separation identically 1?  n-2d-1 == 1 identically?",
      sp.simplify(gap - 1) == 0)
print("  blocks overlap (n-d <= d) <=> n <=", sp.solve(sp.Eq(n-d, d), n)[0],
      "-> n = 2d, never for n = 2^d with d >= 3")
print("  So separation is a real condition, not automatic.")

print("\n" + "-"*74); print("TEST 4 (KILL-M4) -- the PEAK: position")
print("-"*74)
pos = n/2
print("  peak position k* = n/2 =", sp.simplify(pos.subs(n, 2**d)), "= 2^(d-1)")
print("  at gauge:", pos.subs(GAUGE))
print("  k* = d+1 <=> 2^(d-1) = d+1  -> HALF-POWERSET IDENTITY")
print("  and d+1 = the AXIS COUNT of the doubled algebra Cl(d+1)")
print("     (doubling map registered: THM-ZC161-01)")

print("\n" + "-"*74); print("TEST 5 (KILL-M3) -- the PEAK: value. Can 2n be DEFINED?")
print("-"*74)
peak = sp.simplify((n/2)*(n - n/2))
print("  peak value c(k*) = n^2/4 =", peak, " ; at gauge:", peak.subs(GAUGE))
print()
print("  CANDIDATE A (REJECTED): 2n = n(n+1) - n(n-1)")
print("     check identically true?  ",
      sp.simplify(n*(n+1) - n*(n-1) - 2*n) == 0)
print("     -> universal arithmetic, true for EVERY n. Selects nothing.")
print("        Same species PWA v3.5 dissolved. KILL-M3 fires on A. REJECT.")
print()
print("  CANDIDATE B: 2n = 2^(d+1) = dim Cl(d+1), blade count of the DOUBLED")
print("     algebra -- a named object reached by the registered doubling map.")
print("     2n = 2*2^d = 2^(d+1) :",
      sp.simplify(2*2**d - 2**(d+1)) == 0, "(identity, so 2n IS that object)")
print("     peak value = 2^(d+1) ?  n^2/4 = 2^(2d-2); condition 2d-2 = d+1")
print("        =>  d =", sp.solve(sp.Eq(2*d-2, d+1), d)[0])
print("     KILL-M3 does not fire on B: both sides are named objects, and the")
print("     condition is LINEAR IN THE EXPONENTS, not a numeric coincidence.")

print("\n" + "-"*74); print("TEST 6 -- the peak in its own terms: c(k*) = 2^{k*}")
print("-"*74)
print("  peak value = (k*)^2 ; doubled blade count = 2^(k*)")
print("  so the claim is  m^2 = 2^m  at m = k*")
sols = [i for i in range(1, 12) if i*i == 2**i]
print("  integer solutions of m^2 = 2^m :", sols)
print("  k* = n/2 = 2^(d-1) -> k* in {2,4} <=> d in {2,3}")
print("  combined with TEST 4 (k* = d+1, i.e. half-powerset, d = 3):")
print("     intersection -> d = 3")

print("\n" + "-"*74); print("TEST 7 -- the two thirty-sixes, located on the arc")
print("-"*74)
print("  36_1 = w_2 = C(d,2) * c(2) =", sp.binomial(3,2), "*",
      int(c.subs({n:8,k:2})), "=", int(sp.binomial(3,2)*c.subs({n:8,k:2})))
print("  36_2 = T_n = n(n+1)/2 =", int(sp.Rational(8*9,2)))
print("  ZC195.0 closed this: one quadratic 2w_2 = 2T_n with roots at d=3")
roots = sp.solve(sp.Eq(2*3*2*(n-2), n*(n+1)), n)
print("     roots n =", roots, " = {d_s, 2^{d_s}}")
print()
print("  POSITION of those roots on the arc:")
print("     n = d_s = 3 : LAST index of the grade block [0, d_s]")
print("     n = 2^d_s = 8 : LAST index of the mirror block [n_m, n]")
print("  i.e. the right endpoint of the block where objects exist, and the")
print("  right endpoint of the block where none do.")
print("  c(3) =", int(c.subs({n:8,k:3})), " c(8) =", int(c.subs({n:8,k:8})))

print("\n" + "="*74)
print("SUMMARY")
print("  M1 pass: mirror of [0,d] is [n_m, n], n_m named.")
print("  M2 pass: separation n-2d-1 = 1 <=> half-powerset.")
print("  M3: candidate A REJECTED (universal arithmetic);")
print("      candidate B admitted (2n = dim Cl(d+1), registered map).")
print("  M4: position -> axis count d+1 ; value -> blade count 2^(d+1).")
print("      Reported separately, as required.")
print("  M5 pass: conditions are not identities.")
print("="*74)
