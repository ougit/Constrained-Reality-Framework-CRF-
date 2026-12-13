#!/usr/bin/env python3
"""
PROBE-209-10 — THE FOLD DEPTH
Gates fixed in PRECOMMIT_PROBE_209_10.md before this file was written (PWA-19).
Exact integer arithmetic throughout.
"""
from sympy import primerange, isprime, totient

CH = []
def ck(l, c):
    CH.append((l, bool(c))); return c

def fold(n):
    """Run the mirror fold directly. Returns (depth, terminus)."""
    d = 0
    while n % 2 == 0 and n > 1:
        n //= 2; d += 1
    return d, n

def nu2(n):
    d = 0
    while n % 2 == 0 and n > 1:
        n //= 2; d += 1
    return d

print("=" * 78)
print("PROBE-209-10 : THE FOLD DEPTH  —  what determines how deep delta folds")
print("=" * 78)

# ---------------------------------------------------------------- G-NU2
print("\n[G-NU2]  is the depth the 2-adic valuation, and terminus the odd part?")
print("-" * 78)
bad = []
for n in range(1, 4097):
    d, t = fold(n)
    odd = n
    while odd % 2 == 0:
        odd //= 2
    v = 0; m = n
    while m % 2 == 0:
        m //= 2; v += 1
    if d != v or t != odd:
        bad.append(n)
G_NU2 = not bad
print(f"  n tested 1..4096, mismatches: {len(bad)}")
print("  the fold is defined only while n is even, because k = n-k needs 2|n;")
print("  so it stops at the first odd value, which is the odd part by definition.")
print(f"  G-NU2 -> {'FIRES' if G_NU2 else 'DOES NOT FIRE'}")
ck("G-NU2 decided", True)

# ---------------------------------------------------------------- G-RESIDUE
print("\n[G-RESIDUE]  is 'no odd residue' the same as 'power of two'?")
print("-" * 78)
bad2 = [n for n in range(1, 4097)
        if (fold(n)[1] == 1) != (n & (n - 1) == 0)]
G_RES = not bad2
print(f"  counterexamples: {len(bad2)}")
print("  Reading: terminus 1 means the mirror consumes the mode count entirely;")
print("  terminus > 1 leaves an odd residue that Distinction cannot address,")
print("  because an odd grade count has no fixed grade.")
print(f"  G-RESIDUE -> {'FIRES' if G_RES else 'DOES NOT FIRE'}")

print("\n  worked examples:")
for n in (8, 12, 6, 15, 16, 70, 72, 96, 36, 24):
    d, t = fold(n)
    print(f"    n={n:>3}   depth {d}   terminus {t}"
          + ("   <- no residue" if t == 1 else ""))

# ---------------------------------------------------------------- G-DC
print("\n[G-DC / G-DCUNIQUE]  Depth Closure:  nu2(p+q) = p")
print("-" * 78)
P = list(primerange(2, 10**6))
Pset = set(P)
sols = []
# nu2(p+q)=p forces p+q = 2^p * odd ; and p+q < 2q so scan p small
for p in P:
    if 2 ** p > 4 * 10 ** 6:
        break
    m = 1
    while True:
        s = (2 ** p) * m
        q = s - p
        if q > 10 ** 6:
            break
        if q > p and q in Pset and nu2(s) == p:
            sols.append((p, q, m))
        m += 2                     # odd multipliers only
print(f"  solutions (p, q, odd multiplier) with q < 10^6 : {sols}")
G_DC = any(s[0] == 3 and s[1] == 5 for s in sols)
G_DCU = len(sols) == 1 and G_DC
print(f"  G-DC       -> {'FIRES' if G_DC else 'DOES NOT FIRE'}")
print(f"  G-DCUNIQUE -> {'FIRES' if G_DCU else 'DOES NOT FIRE'}")

print("\n  the no-residue sub-case  q = 2^p - p  (terminus 1):")
for p in P[:12]:
    q = 2 ** p - p
    print(f"    p={p:>2}  q = 2^p - p = {q:<8} prime? {isprime(q)}"
          + ("   <-- both prime, p<q" if isprime(q) and q > p else ""))

# ---------------------------------------------------------------- G-CHERRY2
print("\n[G-CHERRY2]  is Depth Closure cheap?")
print("-" * 78)
Q = [x for x in P if x < 400]
conds = {
    "nu2(p+q) = p":        (lambda a, b: a + b,     lambda a, b: a),
    "nu2(p+q) = q":        (lambda a, b: a + b,     lambda a, b: b),
    "nu2(p+q) = q-p":      (lambda a, b: a + b,     lambda a, b: b - a),
    "nu2(pq+1) = p":       (lambda a, b: a * b + 1, lambda a, b: a),
    "nu2(pq-1) = p":       (lambda a, b: a * b - 1, lambda a, b: a),
    "nu2(q-p) = p":        (lambda a, b: b - a,     lambda a, b: a),
    "nu2(q-p) = q-p":      (lambda a, b: b - a,     lambda a, b: b - a),
    "nu2(p+q) = p+q-6":    (lambda a, b: a + b,     lambda a, b: a + b - 6),
    "nu2((p-1)(q-1)) = p": (lambda a, b: (a-1)*(b-1), lambda a, b: a),
    "nu2((p-1)(q-1)) = q": (lambda a, b: (a-1)*(b-1), lambda a, b: b),
    "nu2(p^2+q^2) = p":    (lambda a, b: a*a + b*b, lambda a, b: a),
    "nu2(2p+q) = p":       (lambda a, b: 2*a + b,   lambda a, b: a),
}
rows = []
for name, (f, g) in conds.items():
    s = []
    for i, a in enumerate(Q):
        for b in Q[i+1:]:
            v = f(a, b)
            if v > 0 and nu2(v) == g(a, b):
                s.append((a, b))
    rows.append((name, len(s), s[:3]))
    print(f"  {name:<24} {len(s):>6} solutions   {'UNIQUE' if len(s)==1 else '':>7}  {s[:3]}")
uniq = sum(1 for _, c, _ in rows if c == 1)
frac = uniq / len(rows)
print(f"\n  unique-solution conditions: {uniq}/{len(rows)} = {frac:.1%}")
G_CH2 = frac > 1/3
print(f"  G-CHERRY2 -> {'FIRES (cheap)' if G_CH2 else 'DOES NOT FIRE (rare)'}")

# ---------------------------------------------------------------- G-Z15
print("\n[G-Z15]  the fold depth of the corpus's own fifteen")
print("-" * 78)
d15, t15 = fold(15)
dph, tph = fold(int(totient(15)))
print(f"  depth(15)        = {d15}   terminus {t15}")
print(f"  depth(phi(15)=8) = {dph}   terminus {tph}")
G_Z15 = (d15 == 0) and (dph == 3)
print(f"  G-Z15 -> {'FIRES' if G_Z15 else 'DOES NOT FIRE'}")
print("""
  Reading, and it is a RESTATEMENT not evidence: the mirror cannot fold
  Z_15 even once, because 15 is odd and an odd grade count has no fixed
  grade. It folds Aut(Z_15) three times. The object is unfoldable; its
  symmetries are foldable to exhaustion.""")

# ---------------------------------------------------------------- by-catch
print("\n" + "=" * 78)
print("BY-CATCH  —  fold depth of the corpus's standing numbers. OBS only.")
print("=" * 78)
NUMS = [("n = 2^d_s", 8), ("|Z_15|", 15), ("phi(15)", 8), ("d_s", 3),
        ("n_m", 5), ("C(8,4)", 70), ("mirror pairs", 35),
        ("grade budget", 72), ("T_n", 36), ("Isom(beta1)", 96),
        ("w_1", 21), ("w_2", 36), ("w_3", 15), ("2^n blades", 256),
        ("K35", 35), ("3d_s", 9)]
print(f"  {'object':<16}{'value':>7}{'depth':>7}{'terminus':>10}")
for lab, v in NUMS:
    d, t = fold(v)
    print(f"  {lab:<16}{v:>7}{d:>7}{t:>10}")
print("""
  Not promoted, not welded (DEF-RN07). Reported because a depth column is
  cheap to compute and expensive to reconstruct later.""")

print("\n" + "=" * 78)
print("VERDICTS")
print("=" * 78)
for nm, f in (("G-NU2", G_NU2), ("G-RESIDUE", G_RES), ("G-DC", G_DC),
              ("G-DCUNIQUE", G_DCU), ("G-CHERRY2", G_CH2), ("G-Z15", G_Z15)):
    print(f"  {nm:<12} {'FIRED' if f else 'did not fire'}")
b = [c for c, o in CH if not o]
print("\n" + ("FAILURES: " + str(b) if b else "ALL CHECKS PASS"))
