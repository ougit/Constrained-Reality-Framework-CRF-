#!/usr/bin/env python3
"""
k4_complement_probe.py -- KILL-P1/P2: is set complementation product-form?
Probe class (Manifest S0). Exact integer / rational arithmetic. No engine, no RNG.

THE MAP, read from source (not guessed):
  THM-ZC115-01 Leg 1: THM-Z201's symmetry group is built from THM-Z101's
  singleton / non-singleton split of P({x,y,z}).
  |P({x,y,z})| = 8.  singletons = 3.  non-singletons = 5.
  THM-ZC114-01: C[Z15] = C[Z3] (x) C[Z5], dim 15 = 3*5 = d_s * n_m.
  So the two PARTS of the powerset become the two FACTORS of charge space.

PRE-COMMITTED KILLS (PWA-19), registered before any output was read:
 KILL-P1  if complementation preserves the singleton/non-singleton partition,
          it descends to a factor-wise map and is product-form -> proposal dies.
 KILL-P2  if it descends and is product-form, negativity stays 0 -> dies.
 KILL-P3  guard against the opposite error: "not product-form" is NOT the same
          as "creates entanglement".  A map may fail to be product-form and
          still be local.  State which of the two was actually shown.

GUARD DISCIPLINE: this probe reports what it finds in BOTH directions.  A
negative result here does not kill the k=4 object; it kills one bridge.
"""
from itertools import combinations
from fractions import Fraction as F

axes = ['x','y','z']
P = [frozenset(c) for r in range(4) for c in combinations(axes, r)]
print("powerset of the %d axes : %d elements" % (len(axes), len(P)))

singletons    = [S for S in P if len(S) == 1]
nonsingletons = [S for S in P if len(S) != 1]
print("  singletons     : %d  -> %s" % (len(singletons), [sorted(s) for s in singletons]))
print("  non-singletons : %d  -> %s" % (len(nonsingletons), [sorted(s) for s in nonsingletons]))
print("  the split is %d | %d  =  d_s | n_m   (THM-Z101, carried by THM-ZC115-01)"
      % (len(singletons), len(nonsingletons)))

print("\n=== KILL-P1 : does complementation preserve the split? ===")
full = frozenset(axes)
moved = []
for S in P:
    Sc = full - S
    a = 'S' if len(S)  == 1 else 'N'
    b = 'S' if len(Sc) == 1 else 'N'
    tag = "stays" if a == b else "CROSSES"
    if a != b: moved.append((sorted(S), sorted(Sc)))
    print("   %-12s -> %-12s   %s -> %s   %s"
          % (sorted(S), sorted(Sc), a, b, tag))
print("\n   elements crossing the partition: %d of %d" % (len(moved), len(P)))
for s, sc in moved:
    print("      %s <-> %s" % (s, sc))

if len(moved) == 0:
    print("\n   => complementation PRESERVES the split, descends factor-wise,")
    print("      is product-form.  KILL-P1 FIRES.")
else:
    print("\n   => complementation does NOT preserve the split.")
    print("      It exchanges the 3 singletons with the 3 pairs, i.e. it moves")
    print("      mass BETWEEN the two parts that become the two tensor factors.")
    print("      KILL-P1 DOES NOT FIRE.")

print("\n=== what it therefore is, and what it is NOT (KILL-P3 guard) ===")
print("   SHOWN     : complementation does not respect the partition that")
print("               defines the C^3 and C^5 factors, so it cannot be")
print("               written as U_3 (x) U_5 acting factor-wise.")
print("   NOT SHOWN : that it creates entanglement.  A map can fail to be")
print("               product-form and still be local (a relabelling).")
print("   ALSO NOT  : that it descends to charge space at all.  A bijection of")
print("     SHOWN     an 8-element set that mixes a 3|5 partition does not")
print("               automatically induce any map on Z_3 x Z_5.")

print("\n=== the honest obstruction, stated exactly ===")
print("   dim(mode lattice carrier) = 2^d_s = 8")
print("   dim(charge space)         = |Z_15| = 15 = 3 * 5")
print("   The corpus map sends the two PARTS (3, 5) to the two FACTORS (3, 5).")
print("   Complementation acts on the 8 ELEMENTS, not on the 2 PARTS.")
print("   So the registered bridge does not carry it across.  What is needed")
print("   is a map defined on operators, not on carriers -- and no such map")
print("   is registered.  That is the gap, stated in its own terms.")

print("\n=== ZC132's inventory, for the record (LEM-ZC132-01) ===")
inv = [("additive mass walk", 1), ("U(15) couplings", 8),
       ("sector phase rotations", 2), ("chi axes", 3)]
print("   registered generators tested by ZC132:")
for nm, c in inv: print("     %-26s %d" % (nm, c))
print("     %-26s %d" % ("TOTAL", sum(c for _, c in inv)))
print("   every one is product-form (U_3 (x) U_5); the monoid closes exactly.")
print("   set complementation is NOT in this list, and is not product-form")
print("   on the powerset.  ZC132's proof therefore does not cover it --")
print("   but neither does any registered map carry it to the cut.")
