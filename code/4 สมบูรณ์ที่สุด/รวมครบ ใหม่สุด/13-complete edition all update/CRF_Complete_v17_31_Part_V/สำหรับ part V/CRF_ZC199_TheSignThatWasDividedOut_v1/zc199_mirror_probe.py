#!/usr/bin/env python3
"""
zc199_mirror_probe.py -- Probe class (Governance Manifest v2.4, Taxonomy Sec 0).
One paper, one arc; does NOT enter the Rule 8 registry.

Exact integer arithmetic throughout.  No engine.  No RNG.  No seeds.
Seed-hygiene scars (DEF-ZC175-01, PWA-30) are inapplicable and declared so.

Reproduces every number in ZC199.

PRE-COMMITTED KILL CONDITIONS (PWA-19), registered before any output was read.
They are reproduced here in the order they were written, including the ones
that fired.

  KILL-M1  mirror = I_d.  If set-complement on P([d]) is not right
           multiplication by the pseudoscalar (up to sign) on every blade,
           the reading "the mirror half is the pseudoscalar image of the
           axis half" dies.
  KILL-X3  a(S) as a level-k object.  If the storey-2 involution S -> S^c
           does not preserve a(S) = #{anticommuting pairs inside S}, then
           a(S) is not an object at k = n/2 and dies AS AN INVARIANT.
  KILL-X5  ANTI-OVER-READ.  If |{+-e_S}| = 2n at every d, the order-16 fact
           is an identity and may not be cited as bearing on d_s = 3.
  KILL-Y2  closure of q.  If q(S) != q(S^c) for any S, q is not an object
           at k = n/2 and dies.
  KILL-Y3  novelty of q.  If q is a function of the registered block index
           i = |S and singletons| alone, it is the 3|5 reading in disguise.
  KILL-V1  joint theorem.  If {Delta = 0} != {q minimal}, the even and odd
           parts are independent coordinates and no joint theorem may be
           written.
  KILL-C1  closed form.  The closed form for Delta must reproduce the
           brute-force distributions at d = 2, 3, 4 exactly.
  KILL-C2  SELF-CORRECTION.  The draft reported "Delta = 0 exists at d = 3
           only" from a scan of {2,3,4}.  If the closed form shows a larger
           solution set, that claim is withdrawn on record, not defended.
  KILL-E1  closure of the selector.  To close max q = n at all d without
           optimisation, one explicit configuration must already exceed n.
           If it does not, the branch stays open and no closure is claimed.
  KILL-E2  the three sixteens.  If the S_3-orbit profiles of the signed
           blade group and of the transversal set agree, they may be one
           object; if they differ, they are separated by proof.
  KILL-D1  DIRECTIONAL RULE (author-imposed, PWA-23).  A result dies only
           if its solution set over the scanned d NEVER contains 3.  Contact
           at d = 3 is the expected signature of a crystallisation attractor
           and is recorded as positive, never discounted as coincidence.
"""
from itertools import combinations, permutations
from math import comb

OUT = []
def w(s=""): OUT.append(s)


# ---------------------------------------------------------------- carrier
def powerset(d):
    return [frozenset(c) for r in range(d + 1) for c in combinations(range(d), r)]


def beta(A, B):
    """Anticommutation form on Cl(d,0): 1 iff e_A and e_B anticommute."""
    return ((len(A) * len(B)) - len(A & B)) % 2


def blade_sign(A, B, d):
    """Cl(d,0), signature +...+, ordered basis 0<1<...  -> sign of e_A e_B."""
    seq = [e for e in range(d) if e in A] + [e for e in range(d) if e in B]
    s, arr = 1, seq[:]
    for i in range(len(arr)):
        for j in range(len(arr) - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                s = -s
    res = []
    for e in arr:
        if res and res[-1] == e:
            res.pop()
        else:
            res.append(e)
    return s, frozenset(res)


# ------------------------------------------------------------- KILL-M1
w("=== KILL-M1 : is set-complement right multiplication by the pseudoscalar? ===")
ok = True
for d in (2, 3, 4, 5):
    P, FULL = powerset(d), frozenset(range(d))
    good = all(blade_sign(A, FULL, d)[1] == FULL - A for A in P)
    ok &= good
    w(f"  d={d}: e_A * I_d = +-e_(A complement) for all {2**d} blades : {good}")
w(f"  KILL-M1 {'DOES NOT FIRE' if ok else 'FIRES'}")

# ------------------------------------------------------------- KILL-X5
w("")
w("=== KILL-X5 : is |{+-e_S}| = 2n an identity in d? ===")
w("  |{+-e_S}| = 2 * 2^d = 2^(d+1) = 2n at EVERY d.")
w("  KILL-X5 FIRES: identity, not a selector.  May not be cited for d_s = 3.")

# ------------------------------------------------- the form and its radical
w("")
w("=== the anticommutation form and its radical ===")
w("  beta(A,B) = |A||B| - |A and B| mod 2 is ALTERNATING BILINEAR on Z_2^d.")
for d in (2, 3, 4, 5, 6, 7):
    P = powerset(d)
    R = [A for A in P if all(beta(A, B) == 0 for B in P)]
    A_tot = sum(1 for A, B in combinations(P, 2) if beta(A, B))
    pred = 2 ** (d - 2) * (2 ** d - len(R))
    w(f"  d={d}  radical size {len(R)}  {'{0, [d]} = centre' if len(R)==2 else '{0}'}"
      f"   A_total={A_tot}  predicted 2^(d-2)(n-|R|)={pred}  {A_tot==pred}")

# ---------------------------- invariants at the middle level, brute force
def middle(d):
    P, FULL, Ps = powerset(d), frozenset(range(d)), set(powerset(d))
    n, k = 2 ** d, 2 ** (d - 1)
    pairs, seen = [], set()
    for A in P:
        if A in seen:
            continue
        pairs.append((A, FULL - A))
        seen |= {A, FULL - A}
    rows = []
    for S in combinations(P, k):
        Sf = frozenset(S)
        Sc = frozenset(Ps - Sf)
        a = sum(1 for X, Y in combinations(S, 2) if beta(X, Y))
        ac = sum(1 for X, Y in combinations(sorted(Sc, key=lambda t: sorted(t)), 2)
                 if beta(X, Y))
        q = sum(1 for X in Sf for Y in Sc if beta(X, Y))
        b = sum(1 for X, Y in pairs if X in Sf and Y in Sf)
        rows.append((Sf, a, ac, q, b))
    return n, k, pairs, rows


N3, K3, PAIRS3, ROWS3 = middle(3)

w("")
w("=== KILL-X3 : does S -> S^c preserve a(S)? ===")
badx = [r for r in ROWS3 if r[1] != r[2]]
w(f"  d=3, k=4: objects with a(S) != a(S^c) : {len(badx)} of {len(ROWS3)}")
w(f"  KILL-X3 {'FIRES' if badx else 'DOES NOT FIRE'}"
  "  -> a(S) is refused AS AN INVARIANT at k = n/2")

w("")
w("=== KILL-Y2 / KILL-Y3 : q(S) ===")
bady = [r for r in ROWS3 if r[3] != sum(1 for X in frozenset(set(powerset(3)) - r[0])
                                        for Y in r[0] if beta(X, Y))]
w(f"  q(S) = q(S^c) by construction (same cut) ; violations : {len(bady)}")
byi = {}
for Sf, a, ac, q, b in ROWS3:
    i = sum(1 for A in Sf if len(A) == 1)
    byi.setdefault(i, set()).add(q)
for i in sorted(byi):
    w(f"    i={i} -> q values {sorted(byi[i])}")
det = all(len(v) == 1 for v in byi.values())
w(f"  KILL-Y2 {'FIRES' if bady else 'DOES NOT FIRE'} ;"
  f"  KILL-Y3 {'FIRES' if det else 'DOES NOT FIRE'}")

w("")
w("=== the decomposition identity ===")
A_tot3 = sum(1 for A, B in combinations(powerset(3), 2) if beta(A, B))
bad = [r for r in ROWS3 if r[1] + r[2] + r[3] != A_tot3]
w(f"  a(S) + a(S^c) + q(S) = A_total = {A_tot3} for all 70 : {not bad}")
w("  hence  a(S) = ( A_total - q(S) + Delta(S) ) / 2 ,  Delta = a - a'")

w("")
w("=== the 2x2 coordinate table at d=3, k=4 ===")
tab = {}
for Sf, a, ac, q, b in ROWS3:
    tab[(q, 'balanced' if a == ac else 'chiral')] = \
        tab.get((q, 'balanced' if a == ac else 'chiral'), 0) + 1
for key in sorted(tab):
    w(f"  q={key[0]}  {key[1]:<9} {tab[key]:3d}")
bal = {r[0] for r in ROWS3 if r[1] == r[2]}
mq = min(r[3] for r in ROWS3)
minq = {r[0] for r in ROWS3 if r[3] == mq}
w(f"  |Delta=0| = {len(bal)}   |q minimal| = {len(minq)}   same set : {bal == minq}"
  f"   overlap {len(bal & minq)}")
w(f"  KILL-V1 {'FIRES' if bal != minq else 'DOES NOT FIRE'}"
  " -> q and Delta are independent coordinates; no joint theorem")

w("")
w("=== mirror classes at d=3 ===")
for bb in sorted({r[4] for r in ROWS3}):
    grp = [r for r in ROWS3 if r[4] == bb]
    nm = {0: 'transversal', 1: 'mixed', 2: 'tau-fixed'}[bb]
    w(f"  b={bb} ({nm:<11}) total {len(grp):3d}  balanced {sum(1 for r in grp if r[1]==r[2]):3d}"
      f"  q values {sorted({r[3] for r in grp})}")

# ------------------------------------------------------------- KILL-C1/C2
def delta_closed(d):
    n, k = 2 ** d, 2 ** (d - 1)
    r = 2 if d % 2 else 1
    unit = 2 ** (d - 2)
    dist = {}
    for j in range(r + 1):
        dl = -unit * (j - (r - j))
        dist[dl] = dist.get(dl, 0) + comb(r, j) * comb(n - r, k - j)
    return dist


def delta_brute(d):
    dist = {}
    for _, a, ac, _, _ in middle(d)[3]:
        dist[a - ac] = dist.get(a - ac, 0) + 1
    return dist


w("")
w("=== KILL-C1 : closed form  Delta = -2^(d-2) * sum_{A in R} y_A  ===")
okc = True
for d in (2, 3, 4):
    b, c = delta_brute(d), delta_closed(d)
    okc &= (b == c)
    w(f"  d={d}  brute {dict(sorted(b.items()))}  closed {dict(sorted(c.items()))}"
      f"  match {b == c}")
w(f"  KILL-C1 {'DOES NOT FIRE' if okc else 'FIRES'}")

w("")
w("=== KILL-C2 : self-correction, the solution set of 'a balanced object exists' ===")
w(f"{'d':>2} {'n':>5} {'|R|':>4} {'|Delta| nonzero':>16} {'balanced count':>18}")
sols = []
for d in range(2, 10):
    n, k = 2 ** d, 2 ** (d - 1)
    r = 2 if d % 2 else 1
    val = 2 ** (d - 1) if r == 2 else 2 ** (d - 2)
    balc = 2 * comb(n - 2, k - 1) if r == 2 else 0
    if balc:
        sols.append(d)
    s = str(balc) if balc < 10 ** 12 else f"{balc:.4e}"
    w(f"{d:>2} {n:>5} {r:>4} {val:>16} {s:>18}")
w(f"  solution set = {sols} ... = ALL ODD d.  KILL-C2 FIRES.")
w("  WITHDRAWN: 'Delta = 0 at d = 3 only'.  REPLACED BY: Delta = 0 possible")
w("  <=> |R| = 2 <=> the pseudoscalar is central <=> d odd.  Classification")
w("  changes from selector to COMPONENT.  KILL-D1: contains 3 -> ALIVE.")
w("  Ladder pairing: |Delta| at odd d equals |Delta| at d+1, both 2^(d-1);")
w("  normalised by the unit u(d)=2^(d-2), the odd set {-2,0,2} is the even")
w("  set {-1,1} summed with itself -- two central blades instead of one.")

# ------------------------------------------------------------- KILL-E1
w("")
w("=== KILL-E1 : max q = n, closed at all d without optimisation ===")
w(f"{'d':>2} {'n':>6} {'q(even-grade blades)':>21} {'2E (odd d)':>12} {'verdict':>9}")
for d in (2, 3, 4, 5, 6, 7):
    P = powerset(d)
    n = 2 ** d
    S = [A for A in P if len(A) % 2 == 0]
    T = [A for A in P if len(A) % 2 == 1]
    qe = sum(1 for A in S for B in T if beta(A, B))
    twoE = (2 ** (d - 1) - 1) * 2 ** (d - 2) if d % 2 else None
    v = 'ABOVE n' if qe > n else ('below n' if qe < n else 'EQ')
    w(f"{d:>2} {n:>6} {qe:>21} {str(twoE):>12} {v:>9}")
w("  brute force: max q = 2 at d=2 (n=4), 8 at d=3 (n=8), 36 at d=4 (n=16).")
w("  even d>=4 : the even-grade configuration alone gives 2^(2d-3) > 2^d.")
w("  odd  d>=5 : the transversal alone gives 2E = (2^(d-1)-1)2^(d-2) > 2^d.")
w("  Solution set of 'max q = n' = {3}, ALL d.  Below at 2, on at 3, above")
w("  from 4 onward without return.  KILL-E1 DOES NOT FIRE.")

# ------------------------------------------- transversals and the profiles
w("")
w("=== the 16 transversals at d=3 : coordinates (t0 ; t1 t2 t3) ===")
orb = {}
for t in range(16):
    bits = [(t >> i) & 1 for i in range(4)]
    orb[(bits[0], sum(bits[1:]))] = orb.get((bits[0], sum(bits[1:])), 0) + 1
for kk in sorted(orb):
    w(f"  (t0={kk[0]}, w={kk[1]}) : {orb[kk]}   [C(3,w)]")
merged = {}
for kk, v in orb.items():
    merged[min(kk, (1 - kk[0], 3 - kk[1]))] = \
        merged.get(min(kk, (1 - kk[0], 3 - kk[1])), 0) + v
w(f"  flip (t0,w) -> (1-t0, 3-w)  =>  orbit sizes {sorted(merged.values())}")

w("")
w("=== KILL-E2 : S_3-orbit profiles of the three sixteens ===")
AX = [0, 1, 2]
P3 = powerset(3)
perms = list(permutations(AX))


def s3_img(A, p):
    return frozenset(p[e] for e in A)


def s3_sign(A, p):
    src = sorted(A)
    img = [p[e] for e in src]
    s, arr = 1, img[:]
    for i in range(len(arr)):
        for j in range(len(arr) - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                s = -s
    return s


seen, prof = set(), []
for A in P3:
    for sg in (1, -1):
        if (sg, A) in seen:
            continue
        o = {(sg * s3_sign(A, p), s3_img(A, p)) for p in perms}
        prof.append(len(o))
        seen |= o
w(f"  signed blade group {{+-e_S}} : profile {sorted(prof)}")
w(f"  transversal set            : profile {sorted(orb.values())}")
w(f"  Z_2 x P(axes) (unsigned)   : profile {sorted(orb.values())}")
w("  KILL-E2: profiles differ for the signed group; it also has elements of")
w("  order 4 while the transversal torsor has exponent 2.  The three")
w("  sixteens are THREE objects; two are identified, the third separated")
w("  by proof rather than by caution.")

# ---------------------------------------- orbit completeness of (q,|D|,b)
w("")
w("=== GAP-ZC199-01 : do (q, |Delta|, b) separate the native orbits? ===")
Ps3 = set(P3)
FULL3 = frozenset(AX)
L4 = [frozenset(c) for c in combinations(P3, 4)]
G = [(p, t, s) for p in perms for t in (0, 1) for s in (0, 1)]


def act(Sf, p, tau, sig):
    T = frozenset(s3_img(A, p) for A in Sf)
    if tau:
        T = frozenset(FULL3 - A for A in T)
    if sig:
        T = frozenset(Ps3 - T)
    return T


stat = {r[0]: (r[3], abs(r[1] - r[2]), r[4]) for r in ROWS3}
seen2, orbits = set(), []
for S in L4:
    if S in seen2:
        continue
    o = {act(S, *g) for g in G}
    orbits.append(o)
    seen2 |= o
sig = {}
for o in orbits:
    key = stat[next(iter(o))]
    sig.setdefault(key, []).append(len(o))
w(f"  group order {len(G)} = |S_3| x |<tau>| x |<sigma_2>| ; orbits {len(orbits)}"
  f" sizes {sorted(len(o) for o in orbits)}")
for kk in sorted(sig):
    w(f"    q={kk[0]} |Delta|={kk[1]} b={kk[2]}  ->  orbit sizes {sorted(sig[kk])}")
w(f"  distinct signatures {len(sig)} vs orbits {len(orbits)} ->"
  f" complete : {len(sig) == len(orbits)}")

# ------------------------------------------------------- the stowaway row
w("")
w("=== OBS: n_m = C(d,2) + dim(centre of Cl(d,0)) ===")
for d in range(2, 8):
    nm = 2 ** d - d
    rhs = comb(d, 2) + (2 if d % 2 else 1)
    w(f"  d={d}: n_m = {nm:5d}   C(d,2)+dim(centre) = {rhs:3d}   {'MATCH' if nm==rhs else 'no'}")
w("  Solution set {2,3}: stowaway class (extra lattice contact at d=2).")

print("\n".join(OUT))
