"""
ZC206 v2 --- master probe.
Exact integer arithmetic and exact group actions only. No engine, no RNG, no seeds.
Recomputes every claim folded into ZC206 v2, including all steps carried over from
the ZC205 Addendum, and emits the figure data.

Blade encoding: 3-bit integers 0..7 for Cl(3,0); beta1(a,b) = commutation form.
Carrier encoding: mode integer = k blocks of 3 bits.
Context = maximal isotropic (Lagrangian) subspace of the quotient by the radical.
"""
import json
from itertools import combinations, permutations

OUT = {}

# ---------------------------------------------------------------- beta1
def b1(a, b):
    return (bin(a).count('1') * bin(b).count('1') - bin(a & b).count('1')) % 2

# radical of beta1 on {0..7}
RAD1 = [a for a in range(8) if all(b1(a, b) == 0 for b in range(8))]
OUT['radical_beta1'] = RAD1                                # expect [0,7]

# ---------------------------------------------------------------- census at k
REP = [0, 1, 2, 4]      # coset representatives of {0..7}/{0,7}

def census(K):
    """Return (all contexts as frozensets of mode-ints, n_sep_cuts per context)."""
    def parts(v):
        return [(v >> (3 * (K - 1 - i))) & 7 for i in range(K)]
    def beta(u, v):
        pu, pv = parts(u), parts(v)
        return sum(b1(pu[i], pv[i]) for i in range(K)) % 2
    def q_to_mode(q):
        m = 0
        for i in range(K):
            c = (q >> (2 * (K - 1 - i))) & 3
            m |= REP[c] << (3 * (K - 1 - i))
        return m
    qmode = [q_to_mode(q) for q in range(1 << (2 * K))]
    def qbeta(x, y):
        return beta(qmode[x], qmode[y])
    n = 2 * K
    lags = []
    for piv in combinations(range(n), K):
        free = [c for c in range(n) if c not in piv]
        fp = [(r, c) for r, p in enumerate(piv) for c in free if c > p]
        for mask in range(1 << len(fp)):
            rows = [0] * K
            for r, p in enumerate(piv):
                rows[r] |= 1 << (n - 1 - p)
            for bi, (r, c) in enumerate(fp):
                if mask >> bi & 1:
                    rows[r] |= 1 << (n - 1 - c)
            if all(qbeta(rows[i], rows[j]) == 0 for i in range(K) for j in range(i + 1, K)):
                lags.append(tuple(rows))
    psc = [7 << (3 * (K - 1 - i)) for i in range(K)]
    def span(rows):
        S = {0}
        for g in [qmode[r] for r in rows] + psc:
            S |= {s ^ g for s in S}
        return frozenset(S)
    def onlyon(v, keep):
        return all(((v >> (3 * (K - 1 - i))) & 7) == 0 for i in range(K) if i not in keep)
    bips = []
    for r in range(1, K):
        for S in combinations(range(K), r):
            Sc = tuple(i for i in range(K) if i not in S)
            if S < Sc:
                bips.append((set(S), set(Sc)))
    ctxs, nsep = [], []
    for rows in lags:
        L = span(rows)
        c = 0
        for S, Sc in bips:
            a = sum(1 for v in L if onlyon(v, S))
            b = sum(1 for v in L if onlyon(v, Sc))
            if a * b == len(L):
                c += 1
        ctxs.append(L)
        nsep.append(c)
    return ctxs, nsep, onlyon

# ---- the ladder k = 1..4 : entanglement appears with no input -----------
ladder = {}
for K in (1, 2, 3, 4):
    ctxs, nsep, onlyon = census(K)
    fe = sum(1 for c in nsep if c == 0)
    ladder[K] = {'contexts': len(ctxs),
                 'fully_entangled': fe,
                 'not_fully': len(ctxs) - fe}
    if K == 4:
        C4, NS4, ONLY4 = ctxs, nsep, onlyon
    if K == 2:
        C2, NS2 = ctxs, nsep
print("STEP 0  ladder:", ladder)
OUT['ladder'] = ladder

# ---------------------------------------------------------------- STEP 1/2
K = 4
b1class = [L for L, s in zip(C4, NS4) if s == 0]
def pair_profile(L):
    return tuple(sorted(sum(1 for v in L if ONLY4(v, {i, j}))
                        for i, j in combinations(range(4), 2)))
prof = {}
for L in b1class:
    prof.setdefault(pair_profile(L), []).append(L)
OUT['k4_total'] = len(C4)
OUT['k4_fully_entangled'] = len(b1class)
OUT['pair_profiles'] = {str(k): len(v) for k, v in prof.items()}
print("STEP 1  k=4:", len(C4), "contexts,", len(b1class), "fully entangled")
print("STEP 2  pair profiles:", OUT['pair_profiles'])
C162 = prof[(8,) * 6]
C972 = prof[(4, 4, 4, 4, 8, 8)]

# --- k=3 flatness (the split is a k>=4 phenomenon) ----------------------
c3, s3, only3 = census(3)
b1c3 = [L for L, s in zip(c3, s3) if s == 0]
prof3 = {}
for L in b1c3:
    p = tuple(sorted(sum(1 for v in L if only3(v, {i, j}))
                     for i, j in combinations(range(3), 2)))
    prof3[p] = prof3.get(p, 0) + 1
OUT['k3_pair_profiles'] = {str(k): v for k, v in prof3.items()}
OUT['k3_flat'] = (len(prof3) == 1)
print("STEP 2b k=3 pair profiles:", OUT['k3_pair_profiles'], "flat:", OUT['k3_flat'])

# ---------------------------------------------------------------- STEP 3: S4
def permc(v, p, K=4):
    out = 0
    for i in range(K):
        out |= ((v >> (3 * (K - 1 - i))) & 7) << (3 * (K - 1 - p[i]))
    return out

S4 = list(permutations(range(4)))
def orbits_under(cls, acts):
    idx = {L: i for i, L in enumerate(cls)}
    seen, orbs = set(), []
    for i, L in enumerate(cls):
        if i in seen:
            continue
        o = set()
        for f in acts:
            img = f(L)
            if img in idx:
                o.add(idx[img])
        seen |= o
        orbs.append(sorted(o))
    return orbs

acts_S4 = [(lambda p: (lambda L: frozenset(permc(v, p) for v in L)))(p) for p in S4]
orb162_S4 = orbits_under(C162, acts_S4)
orb972_S4 = orbits_under(C972, acts_S4)
def spec(orbs, G):
    d = {}
    for o in orbs:
        d[G // len(o)] = d.get(G // len(o), 0) + 1
    return dict(sorted(d.items(), reverse=True))
OUT['S4_162'] = {'n_orbits': len(orb162_S4), 'stab_spectrum': spec(orb162_S4, 24),
                 'sum': sum(len(o) for o in orb162_S4)}
OUT['S4_972'] = {'n_orbits': len(orb972_S4), 'stab_spectrum': spec(orb972_S4, 24),
                 'sum': sum(len(o) for o in orb972_S4)}
print("STEP 3  S4 on 162:", OUT['S4_162'])
print("STEP 3  S4 on 972:", OUT['S4_972'])

# ---------------------------------------------------------------- STEP 4: order-96
G96 = [phi for phi in permutations(range(8))
       if all(b1(phi[a], phi[b]) == b1(a, b) for a in range(8) for b in range(a + 1, 8))]
OUT['isom_beta1_order'] = len(G96)
OUT['isom_search_space'] = 40320
print("STEP 4  |Isom(beta1)| =", len(G96), "out of 8! =", 40320)

# --- STEP 5: identify the group: Z2 x B3 -------------------------------
def comp(p, q):  # p after q
    return tuple(p[q[i]] for i in range(8))
IDp = tuple(range(8))
swap07 = tuple([7, 1, 2, 3, 4, 5, 6, 0])
OUT['swap07_is_isometry'] = swap07 in set(G96)
OUT['swap07_central'] = all(comp(swap07, g) == comp(g, swap07) for g in G96)
fix07 = [g for g in G96 if g[0] == 0 and g[7] == 7]
OUT['subgroup_fixing_0_7'] = len(fix07)
recon = {comp(s, g) for s in (IDp, swap07) for g in fix07}
OUT['Z2_times_B3_reconstructs'] = (len(recon) == 96 and recon == set(G96))
def order_of(g):
    x, n = g, 1
    while x != IDp:
        x, n = comp(x, g), n + 1
    return n
op = {}
for g in G96:
    o = order_of(g)
    op[o] = op.get(o, 0) + 1
OUT['element_order_profile_96'] = dict(sorted(op.items()))
op48 = {}
for g in fix07:
    o = order_of(g)
    op48[o] = op48.get(o, 0) + 1
OUT['element_order_profile_48'] = dict(sorted(op48.items()))
print("STEP 5  swap07 isometry:", OUT['swap07_is_isometry'],
      "central:", OUT['swap07_central'],
      "| fixing {0,7} pointwise:", len(fix07),
      "| reconstructs:", OUT['Z2_times_B3_reconstructs'])
print("STEP 5  element orders (96):", OUT['element_order_profile_96'])

# ---------------------------------------------------------------- STEP 6: ZC203 + hub
ent2 = [L for L, s in zip(C2, NS2) if s == 0]
sep2 = [L for L, s in zip(C2, NS2) if s > 0]
OUT['k2_entangled'] = len(ent2)
OUT['k2_separable'] = len(sep2)
def diag_apply(v, phi, K=4):
    out = 0
    for i in range(K):
        out |= phi[(v >> (3 * (K - 1 - i))) & 7] << (3 * (K - 1 - i))
    return out
acts96_k2 = [(lambda phi: (lambda L: frozenset(diag_apply(v, phi, 2) for v in L)))(phi)
             for phi in G96]
orb_ent2 = orbits_under(ent2, acts96_k2)
OUT['zc203_six_orbit_sizes'] = sorted(len(o) for o in orb_ent2)
hub_idx = [o[0] for o in orb_ent2 if len(o) == 1]
OUT['hub_exists'] = (len(hub_idx) == 1)
print("STEP 6  ZC203 six under Diag(96): orbit sizes", OUT['zc203_six_orbit_sizes'])

# --- STEP 7: hub-containment law (FIND-ZC205-04) -----------------------
def pair_local(L, i, j):
    """image of the {i,j}-supported part of L in the k=2 mode space"""
    out = set()
    for v in L:
        if ONLY4(v, {i, j}):
            bi = (v >> (3 * (4 - 1 - i))) & 7
            bj = (v >> (3 * (4 - 1 - j))) & 7
            out.add((bi << 3) | bj)
    return frozenset(out)

PAIRS = list(combinations(range(4), 2))
contain_counts = []
for E in ent2:
    n = sum(1 for L in C162 if all(pair_local(L, i, j) <= E for i, j in PAIRS))
    contain_counts.append(n)
OUT['hub_containment_counts'] = sorted(contain_counts, reverse=True)
hub = ent2[contain_counts.index(max(contain_counts))]
hub_set = frozenset(L for L in C162 if all(pair_local(L, i, j) <= hub for i, j in PAIRS))
S4fixed = [L for L in C162 if all(frozenset(permc(v, p) for v in L) == L for p in S4)]
OUT['n_S4_fixed'] = len(S4fixed)
OUT['hub_set_equals_S4fixed'] = (hub_set == frozenset(S4fixed))
OUT['hub_is_the_size1_orbit'] = (ent2.index(hub) in hub_idx)
print("STEP 7  containment counts:", OUT['hub_containment_counts'],
      "| hub-set == S4-fixed:", OUT['hub_set_equals_S4fixed'],
      "| hub is the fixed point:", OUT['hub_is_the_size1_orbit'])
# correspondence: which orbit does each ZC203 object sit in vs its count
corr = []
for o in orb_ent2:
    corr.append({'orbit_size': len(o),
                 'containment_counts': sorted(contain_counts[i] for i in o)})
OUT['orbit_vs_containment'] = corr
print("STEP 7  orbit <-> containment:", corr)

# ---------------------------------------------------------------- STEP 8: diagonals
def diagonal(L):
    return frozenset(b for b in range(8) if (b << 9 | b << 6 | b << 3 | b) in L)
D_of = {L: diagonal(L) for L in S4fixed}
OUT['S4fixed_diagonal_sizes'] = sorted(len(D_of[L]) for L in S4fixed)
half = [L for L in S4fixed if len(D_of[L]) == 4]
OUT['half_diagonals'] = sorted(sorted(D_of[L]) for L in half)
OUT['half_contain_centre'] = all(set(RAD1) <= D_of[L] for L in half)
OUT['half_xor_closed'] = all(all((x ^ y) in D_of[L] for x in D_of[L] for y in D_of[L])
                             for L in half)
def pax(x, p):
    o = 0
    for i in range(3):
        if x >> i & 1:
            o |= 1 << p[i]
    return o
Ds = [D_of[L] for L in half]
axorb = {frozenset(pax(x, p) for x in Ds[0]) for p in permutations(range(3))}
OUT['half_one_axis_orbit'] = (set(Ds) == axorb)
print("STEP 8  |D| sizes:", OUT['S4fixed_diagonal_sizes'],
      "| the three |D|=4:", OUT['half_diagonals'],
      "| centre:", OUT['half_contain_centre'],
      "| closed:", OUT['half_xor_closed'],
      "| one axis orbit:", OUT['half_one_axis_orbit'])

# ---------------------------------------------------------------- STEP 9: b-invariant / NOT-01
MIRROR = [(x, 7 ^ x) for x in range(8) if x < (7 ^ x)]
def bcount(S):
    return sum(1 for x, y in MIRROR if x in S and y in S)
ZC200_size2 = [frozenset([0, 1, 2, 4]), frozenset([3, 5, 6, 7]),
               frozenset([0, 3, 5, 6]), frozenset([1, 2, 4, 7])]
OUT['zc200_size2_b'] = [bcount(S) for S in ZC200_size2]
OUT['Ti_b'] = [bcount(D) for D in Ds]
OUT['not01_hits'] = sum(1 for D in Ds if D in ZC200_size2)
print("STEP 9  b(ZC200 size-2) =", OUT['zc200_size2_b'],
      "| b(T_i) =", OUT['Ti_b'], "| hits:", OUT['not01_hits'])

# --- ZC200's 70 middle-level objects recounted under the true group ----
seventy = [frozenset(s) for s in combinations(range(8), 4)]
acts96_sets = [(lambda phi: (lambda S: frozenset(phi[x] for x in S)))(phi) for phi in G96]
orb70 = orbits_under(seventy, acts96_sets)
OUT['seventy_orbits_under_96'] = sorted(len(o) for o in orb70)
OUT['seventy_total'] = sum(len(o) for o in orb70)
print("STEP 9b  70 middle-level under order-96:", OUT['seventy_orbits_under_96'])

# ---------------------------------------------------------------- STEP 10: combined group
# generators of G96
Gset = set(G96)
gens96 = []
cur = {IDp}
for g in G96:
    if g in cur:
        continue
    gens96.append(g)
    frontier, cur = [IDp], {IDp}
    changed = True
    while changed:
        changed = False
        new = set()
        for x in cur:
            for h in gens96:
                y = comp(x, h)
                if y not in cur:
                    new.add(y)
        if new:
            cur |= new
            changed = True
    if len(cur) == 96:
        break
OUT['n_generators_96'] = len(gens96)

gensS4 = [(1, 0, 2, 3), (1, 2, 3, 0)]
def act_perm(p):
    return lambda L: frozenset(permc(v, p) for v in L)
def act_diag(phi):
    return lambda L: frozenset(diag_apply(v, phi) for v in L)
GEN_ACTS = [act_perm(p) for p in gensS4] + [act_diag(g) for g in gens96]
GEN_ACTS_DIAG = [act_diag(g) for g in gens96]

def orbits_bfs(cls, gen_acts):
    idx = {L: i for i, L in enumerate(cls)}
    seen, orbs = set(), []
    for i, L in enumerate(cls):
        if i in seen:
            continue
        o, stack = {i}, [L]
        while stack:
            X = stack.pop()
            for f in gen_acts:
                Y = f(X)
                j = idx.get(Y)
                if j is not None and j not in o:
                    o.add(j)
                    stack.append(Y)
        seen |= o
        orbs.append(sorted(o))
    return orbs

orb162_G = orbits_bfs(C162, GEN_ACTS)
orb972_G = orbits_bfs(C972, GEN_ACTS)
OUT['G2304_162'] = {'n_orbits': len(orb162_G),
                    'sizes': sorted(len(o) for o in orb162_G),
                    'stab_spectrum': spec(orb162_G, 2304)}
OUT['G2304_972'] = {'n_orbits': len(orb972_G),
                    'sizes': sorted(len(o) for o in orb972_G),
                    'stab_spectrum': spec(orb972_G, 2304)}
print("STEP 10 combined 2304 on 162:", OUT['G2304_162'])
print("STEP 10 combined 2304 on 972:", OUT['G2304_972'])

orb162_D = orbits_bfs(C162, GEN_ACTS_DIAG)
orb972_D = orbits_bfs(C972, GEN_ACTS_DIAG)
OUT['Diag96_162'] = {'n_orbits': len(orb162_D), 'stab_spectrum': spec(orb162_D, 96)}
OUT['Diag96_972'] = {'n_orbits': len(orb972_D), 'stab_spectrum': spec(orb972_D, 96)}
print("STEP 10 Diag-96 alone on 162:", OUT['Diag96_162'], "| 972:", OUT['Diag96_972'])

# ---------------------------------------------------------------- STEP 11: the 3x2 grid
orb6_D = orbits_bfs(S4fixed, GEN_ACTS_DIAG)
OUT['six_Diag_orbit_sizes'] = sorted(len(o) for o in orb6_D)
OUT['six_Diag_orbit_Dsizes'] = [sorted({len(D_of[S4fixed[i]]) for i in o}) for o in orb6_D]
KV1 = OUT['six_Diag_orbit_sizes'] == [3, 3]
KV2 = all(len(x) == 1 for x in OUT['six_Diag_orbit_Dsizes'])
KV3 = KV2 and sorted(x[0] for x in OUT['six_Diag_orbit_Dsizes']) == [4, 8]
OUT['KV1'], OUT['KV2'], OUT['KV3'] = KV1, KV2, KV3
print("STEP 11 six under Diag-96:", OUT['six_Diag_orbit_sizes'],
      OUT['six_Diag_orbit_Dsizes'], "KV1/2/3:", KV1, KV2, KV3)

# satellite pairs: the 3 other ZC203 objects with count 2
sat = []
for i, E in enumerate(ent2):
    if contain_counts[i] == 2:
        sat.append(frozenset(L for L in C162 if all(pair_local(L, a, b) <= E
                                                    for a, b in PAIRS)))
OUT['n_satellite_pairs'] = len(sat)
grid_ok = True
for o in orb6_D:
    members = {S4fixed[i] for i in o}
    hits = [len(members & s) for s in sat]
    if sorted(hits) != [1, 1, 1]:
        grid_ok = False
OUT['grid_3x2'] = grid_ok and len(sat) == 3
# explicit grid assignment: rows = Diag-orbit, cols = satellite pair
grid = []
for o in orb6_D:
    members = [S4fixed[i] for i in o]
    row = {'D_size': len(D_of[members[0]]), 'cells': [None, None, None]}
    for L in members:
        for si, s in enumerate(sat):
            if L in s:
                row['cells'][si] = sorted(D_of[L])
    grid.append(row)
grid.sort(key=lambda r: -r['D_size'])
OUT['grid_assignment'] = grid
print("STEP 11 grid assignment:", grid)
print("STEP 11 3x2 grid (each Diag-orbit meets each satellite pair once):",
      OUT['grid_3x2'])

# ---------------------------------------------------------------- STEP 12: 256 stabiliser
big = [o for o in orb972_G if 2304 // len(o) == 256]
OUT['n_orbits_stab256'] = len(big)
if big:
    L0 = C972[big[0][0]]
    permpart = [p for p in S4 if act_perm(p)(L0) == L0]
    locpart = [g for g in G96 if act_diag(g)(L0) == L0]
    OUT['stab256_perm_order'] = len(permpart)
    OUT['stab256_local_order'] = len(locpart)
    OUT['stab256_factorises'] = (len(permpart) * len(locpart) == 256)
    po = {}
    for p in permpart:
        x, n = p, 1
        while x != (0, 1, 2, 3):
            x, n = tuple(x[q] for q in p), n + 1
        po[n] = po.get(n, 0) + 1
    OUT['stab256_perm_order_profile'] = dict(sorted(po.items()))
    lo = {}
    for g in locpart:
        o = order_of(g)
        lo[o] = lo.get(o, 0) + 1
    OUT['stab256_local_order_profile'] = dict(sorted(lo.items()))
    # the perm part as a partition stabiliser
    OUT['stab256_perm_is_D4'] = (len(permpart) == 8 and
                                 OUT['stab256_perm_order_profile'].get(4, 0) == 2)
print("STEP 12 stab-256 orbits:", OUT['n_orbits_stab256'],
      "perm x local =", OUT.get('stab256_perm_order'), "x",
      OUT.get('stab256_local_order'), "->", OUT.get('stab256_factorises'),
      "| perm order profile", OUT.get('stab256_perm_order_profile'))

# the S4-only stabiliser-8 class of the 972 is D4
c8 = [o for o in orb972_S4 if 24 // len(o) == 8]
OUT['S4_972_stab8_orbits'] = len(c8)
if c8:
    L1 = C972[c8[0][0]]
    st = [p for p in S4 if act_perm(p)(L1) == L1]
    po = {}
    for p in st:
        x, n = p, 1
        while x != (0, 1, 2, 3):
            x, n = tuple(x[q] for q in p), n + 1
        po[n] = po.get(n, 0) + 1
    OUT['S4_972_stab8_order_profile'] = dict(sorted(po.items()))
    OUT['S4_972_stab8_is_D4'] = (len(st) == 8 and po.get(4, 0) == 2)
print("STEP 12b S4-only stab-8 class is D4:", OUT.get('S4_972_stab8_is_D4'),
      OUT.get('S4_972_stab8_order_profile'))

with open('zc206_master_results.json', 'w') as f:
    json.dump({k: (v if not isinstance(v, (set, frozenset)) else sorted(v))
               for k, v in OUT.items()}, f, indent=1, default=str)
print("\nwrote zc206_master_results.json")
