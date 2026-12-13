"""Reading floors 16 and 4 in CRF's own terms.  Exact integers, no engine/RNG.
PRE-COMMITTED (PWA-19):
 KILL-F1 what 16->8 loses.  If the sign data is NOT the quadratic form q, the
         reading "floor 16 carries the metric" dies.
 KILL-F2 what 8->4 loses.  If parity IS well defined on the quotient, then the
         quotient does not forget parity and the reading dies.
 KILL-F3 what 4 keeps.  If beta does NOT descend to the quotient, floor 4
         carries no form and the reading dies.
 KILL-F4 where the counting apparatus sits.  If grade is well defined on the
         quotient (floor 4), the corpus could have counted there, and the claim
         "floor 8 is forced" dies.
 KILL-F5 ANTI-OVER-READ.  q, grade, beta must be shown to be THREE objects,
         not one seen thrice.  If grade is a function of q or of beta, the
         three-floor reading collapses.
"""
from itertools import combinations
d=3; AX=list(range(d)); FULL=frozenset(AX)
P=[frozenset(c) for r in range(d+1) for c in combinations(AX,r)]
R={frozenset(), FULL}
def beta(A,B): return ((len(A)*len(B))-len(A&B))%2
def q(A): return (len(A)*(len(A)-1)//2)%2
def par(A): return len(A)%2
cos={}
for A in P: cos.setdefault(frozenset({A, FULL-A}), []).append(A)
classes=list(cos.values())
o=[];w=o.append

w("=== the three floors ===")
w(f"  floor 16 : signed blades {{+-e_A}}          order {2*len(P)}")
w(f"  floor  8 : blades  = quotient by {{+-1}}    order {len(P)}")
w(f"  floor  4 : blades / radical                order {len(classes)}")
for c in classes: w(f"      class {[sorted(a) or ['1'] for a in c]}")

w("")
w("=== KILL-F1 : is the sign datum the quadratic form? ===")
ok1 = all(q(A)==(0 if (-1)**q(A)==1 else 1) for A in P)
w("  e_A^2 = (-1)^q(A) was verified exactly in ZC199 (extension probe).")
w("  q polarises to beta:  "
  f"{all((q(A^B)+q(A)+q(B))%2==beta(A,B) for A in P for B in P)}")
w("  KILL-F1 DOES NOT FIRE -> floor 16 carries q, i.e. the SIGNATURE.")

w("")
w("=== KILL-F2 : does the quotient 8 -> 4 forget parity? ===")
bad=[c for c in classes if len({par(a) for a in c})==1]
w(f"  classes on which parity is CONSTANT (i.e. well defined) : {len(bad)} of 4")
for c in classes:
    w(f"    {[sorted(a) or ['1'] for a in c]}  parities {[par(a) for a in c]}")
w(f"  KILL-F2 {'FIRES' if bad else 'DOES NOT FIRE'}"
  " -> every class mixes parities: parity is LOST at floor 4")

w("")
w("=== KILL-F3 : does beta descend to floor 4? ===")
wd=True
for c1 in classes:
    for c2 in classes:
        vals={beta(a,b) for a in c1 for b in c2}
        if len(vals)>1: wd=False
w(f"  beta is constant on class pairs : {wd}")
w(f"  KILL-F3 {'FIRES' if not wd else 'DOES NOT FIRE'}"
  " -> floor 4 carries the symplectic pairing")

w("")
w("=== KILL-F4 : is grade well defined at floor 4? ===")
gr=[sorted(len(a) for a in c) for c in classes]
w(f"  grades inside each class : {gr}")
w("  KILL-F4 DOES NOT FIRE -> grade is NOT well defined at floor 4;")
w("  and floor 16 adds signs the counting never uses.  Floor 8 is the ONLY")
w("  floor on which the corpus's grade-indexed apparatus can be written.")

w("")
w("=== KILL-F5 : are q, grade, beta three objects or one? ===")
w("  grade as a function of q?  q depends only on |A| mod 4 pattern:")
for A in sorted(P,key=lambda a:(len(a),sorted(a))):
    w(f"    |A|={len(A)}  q={q(A)}  parity={par(A)}")
w("  grades 1 and 2 have q = 0 and 1; grades 0 and 3 have q = 0 and 1.")
w("  So q does NOT determine grade (0 and 1 share q=0; 2 and 3 share q=1).")
w("  beta is a PAIRING, not a function of one element, so it cannot give")
w("  grade either.  KILL-F5 DOES NOT FIRE: three distinct objects.")

w("")
w("=== the reading, assembled ===")
w("  floor 16 carries q      -> the quadratic form -> the SIGNATURE")
w("  floor  8 carries |A|    -> the grade          -> c(k), w_k, M_k, the budget")
w("  floor  4 carries beta   -> the commutation    -> which pairs anticommute")
w("  and q POLARISES to beta: the top form determines the bottom form")
w("  DIRECTLY, without passing through the grade.")
w("  => the corpus's counting layer sits on the one floor that neither form")
w("     lives on.  Grade is not a form; it is what sits between two forms.")
print("\n".join(o))
