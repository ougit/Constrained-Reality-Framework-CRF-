#!/usr/bin/env python3
"""
zc198_coefficient_probe.py -- Probe class (Governance Manifest v2.4, Taxonomy S0)
One paper, one arc; does NOT enter the Rule 8 registry.
Exact symbolic arithmetic (sympy). No engine. No RNG. No seeds.

Pre-committed kill conditions (PWA-19), registered before any output was read:
  KILL-C1 ladder.  If |c_1| != d^4-(d-1)^4 as polynomials, the power-difference
          ladder reading dies at c_1 and must be reported as two rungs only.
  KILL-C2 identities.  Each coefficient reading must hold as an IDENTITY in d,
          not at d=3.  Any that holds only at the gauge is fenced, never
          reported as structure.
  KILL-C3 arc-as-total novelty.  Part B's S(d_s) is a BINOMIALLY WEIGHTED sum
          over k<=d_s.  If it equals the unweighted full-range total, the
          "first appearance" claim in THM-ZC198-02 dies.

PWA-23 in force: coefficient values at d != d_s describe the polynomial's
shape.  They are curve measurements, never negative evidence.
"""
import sympy as sp
from sympy import binomial as C

d, n, k = sp.symbols('d n k')

nm = n - d
B = d*(n-1); Ctot = n*(n+1); A = Ctot - B; D = nm*(nm+1)
M2 = sp.Rational(1,2)*d*(d-1)*(n-2)
F = sp.expand(A*D - Ctot*B - M2)
P = sp.Poly(F, n)
co = {e: sp.expand(P.coeff_monomial(n**e)) for e in range(5)}

Sarc = sp.Rational(1,6)*d*(d**2-1)          # sum_{k=0}^{d} k(d-k)

print("=== F(d,n), collected in n ===")
for e in range(4, -1, -1):
    print("   n^%d : %-34s  d=3 -> %s" % (e, sp.factor(co[e]), co[e].subs(d,3)))

print("\n=== KILL-C2 : each reading as an identity in d ===")
checks = [
 ("c_3 = -2[d^2-(d-1)^2]",  co[3], -2*(d**2-(d-1)**2)),
 ("c_2 =  [d^3-(d-1)^3]",   co[2],  d**3-(d-1)**3),
 ("c_1 = -[6*Sarc + C(d,2)]", co[1], -(6*Sarc + C(d,2))),
 ("c_0 =   6*Sarc",         co[0],  6*Sarc),
]
for name, lhs, rhs in checks:
    print("   %-26s identity? %s" % (name, sp.simplify(sp.expand(lhs-rhs)) == 0))
print("   Sarc closed form check :",
      sp.simplify(sp.summation(k*(d-k), (k, 0, d)) - Sarc) == 0)

print("\n=== KILL-C1 : does the power ladder continue to c_1? ===")
lad = sp.expand(d**4-(d-1)**4)
print("   d^4-(d-1)^4 =", lad, "   |c_1| =", sp.expand(-co[1]))
print("   equal as polynomials :", sp.simplify(lad + co[1]) == 0)
print("   at d=3 : %s vs %s" % (lad.subs(d,3), (-co[1]).subs(d,3)))
print("   -> KILL-C1 FIRES.  Two rungs, then the ladder stops.")

print("\n=== COR-ZC198-01 ===")
print("   |c_1| - |c_0| =", sp.factor(sp.expand(-co[1] - co[0])),
      "  == C(d,2)?", sp.simplify(sp.expand(-co[1]-co[0]) - C(d,2)) == 0)

print("\n=== KILL-C3 : is the arc total the same as Part B's S(d_s)? ===")
S_partB = sp.simplify(sp.summation(C(d,k)*k*(n-k), (k, 0, d)))
print("   Part B  S(d_s) at d=3 :", S_partB.subs({d:3, n:8}))
print("   unweighted arc total  : Sarc(3) =", Sarc.subs(d,3),
      " ;  Sarc(8) =", Sarc.subs(d,8))
print("   equal? ", S_partB.subs({d:3,n:8}) == Sarc.subs(d,3))
print("   -> KILL-C3 does not fire: 72 != 4.  The two sums are different objects.")

print("\n=== FENCED : |c_1| = d^3 is gauge-only ===")
for dd in range(2, 7):
    print("   d=%d : |c_1| = %-4s   d^3 = %-4s   equal=%s"
          % (dd, (-co[1]).subs(d,dd), dd**3, (-co[1]).subs(d,dd) == dd**3))

print("\n=== inner factors (OBS-ZC198-01, no map claimed) ===")
print("   c_3 factors :", sp.factor(co[3]), "  -> inner 2d-1 ; at d=3 ->", (2*d-1).subs(d,3))
print("   c_0 factors :", sp.factor(co[0]), "  -> inner d^2-1 ; at d=3 ->", (d**2-1).subs(d,3))
