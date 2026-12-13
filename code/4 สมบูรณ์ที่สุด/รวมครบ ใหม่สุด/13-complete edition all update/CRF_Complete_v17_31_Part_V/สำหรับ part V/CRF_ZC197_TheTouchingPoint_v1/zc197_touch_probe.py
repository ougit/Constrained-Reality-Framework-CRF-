#!/usr/bin/env python3
"""
zc197_touch_probe.py -- Probe class (Governance Manifest v2.4, Taxonomy Sec 0)
One paper, one arc; does NOT enter the Rule 8 registry.

Pre-committed kill conditions (PWA-19), registered before any output was read:

  KILL-T1  ownership of the asymptote.  If the leading-order cubic is
           unchanged when M_2 is replaced by M_0, M_1, by a bare constant,
           by n(n+1), or by nothing at all, then the asymptotic slope is a
           property of the determinant and NOT of M_2, and any claim that
           "18 has its own curve" dies.
  KILL-T2  exactness of the touch.  If n = 2^{d_s} = 8 is not an exact root
           of F(3,n), the touching point is numerical and the whole reading
           dies.
  KILL-T3  admissibility of a numeric match.  Any proposed closed form for
           a* that is transcendental or of algebraic degree != 3 is
           inadmissible by algebraic contradiction, not by proximity.
           Numerical closeness is registered as inadmissible in advance.
  KILL-T4  uniqueness of the integer touch.  If n = 2^d meets the upper
           branch of F = 0 at more than one integer d, the touch is not a
           selector.

PWA-23 is in force: values of d other than d_s are readings of the same
objects away from the crystallisation point.  They are NOT negative
evidence and are never used as such here.

Exact symbolic arithmetic (sympy).  No engine.  No RNG.  No seeds.
"""
import sympy as sp

d, n, a = sp.symbols('d n a')


def determinant():
    """ZC192's allocation determinant |AD - CB|, symbolic in (d, n)."""
    nm = n - d
    C = n * (n + 1)          # total budget
    B = d * (n - 1)          # space share  (ZC191)
    A = C - B                # matter share (ZC191)
    D = nm * (nm + 1)        # matter sector budget
    return sp.expand(A * D - C * B)


def field(k):
    """ZC196's joint field entry M_k = C(d,k)(n-k), binomial expanded."""
    num = sp.Integer(1)
    for j in range(k):
        num *= (d - j)
    return sp.Rational(1, sp.factorial(k)) * num * (n - k)


def leading_cubic(subtracted):
    """Leading d^4 coefficient of (det - subtracted) under n = a*d."""
    G = sp.expand(sp.expand(determinant() - subtracted).subs(n, a * d))
    Q = sp.Poly(G, d)
    return sp.factor(sp.simplify(Q.coeff_monomial(d ** Q.degree())))


def report():
    o = []
    det = determinant()
    F = sp.expand(det - field(2))

    o.append("=== F(d,n) = det - M_2, collected in n ===")
    P = sp.Poly(F, n)
    for (e,), c in zip(P.monoms(), P.coeffs()):
        o.append(f"   n^{e}: {sp.factor(c)}")

    o.append("")
    o.append("=== KILL-T1 : who owns the asymptote? ===")
    for lbl, s in [("nothing removed", sp.Integer(0)),
                   ("M_0", field(0)), ("M_1", field(1)),
                   ("M_2", field(2)), ("M_3", field(3)),
                   ("bare 18", sp.Integer(18)),
                   ("n(n+1)", n * (n + 1)),
                   ("10^6 * M_2", 10**6 * field(2))]:
        o.append(f"   det - {lbl:14s} -> {leading_cubic(s)}")
    o.append("   VERDICT: identical for all but M_3 (whose own degree in d")
    o.append("   reaches the leading order).  KILL-T1 FIRES: the slope")
    o.append("   belongs to the determinant, not to M_2.")

    o.append("")
    o.append("=== KILL-T2 : is the touch exact? ===")
    F3 = sp.factor(sp.expand(F.subs(d, 3)))
    o.append(f"   F(3,n) = {F3}")
    o.append(f"   F(3,8) = {sp.expand(F.subs({d: 3, n: 8}))}")
    o.append("   rational roots of the cofactor n^3-2n^2+3n-3 : "
             f"{sp.Poly(n**3-2*n**2+3*n-3, n).ground_roots()}")
    o.append("   VERDICT: n=8 splits off as the unique rational root. "
             "KILL-T2 DISCHARGED.")

    o.append("")
    o.append("=== the intersection condition in closed form ===")
    o.append("   AD ~ d^4 a(a-1)^3   ;   CB ~ d^4 a^3")
    o.append("   => (a-1)^3 = a^2 , equivalently a^3-4a^2+3a-1 = 0")
    cub = a**3 - 4*a**2 + 3*a - 1
    o.append(f"   irreducible over Q : {sp.factor_list(cub)}")
    o.append(f"   discriminant       : {sp.discriminant(cub, a)}")
    root = [complex(x).real for x in sp.solve(cub, a)
            if abs(complex(x).imag) < 1e-12][0]
    o.append(f"   real root a*       : {root:.12f}")
    o.append("   with a = n/d and a-1 = n_m/d :  n_m^3 = d * n^2")

    o.append("")
    o.append("=== KILL-T3 : proposed closed forms for a* ===")
    o.append("   a* is a root of an irreducible cubic over Q, so it is an")
    o.append("   algebraic number of degree exactly 3.")
    for lbl, val, why in [
        ("pi", 3.14159265358979, "transcendental -> degree undefined over Q"),
        ("sqrt(2)+sqrt(3)", 3.14626437, "algebraic of degree 4"),
        ("sqrt(10)", 3.16227766, "algebraic of degree 2"),
        ("d_s = 3", 3.0, "rational -> degree 1"),
    ]:
        o.append(f"   {lbl:16s} {val:.8f}  |diff|={abs(val-root):.8f}  "
                 f"INADMISSIBLE: {why}")
    o.append("   VERDICT: all refused by algebraic contradiction. "
             "Proximity was registered inadmissible before the numbers "
             "were computed.  KILL-T3 DISCHARGED.")

    o.append("")
    o.append("=== KILL-T4 : where does n = 2^d sit relative to the branch? ===")
    o.append("   d | upper root of F=0 |   2^d   | family line is")
    for dd in [2, 3, 4, 5, 6, 7]:
        rs = [complex(x).real for x in sp.nroots(sp.Poly(F.subs(d, dd), n))
              if abs(complex(x).imag) < 1e-9]
        up = max(rs)
        pos = ("BELOW" if 2**dd < up - 1e-9 else
               "ON" if abs(2**dd - up) < 1e-9 else "ABOVE")
        o.append(f"   {dd} | {up:17.6f} | {2**dd:7d} | {pos}")
    o.append("   VERDICT: BELOW at d=2, ON at d=3, ABOVE from d=4 onward and")
    o.append("   never returning (2^d exponential vs a*d linear).")
    o.append("   Exactly one integer contact.  KILL-T4 DISCHARGED.")

    o.append("")
    o.append("=== is the gauge inside the asymptotic regime? ===")
    o.append(f"   a at gauge = 8/3 = {8/3:.9f}   vs  a* = {root:.9f}")
    o.append("   n_m^3 = 125   d*n^2 = 192   -> NOT equal.")
    o.append("   The asymptotic form describes the branch the gauge point")
    o.append("   sits at the start of; it does not explain the gauge.")
    return "\n".join(o)


if __name__ == "__main__":
    print(report())
