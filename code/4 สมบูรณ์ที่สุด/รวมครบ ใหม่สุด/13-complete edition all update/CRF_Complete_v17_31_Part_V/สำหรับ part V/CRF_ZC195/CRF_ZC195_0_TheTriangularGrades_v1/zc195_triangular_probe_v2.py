#!/usr/bin/env python3
# ============================================================================
# zc195_triangular_probe.py  --  companion to CRF_ZC195_TheTriangularGrades_v1
#
# CLASS: Probe (Governance Manifest v2.4, Section 0).  One pre-committed
#        question, one paper.  NOT registered under Rule 8.  Provenance lives
#        with ZC195.
#
# QUESTION: every grade term w_k of the K35 budget is a triangular number at
#   the canonical gauge.  What CONDITION on (d_s, n) is each triangularity,
#   written as an identity?
#
# PRE-COMMITTED KILL CONDITIONS (fixed before the first run; verdicts read
# once, after completion):
#
#   KILL-B1  If, for a STRUCTURALLY NAMED index m, the condition w_k = T_m
#            does not reduce to a selector already registered in the corpus,
#            that grade is NOT a member of the family.  It is recorded as an
#            unregistered condition.  It is NOT rescued by trying further
#            index expressions until one works.
#
#   KILL-B2  If two named indices give the same value at the canonical gauge
#            but non-equivalent general conditions, the coat ambiguity is
#            REPORTED (OBS-ZC191-01 manner), never resolved by choosing.
#
#   KILL-B3  No claim may rest on evaluating anything at d_s != 3 (PWA-23).
#            n is carried as a FREE symbol; n = 2^{d_s} is imposed only where
#            explicitly declared.
#
# ADMISSION RULE FOR INDICES (fixed before computing; see PM-ZC195-03):
#   an index expression is admissible only if it is a named object of the
#   framework -- d_s, n, n_m, n-1, n-2, 2 d_s, n_m + 1.  Ad-hoc polynomials
#   are inadmissible.  Without this rule the method manufactures selectors.
#
# Exact rational arithmetic only.  No floating point.  No engine.
# ============================================================================

import sympy as sp

d, n = sp.symbols('d n', positive=True)     # d = d_s ; n carried FREE
nm = n - d                                   # matter mode count

def T(m):
    return sp.Rational(1, 2) * m * (m + 1)

# grade weights as identities (Part B: w_k = C(d,k) k (n-k)), n free
w1   = d * (n - 1)                           # ZC191
w2   = d * (d - 1) * (n - 2)                 # ZC192
wtop = d * (n - d)                           # = d * n_m   (stated in ZC195)

GAUGE = {d: 3, n: 8}

def report(tag, weight, index_expr, index_name):
    cond = sp.factor(sp.expand(2 * weight - index_expr * (index_expr + 1)))
    sols = sp.solve(sp.Eq(2 * weight, index_expr * (index_expr + 1)), n)
    print(f"\n  [{tag}]  w = T_({index_name})")
    print(f"     index at gauge  : {sp.simplify(index_expr.subs(GAUGE))}")
    print(f"     condition (= 0) : {cond}")
    print(f"     solved for n    : {sols}")
    return cond

print("=" * 74)
print("ZC195 -- grade triangularity probe")
print("=" * 74)

print("\n-- grade weights, n free --")
print("  w_1   =", sp.factor(w1))
print("  w_2   =", sp.factor(w2))
print("  w_top =", sp.factor(wtop), "   ( = d_s * n_m )")
print("  at gauge:", [int(x.subs(GAUGE)) for x in (sp.Integer(0), w1, w2, wtop)])

print("\n-- triangular indices at the canonical gauge --")
for k, v in [(0, 0), (1, 21), (2, 36), (3, 15)]:
    m = 0 if v == 0 else (sp.sqrt(8 * v + 1) - 1) / 2
    print(f"  w_{k} = {v:3d}  ->  T_{sp.nsimplify(m)}")

print("\n" + "-" * 74)
print("GRADE 1  (admissible indices equal to 6 at the gauge)")
print("-" * 74)
report("A", w1, 2 * d,  "2 d_s")
report("B", w1, n - 2,  "n-2")
report("C", w1, nm + 1, "n_m + 1")
print("\n  KILL-B2 check -- do the coats agree under n = 2d+2 ?")
print("    (n-2)   - 2d  ->", sp.simplify((n - 2 - 2 * d).subs(n, 2 * d + 2)))
print("    (n_m+1) - 2d  ->", sp.simplify((nm + 1 - 2 * d).subs(n, 2 * d + 2)))
print("    verdict: {2d_s, n-2} are ONE coat; n_m+1 is a DIFFERENT curve.")
print("             Reported, not chosen (OBS-ZC195-01).")

print("\n" + "-" * 74)
print("GRADE 2")
print("-" * 74)
c2 = report("A", w2, n, "n")
print("    at d_s = 3      :", sp.factor(sp.expand(c2.subs(d, 3))))
print("    verdict: irreducible over Z[d,n]; NOT a registered selector.")
print("             KILL-B1 fires -> recorded as unregistered condition.")
print("             This is GAP-ZC192-01, narrowed.")

print("\n" + "-" * 74)
print("TOP GRADE")
print("-" * 74)
report("A", wtop, nm,    "n_m")
report("B", wtop, n - 3, "n-3")
print("\n  reading of coat A:  n_m (2 d_s - n_m - 1) = 0")
print("    -> n_m = 2 d_s - 1  -> n = 3 d_s - 1")
print("    -> with n = 2^d_s :  3 d_s = 2^{d_s} + 1   = KEY IDENTITY")

print("\n" + "-" * 74)
print("COR-ZC195-01  --  w_top = |Z_15| is forced")
print("-" * 74)
print("  w_top      = d_s * n_m            (identity, every gauge)")
print("  |Z_15|     = T_{n_m}              (THM-Z101, closed)")
print("  equal iff  : n_m = 2 d_s - 1      = Key Identity")
print("  at gauge   :", int(wtop.subs(GAUGE)), "=", int(T(nm).subs(GAUGE)))
print("  disposition: PWA-43 Type 3 -- reach recorded, NOTHING promoted.")
print("               E4 demotion stands undisturbed.")

print("\n" + "-" * 74)
print("OBS-ZC195-02  --  specimen of an exponential-layer root (FENCED)")
print("-" * 74)
lhs = sp.expand(w2 + wtop - w1)
rhs = sp.expand(nm * (nm + 1))
print("  w_2 + w_top - w_1 =", sp.factor(lhs))
print("  n_m (n_m + 1)     =", sp.factor(rhs))
print("  difference at d=3 =", sp.factor(sp.expand((lhs - rhs).subs(d, 3))))
print("  -> root is (n - 8) = (n - 2^{d_s}), NOT (d_s - 3).")
print("  Specimen only.  DEF-RN07: not adopted as a link.")

print("\n" + "=" * 74)
print("END -- all statements above are exact symbolic factorisations.")
print("No evaluation at d_s != 3 supports any claim (PWA-23, KILL-B3).")
print("=" * 74)


##############################################################################
# PASS 2 (v2) -- KILL-C: walking the registry entry by entry.
# Added after the author observed that pass 1 discharged KILL-B1 by
# recognition rather than by test.  See PM-ZC195-05.
##############################################################################

import sympy as sp

d, n = sp.symbols('d n')

# ---- the grade-2 triangularity curve (ZC195 THM-01, grade 2) ----
G2 = sp.expand(2*d*(d-1)*(n-2) - n*(n+1))

# ---- registered selector curves, as n(d) or F(d,n)=0 ----
REG = {
 "half-powerset  n = 2d+2"          : n - (2*d + 2),
 "Key Identity   n = 3d-1"          : n - (3*d - 1),
 "ZC138/K35 locus n=(d^2+d+4)/(2(d-2))": sp.together(n - (d**2+d+4)/(2*(d-2))),
 "ZC191 share-lock n = d^2-1"       : n - (d**2 - 1),
 "the exponential n = 2^d"          : None,   # handled separately (transcendental)
}

print("="*74); print("TEST 1 -- is the grade-2 curve IDENTICAL to a registered one?"); print("="*74)
print("  grade-2 curve F(d,n) = 0 with F =", sp.factor(G2))
print("  degree in n:", sp.degree(sp.Poly(G2, n)), " -> two branches; registered ones are single-valued\n")
for k, v in REG.items():
    if v is None: continue
    num = sp.numer(sp.together(v))
    q, r = sp.div(sp.Poly(G2, n), sp.Poly(num, n))
    print(f"  {k:38s} divides G2? remainder = {sp.factor(r.as_expr())}")
print("\n  VERDICT: no registered curve divides the grade-2 quadratic.")
print("           KILL-C1 does NOT fire -- the curves are not identical.")

print("\n" + "="*74); print("TEST 2 -- the two branches of the grade-2 curve"); print("="*74)
roots = sp.solve(sp.Eq(2*d*(d-1)*(n-2), n*(n+1)), n)
print("  general roots n(d):")
for r_ in roots: print("    ", sp.simplify(r_))
print("  at d = 3:", sorted(sp.simplify(r_.subs(d,3)) for r_ in roots))
print("  note: {3, 8} = {d_s, 2^{d_s}} at the canonical gauge.")

print("\n" + "="*74); print("TEST 3 -- does n = d (the DIAGONAL) lie on the grade-2 curve?"); print("="*74)
diag = sp.factor(G2.subs(n, d))
print("  G2 |_{n=d} =", diag)
print("  zeros      :", sp.solve(sp.Eq(diag, 0), d))
print("  -> the grade-2 curve meets the diagonal n = d_s ONLY at d_s = 3")
print("     (discarding d = 0 and d = 1/2 as non-integral/degenerate).")
print("  THIS IS THE ZC138 MECHANISM: 'the form-consistency locus crosses")
print("  its diagonal uniquely at d_s = 3' (THM-ZC138-01, fourth reason).")

print("\n" + "="*74); print("TEST 4 -- GENERICITY GUARD: do the other curves also meet n = d?"); print("="*74)
print("  A property shared by every curve selects nothing.  Check each:\n")
for k, v in REG.items():
    if v is None: continue
    num = sp.numer(sp.together(v))
    hit = sp.simplify(num.subs(n, d))
    sols = sp.solve(sp.Eq(hit, 0), d)
    print(f"  {k:38s} n=d at d = {sols}")
print("\n  and the ZC138 SMOOTH PART L(d) = d/2 + 3/2:")
L = d/2 + sp.Rational(3,2)
print("     L(d) - d =", sp.simplify(L - d), " -> zero at d =", sp.solve(sp.Eq(L, d), d))
print("\n  VERDICT: only ZC138's smooth part and the grade-2 curve meet the")
print("           diagonal at d = 3.  The property is NOT generic.")
print("           KILL-C2 FIRES: grade 2 is registered under a different")
print("           description, not unregistered.")

print("\n" + "="*74); print("TEST 5 -- are the two diagonal-crossings the SAME statement?"); print("="*74)
print("  ZC138  : K35 locus  S(d)=n(n+1)  crosses n=d uniquely at d=3")
print("  ZC195  : grade-2 curve w_2 = T_n crosses n=d uniquely at d=3")
K35locus = sp.together(n - (d**2+d+4)/(2*(d-2)))
print("\n  K35 locus at n=d :", sp.factor(sp.numer(K35locus).subs(n, d)),
      "-> d =", sp.solve(sp.Eq(sp.numer(K35locus).subs(n,d),0), d))
print("  grade-2   at n=d :", diag, "-> d = 3 (nondegenerate root)")
print("\n  The two POLYNOMIALS differ; both vanish at d=3 on the diagonal.")
print("  Whether this is one mechanism or two is NOT settled here.")
print("  Reported as an open comparison, not asserted as identity.")

print("\n" + "="*74); print("TEST 6 -- is w_2 = T_n at n=d_s a degenerate/trivial solution?"); print("="*74)
print("  at n = d = 3 :  w_2 = 3*2*(3-2) = 6 ;  T_3 = 3*4/2 = 6  -> equal")
print("  but n = d_s = 3 is NOT a physical gauge (n must be 2^{d_s} = 8).")
print("  The diagonal point is a formal solution of the curve, not a state.")
print("  This is what makes the crossing a SELECTOR rather than a rival gauge")
print("  -- exactly ZC138's own reading.")


##############################################################################
# PASS 3 (v2) -- KILL-D: closure attempt for GAP-ZC192-01.
##############################################################################

import sympy as sp
d, n = sp.symbols('d n')

print("="*74); print("STEP 0 -- test the external 'two faces' pairing"); print("="*74)
geo = d**2 - 5*d - 4                       # K35 full locus on the diagonal
dyn = sp.factor(d*(d-3)*(2*d-1))           # grade-2 curve on the diagonal
print("  'Geometric Locus'  d^2-5d-4  at d=3 :", geo.subs(d,3))
print("     roots:", sp.solve(geo, d))
print("  'Dynamic Selector' d(d-3)(2d-1) at d=3 :", dyn.subs(d,3))
print("     roots:", sp.solve(dyn, d))
print("\n  KILL-D1: does d^2-5d-4 vanish at 3?  ->", geo.subs(d,3) == 0)
print("  VERDICT: it does NOT.  The two polynomials are not two faces of one")
print("           object -- one of them does not select 3 at all.")
print("           ZC138's selector lives in the SMOOTH PART L=d/2+3/2, whose")
print("           diagonal condition is (3-d)/2.  Pairing REJECTED.")

print("\n" + "="*74); print("STEP 1 -- root structure of every grade curve (n free)"); print("="*74)
curves = {
 "grade 1  : 2w_1 - 2T_{2d}"  : sp.expand(2*d*(n-1) - 2*d*(2*d+1)),
 "grade 2  : 2w_2 - 2T_n"     : sp.expand(2*d*(d-1)*(n-2) - n*(n+1)),
 "top grade: 2w_top - 2T_{nm}": sp.expand(2*d*(n-d) - (n-d)*(n-d+1)),
}
for k,v in curves.items():
    p = sp.Poly(v, n)
    print(f"\n  {k}")
    print(f"     degree in n : {p.degree()}")
    print(f"     factored    : {sp.factor(v)}")
    print(f"     roots n(d)  : {[sp.simplify(r) for r in sp.solve(sp.Eq(v,0), n)]}")

print("\n" + "="*74); print("STEP 2 -- KILL-D3: does the TOP-GRADE curve factor for ALL d?"); print("="*74)
top = sp.factor(sp.expand(2*d*(n-d) - (n-d)*(n-d+1)))
print("  2w_top - 2T_{nm} =", top)
print("  -> roots  n = d   (the matter-free line, n_m = 0)")
print("           n = 3d-1 (the Key Identity line)")
print("  This factorisation holds IDENTICALLY in d.  KILL-D3 does not fire.")
print("  Reason it is automatic: on n=d we have n_m=0, so w_top = d*n_m = 0")
print("  and T_{n_m} = T_0 = 0.  Both sides vanish; the diagonal is free.")

print("\n" + "="*74); print("STEP 3 -- KILL-D2: does the GRADE-2 curve factor the same way at d=3?"); print("="*74)
g2 = sp.expand(2*d*(d-1)*(n-2) - n*(n+1))
print("  general :", sp.factor(g2), "  <- irreducible over Q[d,n]")
print("  at d=3  :", sp.factor(g2.subs(d,3)))
print("  target  : -(n - d_s)(n - 2^{d_s}) = -(n-3)(n-8)")
print("  KILL-D2 fires? ->", sp.simplify(sp.expand(g2.subs(d,3)) + sp.expand((n-3)*(n-8))) != 0)
print("  (False = the factorisation matches the target exactly.)")

print("\n" + "="*74); print("STEP 4 -- KILL-D4 genericity: is the diagonal a root of EVERY grade?"); print("="*74)
for k,v in curves.items():
    on_diag = sp.factor(v.subs(n, d))
    sols = sp.solve(sp.Eq(on_diag,0), d)
    print(f"  {k:30s} |_(n=d) = {on_diag}")
    print(f"  {'':30s}   zeros = {sols}")
print("\n  grade 1  : never (d = -2 only)")
print("  grade 2  : ONLY at d = 3 (nondegenerate root)")
print("  top grade: identically zero -- free for all d")
print("  KILL-D4 does not fire: the property is not generic.")

print("\n" + "="*74); print("STEP 5 -- the closure statement, and its uniqueness"); print("="*74)
print("  CLAIM: the grade-2 curve acquires, at d_s = 3 and only there, the")
print("         factorisation structure the top-grade curve has identically:")
print("             (n - d_s) x (n - [second root])")
print("         and its second root is then exactly 2^{d_s}.")
print()
print("  Requirement A (diagonal is a root): d(d-3)(2d-1) = 0  -> d = 3")
print("  Requirement B (second root = 2^d) : by Vieta, given root n=d,")
print("                 product of roots = 4d(d-1)  =>  second root = 4(d-1)")
sec = 4*(d-1)
print("                 second root = 4(d-1); at d=3 ->", sec.subs(d,3))
print("                 equals 2^d iff 4(d-1) = 2^d  <=>  2^{d-2} = d-1")
for k in range(2,9):
    print(f"                    d={k}: 2^(d-2)={2**(k-2):4d}  d-1={k-1:4d}  {'MATCH' if 2**(k-2)==k-1 else ''}")
print("\n  A alone gives d=3.  B alone gives d in {2,3}.  A and B together: d=3.")
print("  Note the SHAPE of B: 2^{d-2} = d-1, the half-powerset identity")
print("  2^{d-1} = d+1 with the index shifted by one.  Their ratio forces")
print("  2 = (d+1)/(d-1), i.e. d = 3.")

print("\n" + "="*74); print("STEP 6 -- what the top grade's second root is"); print("="*74)
print("  top grade second root : n = 3d-1  -> at d=3: 8")
print("  grade 2 second root   : n = 4(d-1) -> at d=3: 8")
print("  both land on 2^{d_s} = 8, by different routes:")
print("     top grade via the KEY IDENTITY      3d = 2^d + 1")
print("     grade 2  via the SHIFTED IDENTITY   2^{d-2} = d-1")
print("  and 3d-1 = 4(d-1) iff d = 3.")
print("\n" + "="*74)

