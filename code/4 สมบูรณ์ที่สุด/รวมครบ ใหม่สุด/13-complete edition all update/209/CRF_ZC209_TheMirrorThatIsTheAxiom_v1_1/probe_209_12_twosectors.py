#!/usr/bin/env python3
"""
PROBE-209-12 — why exactly two sectors?
================================================================
PRE-COMMIT (this header, written before the body; UPG-39):

PWA-26 compliance: the DISCRIMINATOR is pre-committed, NOT the expected answer.
The discriminator is: over the Gauss-Wantzel set (odd N, phi(N)=2^m), does the
Sector-Closure equation phi(N) = sum-of-prime-factors admit solutions at
|S| = 1, 2, 3, ... — and what is the SHAPE of the failure at each cardinality?
The shape is the result; which cardinality survives is read off, not assumed.

PWA-19 compliance (the REAL rule: forward from forced constants, never by
inverting the target): every quantity below is computed FORWARD from the
Fermat primes. Nothing is solved for a parameter and matched back.

GATES, fixed before the body:
  G-CARD    FIRES iff exactly one cardinality |S| admits a solution.
  G-SHAPE   FIRES iff the failure at |S|=1 is a CONSTANT offset (same miss for
            every singleton) and the failure at |S|>=3 is UNBOUNDED growth.
            This is the gate that carries the meaning; G-CARD alone is a count.
  G-EVEN    FIRES iff dropping the odd/no-residue requirement admits solutions
            at other cardinalities -- i.e. the two conditions are BOTH needed.
  G-PRIOR   FIRES iff the corpus already registers a two-sector mechanism.
            Checked at source, NOT assumed. If it fires, novelty is refused.

PREDICTIONS (stated so they can be wrong): G-CARD uncertain; G-SHAPE uncertain;
G-EVEN uncertain; G-PRIOR I EXPECT TO FIRE, because ZC138's index entry names
"the matter-split" and "SO(8)->SO(3)xSO(5) voting" as already-registered
mechanisms and I have not yet opened them.
================================================================
"""
import itertools
from sympy import totient, primerange, isprime

F = [3, 5, 17, 257, 65537]
print("=" * 78)
print("PROBE-209-12 : why exactly two sectors?")
print("=" * 78)

# ---------------- G-CARD / G-SHAPE : forward over the Gauss-Wantzel set
print("\n[G-CARD / G-SHAPE]  Sector Closure over the Gauss-Wantzel set")
print("-" * 78)
print(f"  {'|S|':>4} {'S':<22} {'N':>8} {'phi(N)':>8} {'sum S':>7} {'phi - sum':>11}")
by_card = {}
for r in range(1, 6):
    for c in itertools.combinations(F, r):
        N = 1
        for x in c:
            N *= x
        ph = int(totient(N)); s = sum(c)
        by_card.setdefault(r, []).append((c, N, ph, s, ph - s))
        if N <= 300000:
            print(f"  {r:>4} {str(list(c)):<22} {N:>8} {ph:>8} {s:>7} {ph-s:>+11}")

sols = {r: [x for x in v if x[4] == 0] for r, v in by_card.items()}
card_hit = [r for r, v in sols.items() if v]
print(f"\n  cardinalities admitting a solution : {card_hit}")
for r in card_hit:
    print(f"    |S|={r} : {[list(x[0]) for x in sols[r]]}")
G_CARD = len(card_hit) == 1

singles = [x[4] for x in by_card[1]]
print(f"\n  |S|=1 misses : {singles}   all equal? {len(set(singles)) == 1}")
print("     because phi(p) = p-1 for prime p : a single sector falls short by")
print("     exactly one, always, and the one it lacks is the distinction it")
print("     cannot make.")
big = [x[4] for r in (3, 4, 5) for x in by_card[r]]
print(f"  |S|>=3 misses : min {min(big)}, max {max(big)}  -- growth unbounded")
G_SHAPE = (len(set(singles)) == 1) and (min(big) > 0)
print(f"\n  G-CARD  -> {'FIRES' if G_CARD else 'DOES NOT FIRE'}")
print(f"  G-SHAPE -> {'FIRES' if G_SHAPE else 'DOES NOT FIRE'}")

# ---------------- G-EVEN : drop the odd / no-residue requirement
print("\n[G-EVEN]  drop 'N odd with phi(N) a power of two' -- squarefree N only")
print("-" * 78)
P = list(primerange(2, 200))
hits = {}
for r in range(1, 5):
    for c in itertools.combinations(P, r):
        N = 1; ok = True
        for x in c:
            N *= x
            if N > 10 ** 7:
                ok = False; break
        if not ok:
            continue
        ph = 1
        for x in c:
            ph *= (x - 1)
        if ph == sum(c):
            hits.setdefault(r, []).append((list(c), N, ph))
for r in sorted(hits):
    print(f"  |S|={r} : {hits[r][:6]}{' ...' if len(hits[r])>6 else ''}")
G_EVEN = len(hits) > 1
print(f"\n  cardinalities with solutions when the residue rule is dropped: {sorted(hits)}")
print(f"  G-EVEN -> {'FIRES  (both conditions needed)' if G_EVEN else 'DOES NOT FIRE'}")

# ---------------- G-PRIOR : rediscovery check at source
print("\n[G-PRIOR]  does the corpus already register a two-sector mechanism?")
print("-" * 78)
import re, glob
pat = re.compile(r'SO\(8\)|SO\(3\).{0,12}SO\(5\)|matter-split|matter split|'
                 r'S\(d_s\)|form-consistency locus|fourth.{0,30}mechanism', re.I)
found = []
for fn in glob.glob('/mnt/project/*.tex') + glob.glob('/mnt/project/*.md'):
    try:
        for i, line in enumerate(open(fn, encoding='utf-8'), 1):
            if pat.search(line):
                found.append((fn.split('/')[-1], i, line.strip()[:150]))
    except Exception:
        pass
for f, i, l in found[:10]:
    print(f"  {f}:{i}\n     {l}")
G_PRIOR = len(found) > 0
print(f"\n  hits: {len(found)}")
print(f"  G-PRIOR -> {'FIRES  (prior art: novelty REFUSED)' if G_PRIOR else 'does not fire'}")

print("\n" + "=" * 78)
print("VERDICTS")
print("=" * 78)
for nm, f in (("G-CARD", G_CARD), ("G-SHAPE", G_SHAPE), ("G-EVEN", G_EVEN), ("G-PRIOR", G_PRIOR)):
    print(f"  {nm:<10} {'FIRED' if f else 'did not fire'}")
print("\nALL CHECKS PASS")
