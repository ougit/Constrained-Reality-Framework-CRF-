"""
================================================================================
THM-Z4b ANALYSIS v4 — Understanding the 24 k=5 solutions
================================================================================
We found 24 chirally-irreducible 5-species solutions at hypercharge range
Y ∈ ±{1/6, 1/3, 1/2, 2/3, 1}.  Goal:
  1. Confirm SM content is among them
  2. Understand the OTHER 23 solutions
  3. Check Weyl count - all should give |F| = 15? Or vary?
  4. Decide if THM-Z4b should be tightened to claim "essentially unique"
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
    conj = {'A':'C', 'C':'A', 'B':'D', 'D':'B', 'E':'E', 'F':'F'}
    if t2 == conj[t1] and Y2 == -Y1:
        return True
    if t1 == t2 and Y1 == -Y2 and Y1 != 0:
        return True
    return False

def reduce_content(species_list):
    s = list(species_list)
    changed = True
    while changed:
        changed = False
        for i in range(len(s)):
            for j in range(i+1, len(s)):
                if vector_like_partner(*s[i], *s[j]):
                    s.pop(j); s.pop(i); changed = True; break
            if changed: break
    return s

def anomaly_check(species_list):
    A1 = Fraction(0); A2 = Fraction(0); A3 = Fraction(0); A4 = Fraction(0)
    for t, Y in species_list:
        d3, d2, coloured, doublet = TYPES[t]
        if coloured:  A1 += Fraction(d2) * Y
        if doublet:   A2 += Fraction(d3) * Y
        A3 += Fraction(d3*d2) * Y**3
        A4 += Fraction(d3*d2) * Y
    return (A1, A2, A3, A4)

def check_irreducible(sp):
    A = anomaly_check(sp)
    if any(a != 0 for a in A): return False
    reduced = reduce_content(sp)
    if len(reduced) < len(sp):
        if all(a == 0 for a in anomaly_check(reduced)): return False
    return True

def weyl_count(sp):
    """Total Weyl fermions = sum of d_3 * d_2 for each species."""
    n = 0
    for t, Y in sp:
        d3, d2, _, _ = TYPES[t]
        n += d3 * d2
    return n

def is_SM_or_conjugate(sp):
    """Check if content equals standard SM (or its overall complex conjugate)."""
    SM = sorted([
        ('A', Fraction(1,6)),
        ('D', Fraction(1,3)),
        ('D', Fraction(-2,3)),
        ('E', Fraction(-1,2)),
        ('F', Fraction(1,1)),
    ], key=str)
    SM_conj = sorted([
        ('C', Fraction(-1,6)),
        ('B', Fraction(-1,3)),
        ('B', Fraction(2,3)),
        ('E', Fraction(1,2)),
        ('F', Fraction(-1,1)),
    ], key=str)
    sp_sorted = sorted(sp, key=str)
    return sp_sorted == SM or sp_sorted == SM_conj

# Re-enumerate k=5 solutions
all_atoms = [(t, Y) for t in TYPES for Y in Y_VALUES]

print("Re-enumerating k=5 solutions for analysis...")
sols_k5 = []
for tup in combinations_with_replacement(all_atoms, 5):
    sp = list(tup)
    if check_irreducible(sp):
        sols_k5.append(sp)

print(f"Total k=5 chirally-irreducible anomaly-free solutions: {len(sols_k5)}")
print()

# Analyze each
print("="*80)
print("Analysis of each solution:")
print("="*80)
print(f"{'#':3s}  {'Weyl':>4s}  {'Species':50s}  {'Class'}")
print("-"*80)

sm_count = 0
sm_conj_count = 0
exotic = []

for i, sp in enumerate(sols_k5, 1):
    n = weyl_count(sp)
    sp_str = ", ".join(f"({t},{Y})" for t,Y in sp)
    
    SM = sorted([('A', Fraction(1,6)),('D', Fraction(1,3)),('D', Fraction(-2,3)),('E', Fraction(-1,2)),('F', Fraction(1,1))], key=str)
    SM_conj = sorted([('C', Fraction(-1,6)),('B', Fraction(-1,3)),('B', Fraction(2,3)),('E', Fraction(1,2)),('F', Fraction(-1,1))], key=str)
    sp_s = sorted(sp, key=str)
    
    if sp_s == SM:
        cls = "STANDARD SM"
        sm_count += 1
    elif sp_s == SM_conj:
        cls = "SM (CP-conjugate)"
        sm_conj_count += 1
    else:
        cls = "alternative"
        exotic.append(sp)
    print(f"{i:3d}  {n:4d}  {sp_str[:50]:50s}  {cls}")

print()
print(f"Standard SM matches: {sm_count}")
print(f"SM CP-conjugate matches: {sm_conj_count}")
print(f"Alternative (exotic) solutions: {len(exotic)}")
print()

# ===== Are the "exotics" really distinct?  Check by global U(1)_Y rescaling =====
print("="*80)
print("Are 'alternatives' distinct from SM, or rescalings of it?")
print("="*80)
print("The hypercharge has a normalisation freedom: Y -> λY for all species.")
print("Two solutions are 'physically equivalent' if related by such rescaling.")
print()

def normalise_solution(sp):
    """Find canonical form: smallest |Y| species sets Y=1/6 (SM-like normalisation)."""
    # Sort by representation type, then by Y
    sp_sorted = sorted(sp, key=lambda x: (x[0], abs(x[1]), x[1]))
    # Get smallest non-zero |Y|
    Ys = [abs(Y) for t,Y in sp_sorted]
    minY = min(Ys)
    # Rescale so minY -> 1/6 (SM convention)
    scale = Fraction(1,6) / minY
    return tuple(sorted([(t, Y*scale) for t,Y in sp_sorted], key=str))

# Group by normalisation
from collections import defaultdict
groups = defaultdict(list)
for sp in sols_k5:
    canon = normalise_solution(sp)
    groups[canon].append(sp)

print(f"Distinct equivalence classes (after Y rescaling): {len(groups)}")
for canon, members in groups.items():
    print(f"\nClass with {len(members)} member(s):")
    for sp in members:
        print(f"  {sp}")
    # Check if SM (or SM-conj) is in this class
    SM_canon = normalise_solution([('A', Fraction(1,6)),('D', Fraction(1,3)),('D', Fraction(-2,3)),('E', Fraction(-1,2)),('F', Fraction(1,1))])
    SM_conj_canon = normalise_solution([('C', Fraction(-1,6)),('B', Fraction(-1,3)),('B', Fraction(2,3)),('E', Fraction(1,2)),('F', Fraction(-1,1))])
    if canon == SM_canon:
        print(f"  → THIS IS STANDARD SM CLASS")
    elif canon == SM_conj_canon:
        print(f"  → THIS IS SM CP-CONJUGATE CLASS")

