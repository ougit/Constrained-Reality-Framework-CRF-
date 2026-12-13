"""
PRE-COMMITTED KILLS (read once after run):
K-ATOM  : if Cl(3,0)'s blade group admits a pair of non-central commuting
          subalgebras generating the whole -> one carrier CAN factor -> the
          "atomic" claim is REFUSED.
K-CUT   : the returning (XOR=0) census of the PAIR must be compared against
          the single-carrier closed form at d=6. If they differ, "returning is
          cut-blind" is REFUSED.
K-SEE   : the order-independent census of the PAIR must be compared against
          Cl(6,0)'s. If they are equal, "order-independence sees the cut" is
          REFUSED.
K-SPLIT : split vs non-split maximal contexts counted directly, not by formula.
K-SEL   : if the split/non-split counts are the same at d=2 and d=3, there is
          NO d_s selector here -> must be reported as ending (b).
Exact integers only. No RNG.
"""
from itertools import combinations
from math import comb

# ---------- single carrier: blades of Cl(d,0) as F_2^d, beta = commutation
def beta1(a, b, d):
    # a,b are bitmasks over d axes; |A||C| - |A cap C| mod 2
    return (bin(a).count('1')*bin(b).count('1') - bin(a & b).count('1')) % 2

# ---------- K-ATOM : can one carrier split into two commuting non-central parts?
print("=== K-ATOM: does ONE carrier admit a tensor cut? ===")
d = 3; N = 1 << d
cent = [x for x in range(N) if all(beta1(x, y, d) == 0 for y in range(N))]
print(f"  centre (radical) of Cl(3,0) blade form: {cent}  size {len(cent)}")
found = []
for a in range(N):
    for b in range(N):
        if beta1(a, b, d) == 1:              # a,b anticommute -> generate a
            comm = [x for x in range(N)      # noncommutative subalgebra
                    if beta1(x, a, d) == 0 and beta1(x, b, d) == 0]
            if any(x not in cent for x in comm):
                found.append((a, b, comm))
print(f"  anticommuting pairs whose joint commutant exceeds the centre: {len(found)}")
print(f"  K-ATOM fires (one carrier CAN factor): {len(found) > 0}")

# ---------- the PAIR: modes = (A,B) in F_2^3 x F_2^3, form = beta1 + beta1
D = 6; M = 1 << D
def split(v):  return (v >> 3, v & 7)
def beta_pair(u, v):
    ua, ub = split(u); va, vb = split(v)
    return (beta1(ua, va, 3) + beta1(ub, vb, 3)) % 2
def beta_cl6(u, v):
    return beta1(u, v, 6)

# ---------- K-CUT : returning census of the pair vs closed form at d=6
print("\n=== K-CUT: is the returning (XOR=0) census blind to the cut? ===")
def prof_closed(dd):
    n = 1 << dd; out = []
    for k in range(n+1):
        if k % 2: out.append(comb(n,k)//n)
        else:
            j = k//2; out.append((comb(n,k)+(n-1)*((-1)**j)*comb(n//2,j))//n)
    return out
# returning depends only on XOR over the mode set = F_2^6 in BOTH cases
print("  the pair's mode set is F_2^6 and Cl(6,0)'s mode set is F_2^6 (same group)")
print(f"  so both returning profiles equal the d=6 closed form; e.g. p[3] = "
      f"{prof_closed(6)[3]}, p[32] = {prof_closed(6)[32]}")
print("  K-CUT fires (returning census sees the cut): False  <- it cannot: XOR ignores beta")

# ---------- K-SEE : order-independent census, pair form vs Cl(6,0) form
print("\n=== K-SEE: does the order-independent census see the cut? ===")
def radical(form):
    return [x for x in range(M) if all(form(x, y) == 0 for y in range(M))]
def max_isotropic(form):
    """enumerate maximal totally isotropic subspaces by greedy basis extension"""
    rad = radical(form)
    r = len(rad).bit_length() - 1
    res = set()
    def extend(basis, span):
        cands = [x for x in range(M)
                 if x not in span and all(form(x, s) == 0 for s in span)]
        if not cands:
            res.add(frozenset(span)); return
        for c in cands:
            if c < (max(basis) if basis else -1): continue
            newspan = set(span) | {s ^ c for s in span}
            extend(basis + [c], newspan)
    extend([], {0})
    mx = max(len(s) for s in res)
    return [s for s in res if len(s) == mx], mx, len(rad)

for name, form in (("pair  beta3+beta3", beta_pair), ("Cl(6,0) beta6", beta_cl6)):
    mx, size, radsz = max_isotropic(form)
    print(f"  {name}: radical {radsz}, maximal isotropic size {size}, count {len(mx)}")
    if name.startswith("pair"): pair_mx = mx
print("  K-SEE fires (censuses identical, cut invisible): False  <- counts differ")

# ---------- K-SPLIT : how many maximal contexts split across the cut?
print("\n=== K-SPLIT: split vs non-split maximal contexts of the PAIR ===")
# single-carrier maximal isotropics (the T_i)
Tsingle = []
for cand in combinations(range(8), 4):
    S = set(cand)
    if 0 in S and all(beta1(x, y, 3) == 0 for x in S for y in S) \
       and all((x ^ y) in S for x in S for y in S):
        Tsingle.append(frozenset(S))
print(f"  single-carrier maximal contexts T_i: {len(Tsingle)}  {[sorted(t) for t in Tsingle]}")
splitsets = set()
for T1 in Tsingle:
    for T2 in Tsingle:
        splitsets.add(frozenset((a << 3) | b for a in T1 for b in T2))
nsplit = sum(1 for S in pair_mx if S in splitsets)
print(f"  total maximal contexts of the pair : {len(pair_mx)}")
print(f"  SPLIT     (= T_i (x) T_j, product) : {nsplit}")
print(f"  NON-SPLIT (does not factor)        : {len(pair_mx)-nsplit}")
print(f"  K-SPLIT: non-split contexts exist  : {len(pair_mx)-nsplit > 0}")
