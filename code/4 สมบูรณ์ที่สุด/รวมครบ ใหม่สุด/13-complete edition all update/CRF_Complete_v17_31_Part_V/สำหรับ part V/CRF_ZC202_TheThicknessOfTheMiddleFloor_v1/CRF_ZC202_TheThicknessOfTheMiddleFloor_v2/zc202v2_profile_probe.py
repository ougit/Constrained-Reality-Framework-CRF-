#!/usr/bin/env python3
"""
Companion probe for CRF ZC202 v2 -- The Thickness of the Middle Floor.

Probe class (Manifest v2.4 Taxonomy S0): exact integer arithmetic, no engine,
no RNG, no seeds; does not enter the Rule-8 registry.

Every verdict below is COMPUTED, not printed as a fixed string
(species: verdict-in-the-printout guard).

Pre-committed kills (PWA-19), read once after the run:
  KILL-CF   closed form must match brute force d=2,3,4 AND character d=5,6.
  KILL-DEF  returning (XOR=0) and order-independent counts must be reported
            separately; if they are ever assumed equal the paper's object is
            mis-named. Here we compute both and assert they differ where v1
            claimed they were one.
  KILL-M1   r[n/2] = n*p[n/2]/C(n,n/2) must NOT equal 1 for finite d>=3.
  KILL-RANK argmax_k r[k] must be the fixed rank 4 for every d>=3.
  KILL-TOUCH fixed max (k=4) coincides with moving middle (k=n/2) iff d=3.
"""

from itertools import combinations, permutations
from functools import reduce
from math import comb

E = frozenset()


# ---------------------------------------------------------------- carrier
def blades(d):
    AX = list(range(d))
    return sorted([frozenset(c) for r in range(d + 1) for c in combinations(AX, r)],
                  key=lambda a: (len(a), sorted(a)))


def bm(A, C, AX):
    """signed blade product; returns (sign, blade)"""
    s = 1
    seq = [e for e in AX if e in A] + [e for e in AX if e in C]
    arr = seq[:]
    for i in range(len(arr)):
        for j in range(len(arr) - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                s = -s
    r = []
    for e in arr:
        if r and r[-1] == e:
            r.pop()
        else:
            r.append(e)
    return s, frozenset(r)


def beta(A, C):
    return ((len(A) * len(C)) - len(A & C)) % 2


# ---------------------------------------------------------------- profiles
def prof_brute(d):
    BL = blades(d)
    n = len(BL)
    return [sum(1 for S in combinations(BL, k) if reduce(lambda a, b: a ^ b, S, E) == E)
            for k in range(n + 1)]


def prof_closed(d):
    n = 2 ** d
    out = []
    for k in range(n + 1):
        if k % 2:
            out.append(comb(n, k) // n)
        else:
            j = k // 2
            out.append((comb(n, k) + (n - 1) * ((-1) ** j) * comb(n // 2, j)) // n)
    return out


def prof_char(d):
    n = 2 ** d
    BL = [frozenset(c) for r in range(d + 1) for c in combinations(range(d), r)]
    out = [0] * (n + 1)
    for chi in range(n):
        C = frozenset(i for i in range(d) if (chi >> i) & 1)
        plus = sum(1 for A in BL if len(A & C) % 2 == 0)
        minus = n - plus
        poly = [0] * (n + 1)
        poly[0] = 1
        for _ in range(plus):
            poly = [(poly[i] + (poly[i - 1] if i else 0)) for i in range(n + 1)]
        for _ in range(minus):
            poly = [(poly[i] - (poly[i - 1] if i else 0)) for i in range(n + 1)]
        for k in range(n + 1):
            out[k] += poly[k]
    return [v // n for v in out]


# ---------------------------------------------------------------- KILL-CF
print("=== KILL-CF: closed form vs brute (d<=4) and character (d=5,6) ===")
cf_ok = True
for d in (2, 3, 4):
    m = (prof_brute(d) == prof_closed(d))
    cf_ok &= m
    print(f"  d={d}: brute == closed : {m}")
for d in (5, 6):
    m = (prof_char(d) == prof_closed(d))
    cf_ok &= m
    print(f"  d={d}: character == closed : {m}")
print(f"  KILL-CF fires (closed form refused): {not cf_ok}")

# ---------------------------------------------------------------- THM-01 count
print("\n=== THM-01: count(size>=2) = 2^(n-d)-2 ===")
for d in (2, 3, 4, 5, 6):
    p = prof_closed(d)
    tot = sum(p[2:])
    pred = 2 ** (2 ** d - d) - 2
    print(f"  d={d}: sum(size>=2)={tot}  2^(n-d)-2={pred}  match={tot == pred}")

# ---------------------------------------------------------------- THM-02 gaps + d=3 profile
print("\n=== THM-02: forced gaps and d=3 profile ===")
p3 = prof_closed(3)
print(f"  d=3 profile: {p3}  (expect [1,1,0,7,14,7,0,1,1]): {p3 == [1,1,0,7,14,7,0,1,1]}")
for d in (2, 3, 4, 5, 6):
    p = prof_closed(d)
    n = 2 ** d
    print(f"  d={d}: p[2]={p[2]} p[n-2]={p[n-2]} both zero: {p[2] == 0 == p[n-2]}")

# ---------------------------------------------------------------- KILL-RANK / KILL-TOUCH
print("\n=== KILL-RANK / KILL-TOUCH: fixed max at k=4; touch middle iff d=3 ===")
rank_ok = True
for d in range(3, 9):
    n = 2 ** d
    p = prof_closed(d)
    rs = [(k, n * p[k] / comb(n, k)) for k in range(1, n)]
    kmax = max(rs, key=lambda t: t[1])[0]
    mid = n // 2
    rank_ok &= (kmax == 4)
    print(f"  d={d} n={n:>4}: argmax k={kmax:>3}  middle k={mid:>3}  "
          f"coincide(=d3): {kmax == mid}")
print(f"  KILL-RANK fires (fixed rank not 4): {not rank_ok}")

# ---------------------------------------------------------------- KILL-M1 + excess
print("\n=== KILL-M1 + middle excess closed form ===")
m1_fires = False
for d in (2, 3, 4, 5, 6):
    n = 2 ** d
    j = n // 4
    ex = (n - 1) * ((-1) ** j) * comb(n // 2, j) / comb(n, n // 2)
    if abs(ex) < 1e-18 and d >= 3:
        m1_fires = True
    print(f"  d={d}: r[n/2]-1 = {ex:+.10f}   n/4={j} ({'odd' if j%2 else 'even'})")
print(f"  KILL-M1 fires (middle flat at some finite d>=3): {m1_fires}")

# ---------------------------------------------------------------- fence check
print("\n=== fence: p[n/2]/C(n,n/2) reduced -- 1/n_m only at d=3 ===")
from fractions import Fraction as Fr
for d in (3, 4, 5):
    n = 2 ** d
    p = prof_closed(d)
    fr = Fr(p[n // 2], comb(n, n // 2))
    print(f"  d={d}: p[n/2]/C(n,n/2) = {fr}   is 1/5: {fr == Fr(1,5)}")

# ---------------------------------------------------------------- KILL-DEF: two censuses
print("\n=== KILL-DEF: returning (XOR=0) vs order-independent, counted separately ===")


def censuses(d):
    """B = order-independent (=pairwise commuting) profile;
       C = returning AND order-independent; A = returning (XOR=0)."""
    BL = blades(d)
    n = len(BL)
    adj = [[beta(A, C) == 0 for C in BL] for A in BL]
    B = {}
    C = {}
    def dfs(start, cur, xor):
        k = len(cur)
        B[k] = B.get(k, 0) + 1
        if xor == E:
            C[k] = C.get(k, 0) + 1
        for i in range(start, n):
            if all(adj[i][j] for j in cur):
                dfs(i + 1, cur + [i], xor ^ BL[i])
    dfs(0, [], E)
    A = prof_brute(d)
    return A, [B.get(k, 0) for k in range(n + 1)], [C.get(k, 0) for k in range(n + 1)]


for d in (2, 3, 4):
    A, B, C = censuses(d)
    differ = any(A[k] != B[k] for k in range(len(A)))
    print(f"  d={d}: returning A={A}")
    print(f"        order-indep B={B}")
    print(f"        both      C={C}")
    print(f"        A != B somewhere (censuses distinct): {differ}")

# ---------------------------------------------------------------- THM-04 / OBS-02: contexts
print("\n=== THM-04 / OBS-02: maximal order-independent sets at d=3 are T0,T1,T2 ===")
d = 3
AX = list(range(d))
BL = blades(d)
FULL = frozenset(AX)
T = [frozenset({E, frozenset([i]), FULL - frozenset([i]), FULL}) for i in AX]
mx = []
for k in range(len(BL), 0, -1):
    f = [frozenset(S) for S in combinations(BL, k)
         if all(beta(A, C) == 0 for A, C in combinations(S, 2))]
    if f:
        mx = f
        break
print(f"  maximal order-indep size {len(next(iter(mx)))}, count {len(mx)}")
print(f"  they are exactly T0,T1,T2 : {set(mx) == set(T)}")
centre = frozenset({E, FULL})
print(f"  shared centre {{1,I3}} in all three : "
      f"{all(centre <= S for S in mx)}")

# ---------------------------------------------------------------- OBS-02 count law
print("\n=== OBS-02: #maximal isotropic sets = prod(2^i+1), floor(d/2) ===")
def lag_count(d):
    m = d // 2
    pr = 1
    for i in range(1, m + 1):
        pr *= (2 ** i + 1)
    return pr
for d in (2, 3, 4, 5):
    print(f"  d={d}: predicted {lag_count(d)}")
# direct check d<=4
for d in (2, 3, 4):
    BL = blades(d)
    mx = []
    for k in range(len(BL), 0, -1):
        f = [S for S in combinations(BL, k)
             if all(beta(A, C) == 0 for A, C in combinations(S, 2))]
        if f:
            mx = f
            break
    print(f"    d={d} direct count {len(mx)}  == predicted {lag_count(d)} : "
          f"{len(mx) == lag_count(d)}")

# ---------------------------------------------------------------- beta = polarisation of q
print("\n=== identity: beta(A,C) = q(A^C)+q(A)+q(C) mod 2 ===")
def q(A):
    return (len(A) * (len(A) - 1) // 2) % 2
for d in (2, 3, 4, 5):
    BL = blades(d)
    ok = all(beta(A, C) == (q(A ^ C) + q(A) + q(C)) % 2 for A in BL for C in BL)
    print(f"  d={d}: {ok}")

print("\n=== all pre-committed kills evaluated; verdicts above are computed ===")
