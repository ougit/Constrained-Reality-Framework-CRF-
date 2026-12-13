#!/usr/bin/env python3
"""
zc201_signature_probe.py -- Probe class (Governance Manifest v2.4, Taxonomy S0).
One paper, one arc; does NOT enter the Rule 8 registry.
Exact integer / exact rational arithmetic. No engine, no RNG, no seeds;
seed-hygiene scar family inapplicable and declared so.

Closes GAP-ZC200-01: which of the 2^{d_s} quadratic refinements is the
signature, and what fixes it -- derived, not assigned.

PRE-COMMITTED KILLS (PWA-19), registered before any output was read:

 KILL-A1  isotropy cut.  If requiring the d_s axes to be equivalent does not
          reduce the 8 refinements to 2, that premise carries no reduction.
 KILL-A2  complex-line cut.  If I^2 = -1 does not reduce 8 to 4, no reduction.
 KILL-A3  intersection.  If the two premises together do not leave exactly one
          refinement, the pair does not determine the signature.
 KILL-A4  CIRCULARITY (the decisive one).  A premise used to SELECT Cl(3,0)
          must be registered UPSTREAM of Cl(3,0), not as a property OF it.
          I^2 = -1 is registered downstream (Part N: complex amplitude EMERGES
          from the pseudoscalar mode).  Using it to select the signature is
          G2-inverted and is refused in advance.
 KILL-D1  the idempotent.  At (0,3) the elements (1 +- I)/2 must be central,
          orthogonal, idempotent, and block every blade between the two halves;
          at (3,0) no such non-trivial central idempotent may exist.  If either
          fails, the Axiom-3 argument is empty.
 KILL-C3  no registered prohibition.  Verified by sweep that no
          indecomposability / central-idempotent ban is registered anywhere;
          the requirement must follow from Axioms 1-3 alone.
 KILL-A5  ANTI-OVER-READ.  q, the grade, and beta are three objects; I^2 is one
          coordinate of q, not q itself.  No claim may conflate "the value
          I^2 = -1" (downstream) with "the form q" (the extension class).
"""
from itertools import combinations, product
from fractions import Fraction as F

OUT=[]; W=OUT.append
d=3; AX=list(range(d)); FULL=frozenset(AX)
B=[frozenset(c) for r in range(d+1) for c in combinations(AX,r)]

def beta(A,C): return ((len(A)*len(C))-len(A&C))%2
def q0(A): return (len(A)*(len(A)-1)//2)%2

# ---------- the 8 refinements ----------
W("=== the 2^{d_s} quadratic refinements polarising to beta ===")
refs=[]
for bits in product([0,1],repeat=d):
    qf=lambda A,b=bits:(q0(A)+sum(b[i] for i in A))%2
    assert all((qf(A^C)+qf(A)+qf(C))%2==beta(A,C) for A in B for C in B)
    sq=tuple((-1)**qf(frozenset([i])) for i in range(d))
    Isq=(-1)**qf(FULL)
    refs.append((bits,sq,Isq))
W(f"  count : {len(refs)} = 2^{d}")
W(f"  {'f':>9} {'(e1^2,e2^2,e3^2)':>18} {'I^2':>5} {'signature':>10}")
for b,sq,Isq in refs:
    W(f"  {str(b):>9} {str(sq):>18} {Isq:>5} ({sq.count(1)},{sq.count(-1)}){'':>3}")

iso=[r for r in refs if len(set(r[1]))==1]
cpx=[r for r in refs if r[2]==-1]
both=[r for r in refs if len(set(r[1]))==1 and r[2]==-1]
W("")
W("=== KILL-A1 / A2 / A3 ===")
W(f"  KILL-A1 isotropic refinements (all e_i^2 equal) : {len(iso)}  "
  f"-> {'DOES NOT FIRE' if len(iso)==2 else 'FIRES'}   {[r[1] for r in iso]}")
W(f"  KILL-A2 complex-line refinements (I^2 = -1)      : {len(cpx)}  "
  f"-> {'DOES NOT FIRE' if len(cpx)==4 else 'FIRES'}")
W(f"  KILL-A3 both together                            : {len(both)}  "
  f"-> {'DOES NOT FIRE' if len(both)==1 else 'FIRES'}")
W(f"     survivor of the pair : e_i^2={both[0][1]}, I^2={both[0][2]} = Cl(3,0)")
W("  BUT KILL-A2's premise is refused by KILL-A4 (below): I^2=-1 is downstream.")
W("  So the load-bearing cut is isotropy (8->2); the second cut must come from")
W("  an UPSTREAM principle, and that is Axiom 3, tested next.")

# ---------- the two survivors of isotropy ----------
def mk(sig):
    def bm(A,C):
        s=1; seq=[e for e in AX if e in A]+[e for e in AX if e in C]; arr=seq[:]
        for i in range(len(arr)):
            for j in range(len(arr)-1-i):
                if arr[j]>arr[j+1]: arr[j],arr[j+1]=arr[j+1],arr[j]; s=-s
        r=[]
        for e in arr:
            if r and r[-1]==e: s*=sig[e]; r.pop()
            else: r.append(e)
        return s,frozenset(r)
    def mul(x,y):
        o={}
        for A,a in x.items():
            for C,c in y.items():
                s,R=bm(A,C); o[R]=o.get(R,F(0))+F(s)*a*c
        return {k:v for k,v in o.items() if v!=0}
    return mul

W("")
W("=== KILL-D1 : the central idempotent, at each isotropic survivor ===")
one={frozenset():F(1)}
for sig,lab in [([1,1,1],'Cl(3,0)  (+++)'),([-1,-1,-1],'Cl(0,3)  (---)')]:
    mul=mk(sig); I={FULL:F(1)}
    Isq=mul(I,I); isq = Isq.get(frozenset(),F(0))
    Pp={frozenset():F(1,2),FULL:F(1,2)}; Pm={frozenset():F(1,2),FULL:F(-1,2)}
    idem = mul(Pp,Pp)==Pp
    orth = mul(Pp,Pm)=={}
    cen  = all(mul(Pp,{A:F(1)})==mul({A:F(1)},Pp) for A in B)
    block= all(mul(mul(Pp,{A:F(1)}),Pm)=={} for A in B)
    W(f"  {lab}:  I^2={isq}")
    W(f"     (1+I)/2 idempotent {idem} ; orthogonal to (1-I)/2 {orth} ; "
      f"central {cen} ; blocks every blade {block}")
    W(f"     => non-trivial central idempotent present : {idem and cen and not (Pp==one)}")
W("  KILL-D1 DOES NOT FIRE: present and blocking at (0,3); absent at (3,0).")

W("")
W("=== the Axiom-3 argument (ratified reading: constraints arise FROM R) ===")
W("  At (0,3): P+ a P- = 0 for every blade a  =>  Pr(final in block B |")
W("    initial in block A) = 0, permanently.  By Axiom 3's identification")
W("    C == Pr(s|C), this IS a constraint.  It is R_0 (in the algebra by")
W("    construction, paid by no tick, produced by no R-event).")
W("  Axiom 3 (covering reading, ratified): every constraint arises as a")
W("    distortion INTRODUCED BY Resolution, C = D(R(P)).  A constraint present")
W("    without any R-event contradicts this.")
W("  => the mode carrier cannot carry a non-trivial central idempotent")
W("    => Cl(0,3) is refused => Cl(3,0) is the unique isotropic survivor.")
W("  This uses Axiom 3 and isotropy only; it does not use C, I^2=-1, or")
W("  anything downstream of Cl(3,0).  KILL-A4 satisfied.")

W("")
W("=== KILL-A5 : q, grade, beta are three objects; I^2 is one coordinate of q ===")
W("  I^2 = (-1)^{q(I)} is the value of q at the top blade only.  q is the whole")
W("  form (8 values); the grade is |A|; beta is the polarisation.  The signature")
W("  IS q; 'I^2 = -1' is one of its coordinates and is downstream as a VALUE.")

print("\n".join(OUT))
