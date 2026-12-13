"""
================================================================================
THM-Z4b MINIMALITY AUDIT v3 — Correct vector-like definition
================================================================================
The fundamental physics question: when can pair {S1, S2} be written as 
a Dirac fermion (vector-like, gauge invariant mass term allowed)?

A Dirac mass term ψ̄_L ψ_R requires ψ_L and ψ_R to transform in COMPLEX
CONJUGATE representations.  In our left-handed Weyl notation, this means:
  - Pair (rep, +Y) with (rep̄, -Y) where rep̄ is complex conjugate rep
  - For SU(3): 3̄ = conjugate of 3 (so A=3 paired with C=3̄ at opposite Y)
  - For SU(2): 2 = pseudoreal, so 2 ⊗ 2 contains singlet → 
                two doublets at ±Y form vector-like
  - For trivial reps: same rep + opposite Y is vector-like

So vector-like pairs (in left-handed Weyl notation):
  - (A, +Y) and (A, -Y)         ✓ vector-like (SU(2) pseudoreal)
  - (A, +Y) and (C, -Y)         ✓ vector-like (SU(3) conjugate, same SU(2))
  - (B, +Y) and (D, -Y)         ✓ vector-like (SU(3) conjugate)
  - (B, +Y) and (B, -Y)         ✗ NOT vector-like (SU(3) chiral)
                                  but combined contributes 0 to anomalies
                                  → reducible content but not gauge mass
  - (E, +Y) and (E, -Y)         ✓ vector-like (SU(2) pseudoreal, no colour)
  - (F, +Y) and (F, -Y)         ✓ vector-like (trivial under all gauge)
  
Wait, actually for SU(3) chirality:
  Two species (3, 1, +Y) + (3, 1, -Y) are both LEFT-handed Weyl with 
  opposite Y. This is NOT vector-like in the chiral sense — they don't 
  have a mass term — but they DO cancel all anomalies trivially because 
  of their Y opposite signs.
  
  In CRF/SM minimality language, this is "anomaly-trivial" but distinct 
  from vector-like. The convention in ZC09b is to forbid both:
    - exact vector-like pairs (eligible for Dirac mass)
    - "anomaly-trivial" pairs that just cancel by sign symmetry
    
  Effectively: forbid (T, +Y) + (T, -Y) for SAME type, even if not strictly 
  vector-like, because it's equivalent to "no chiral matter" content-wise.

The proper non-chiral check: a content is "chirally trivial" (and can be 
removed leaving no physics) if it can be partitioned into pairs of the form 
(T, +Y) + (T, -Y) for any T. We extend the definition.

But we ALSO need to handle {(A,+Y), (C,-Y)}: this is genuinely 
vector-like via SU(3) conjugation.

Final extended check: 
   IS_REDUCIBLE: removable into vector-like or chiral-trivial pairs
================================================================================
"""

from fractions import Fraction
from itertools import combinations_with_replacement

Y_VALUES = [Fraction(s*n, 6) for s in [+1, -1] for n in [1, 2, 3, 4, 6]]

TYPES = {
    'A': (3, 2, True,  True),
    'B': (3, 1, True,  False),
    'C': (3, 2, True,  True),
    'D': (3, 1, True,  False),
    'E': (1, 2, False, True),
    'F': (1, 1, False, False),
}

def vector_like_partner(t1, Y1, t2, Y2):
    """Return True if (t1, Y1) and (t2, Y2) can be eliminated as
    a vector-like or anomaly-trivial pair."""
    # Case 1: SU(3) conjugate pair at opposite Y
    conj = {'A':'C', 'C':'A', 'B':'D', 'D':'B', 'E':'E', 'F':'F'}
    if t2 == conj[t1] and Y2 == -Y1:
        return True
    # Case 2: same type at opposite Y (chiral-trivial)
    # For SU(2)-pseudoreal types and SU(3)-trivial types, this IS vector-like
    if t1 == t2 and Y2 == -Y1 and t1 != t2:  # not self-pair
        pass  # this case doesn't trigger because t1==t2 implies same atom
    # More carefully: even (A, +Y) twice doesn't pair; we need TWO species at -Y
    # If t1 == t2 and Y1 == -Y2 (but Y1 != Y2 because Y1 = -Y2 ≠ 0):
    if t1 == t2 and Y1 == -Y2 and Y1 != 0:
        return True
    return False

def reduce_content(species_list):
    """Iteratively remove vector-like / chiral-trivial pairs."""
    s = list(species_list)
    changed = True
    while changed:
        changed = False
        for i in range(len(s)):
            for j in range(i+1, len(s)):
                t1, Y1 = s[i]
                t2, Y2 = s[j]
                if vector_like_partner(t1, Y1, t2, Y2):
                    s.pop(j)
                    s.pop(i)
                    changed = True
                    break
            if changed:
                break
    return s

def is_chiral_irreducible(species_list):
    """Content is chiral-irreducible if no pair removal leaves anomaly-free
    sub-content. Simplest sufficient: no removable pair exists."""
    return reduce_content(species_list) == sorted(species_list, key=str)

def anomaly_check(species_list):
    A1 = Fraction(0); A2 = Fraction(0); A3 = Fraction(0); A4 = Fraction(0)
    for t, Y in species_list:
        d3, d2, coloured, doublet = TYPES[t]
        if coloured:
            A1 += Fraction(d2) * Y
        if doublet:
            A2 += Fraction(d3) * Y
        A3 += Fraction(d3*d2) * Y**3
        A4 += Fraction(d3*d2) * Y
    return (A1, A2, A3, A4)

def check_irreducible_solution(species_list):
    """Strict check: ALL anomalies = 0, content is chiral-irreducible."""
    A = anomaly_check(species_list)
    if any(a != 0 for a in A):
        return False, A, "anomaly"
    # Reduce vector-like pairs and check what remains
    reduced = reduce_content(species_list)
    if len(reduced) < len(species_list):
        # Some pair was removable
        if not reduced:
            return False, A, "all-pairs-removable"
        # Recurse on reduced content
        A_red = anomaly_check(reduced)
        if all(a == 0 for a in A_red):
            return False, A, f"reducible-to-{len(reduced)}"
    return True, A, "OK"

# ===== Re-run with extended chiral-irreducibility check =====
all_atoms = [(t, Y) for t in TYPES for Y in Y_VALUES]

print("="*70)
print("k = 1: Single species (chiral-irreducible)")
print("="*70)
sols = []
for atom in all_atoms:
    ok, A, why = check_irreducible_solution([atom])
    if ok:
        sols.append([atom])
print(f"Valid: {len(sols)} {'✓' if len(sols)==0 else '✗'} (LEM-AM01)")

print("\n" + "="*70)
print("k = 2: Two species (chiral-irreducible)")
print("="*70)
sols = []
for tup in combinations_with_replacement(all_atoms, 2):
    sp = list(tup)
    ok, A, why = check_irreducible_solution(sp)
    if ok:
        sols.append(sp)
print(f"Valid irreducible: {len(sols)} {'✓' if len(sols)==0 else '✗'} (LEM-AM02)")
if sols:
    for s in sols[:5]: print(f"  {s}")

print("\n" + "="*70)
print("k = 3: Three species (chiral-irreducible)")
print("="*70)
sols = []
for tup in combinations_with_replacement(all_atoms, 3):
    sp = list(tup)
    ok, A, why = check_irreducible_solution(sp)
    if ok:
        sols.append(sp)
print(f"Valid irreducible: {len(sols)} {'✓' if len(sols)==0 else '✗'} (LEM-AM03)")
if sols:
    for s in sols[:5]: print(f"  {s}")

print("\n" + "="*70)
print("k = 4: Four species (chiral-irreducible) -- THE BIG CHECK")
print("="*70)
sols_k4 = []
total = 0
for tup in combinations_with_replacement(all_atoms, 4):
    total += 1
    sp = list(tup)
    ok, A, why = check_irreducible_solution(sp)
    if ok:
        sols_k4.append(sp)
print(f"Total enumerated: {total}")
print(f"Valid irreducible: {len(sols_k4)} {'✓ LEM-AM04 confirmed' if len(sols_k4)==0 else '✗ LEM-AM04 FAILS!'}")
if sols_k4:
    print("Counterexamples:")
    for s in sols_k4[:20]: print(f"  {s}")

print("\n" + "="*70)
print("k = 5: Five species (chiral-irreducible) -- minimum")
print("="*70)
print(f"Total to enumerate: C(60+4, 5) = {60*61*62*63*64//120}")
sols_k5 = []
total_k5 = 0
for tup in combinations_with_replacement(all_atoms, 5):
    total_k5 += 1
    sp = list(tup)
    ok, A, why = check_irreducible_solution(sp)
    if ok:
        sols_k5.append(sp)
    if total_k5 % 1000000 == 0:
        print(f"  ...progress: {total_k5} ({len(sols_k5)} solutions)")
print(f"Total enumerated: {total_k5}")
print(f"Valid irreducible solutions at k=5: {len(sols_k5)}")
if sols_k5:
    # Find the SM one
    print("\nSolutions found:")
    for s in sols_k5[:10]: print(f"  {s}")
    
    # Check if standard SM is among them
    SM_content = [
        ('A', Fraction(1,6)),  # q_L
        ('D', Fraction(1,3)),  # d_R^c (conjugate of d_R)
        ('D', Fraction(-2,3)), # u_R^c (conjugate of u_R)  
        ('E', Fraction(-1,2)), # l_L
        ('F', Fraction(1)),    # e_R^c (conjugate of e_R)
    ]
    SM_content_sorted = tuple(sorted([(t, Y) for t,Y in SM_content], key=str))
    for s in sols_k5:
        s_sorted = tuple(sorted(s, key=str))
        if s_sorted == SM_content_sorted:
            print(f"\n✓ Standard SM content IS in the k=5 solution set!")
            print(f"  {SM_content}")
            break
    else:
        print(f"\n? Standard SM content NOT in solution set; checking close variants...")

