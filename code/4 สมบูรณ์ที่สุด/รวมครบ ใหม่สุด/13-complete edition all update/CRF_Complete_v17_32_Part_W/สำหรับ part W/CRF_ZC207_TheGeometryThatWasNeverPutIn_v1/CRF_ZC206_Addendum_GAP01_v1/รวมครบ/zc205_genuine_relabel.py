"""
CORRECTION to the previous basis-independence test: the earlier "phi inside
beta1p" construction was VACUOUS -- since phi was selected to satisfy
beta1(phi(a),phi(b))==beta1(a,b) by definition, plugging it back into that
same formula trivially reproduces beta1 exactly, so nothing was actually
being tested. This script fixes that: phi is applied as a genuine POST-HOC
relabeling of the raw stored integer values, not inside the invariant
formula.

Step 0: find the FULL isometry group of beta1 (not just S3 bit-perms).
Step 1: build canonical fixed6 (k=4, raw) and nonsplit6 (ZC203, raw) ONCE.
Step 2: for every phi in the full group, relabel nonsplit6 ONLY (mismatched
         test) and check whether the hub-containment pattern [6,2,2,2,0,0]
         still holds against the UNCHANGED raw fixed6/set162.
Step 3: report exactly how many of the 96 automorphisms preserve the
         pattern and how many break it. No cherry-picking.
"""
from itertools import combinations, permutations

def beta1(a,b):
    return (bin(a).count('1')*bin(b).count('1')-bin(a&b).count('1'))%2

pts=list(range(8))
autos=[]
for perm in permutations(pts):
    ok=True
    for a in pts:
        for b in pts:
            if beta1(perm[a],perm[b])!=beta1(a,b): ok=False; break
        if not ok: break
    if ok: autos.append(perm)
print(f"Full isometry group order: {len(autos)}")

# ---- canonical raw ZC203 census ----
D=6; M=1<<D
def split63(v): return (v>>3, v&7)
def beta_pair(u,v):
    ua,ub=split63(u); va,vb=split63(v)
    return (beta1(ua,va)+beta1(ub,vb))%2
def max_isotropic(form):
    res=set()
    def extend(basis,span):
        cands=[x for x in range(M) if x not in span and all(form(x,s)==0 for s in span)]
        if not cands: res.add(frozenset(span)); return
        for c in cands:
            if c < (max(basis) if basis else -1): continue
            newspan=set(span)|{s^c for s in span}
            extend(basis+[c],newspan)
    extend([],{0})
    mx=max(len(s) for s in res)
    return [s for s in res if len(s)==mx]
pair_mx = max_isotropic(beta_pair)
Tsingle=[]
for cand in combinations(range(8),4):
    S=set(cand)
    if 0 in S and all(beta1(x,y)==0 for x in S for y in S) and all((x^y) in S for x in S for y in S):
        Tsingle.append(frozenset(S))
splitsets=set()
for T1 in Tsingle:
    for T2 in Tsingle:
        splitsets.add(frozenset((a<<3)|b for a in T1 for b in T2))
nonsplit6=[S for S in pair_mx if S not in splitsets]
print(f"ZC203 census (raw): {len(pair_mx)} total, {len(nonsplit6)} non-split")

# ---- canonical raw k=4 fixed6/set162 ----
K=4
def parts(v): return [(v>>(3*(K-1-i)))&7 for i in range(K)]
def beta(u,v):
    pu,pv=parts(u),parts(v)
    return sum(beta1(pu[i],pv[i]) for i in range(K))%2
rep=[0,1,2,4]
def q_to_mode(q):
    m=0
    for i in range(K):
        c=(q>>(2*(K-1-i)))&3
        m|=rep[c]<<(3*(K-1-i))
    return m
NQ=1<<(2*K); qmode=[q_to_mode(q) for q in range(NQ)]
def qbeta(x,y): return beta(qmode[x],qmode[y])
n=2*K; lags=[]
cols=list(range(n))
for piv in combinations(cols,4):
    free=[c for c in cols if c not in piv]
    freepos=[]
    for r,p in enumerate(piv):
        for c in free:
            if c>p: freepos.append((r,c))
    for mask in range(1<<len(freepos)):
        rows=[0]*4
        for r,p in enumerate(piv): rows[r]|=1<<(n-1-p)
        for bi,(r,c) in enumerate(freepos):
            if mask>>bi&1: rows[r]|=1<<(n-1-c)
        if all(qbeta(rows[i],rows[j])==0 for i in range(4) for j in range(i+1,4)):
            lags.append(tuple(rows))
psc=[7<<(3*(K-1-i)) for i in range(K)]
def span_modes(rows):
    gens=[qmode[r] for r in rows]+psc
    S={0}
    for g in gens: S|={s^g for s in S}
    return S
def support(v): return tuple(1 if (v>>(3*(K-1-i)))&7 else 0 for i in range(K))
bip=[]
for r in range(1,K):
    for S in combinations(range(K),r):
        Sc=tuple(i for i in range(K) if i not in S)
        if S<Sc: bip.append((set(S),set(Sc)))
b1_contexts=[]
for rows in lags:
    L=span_modes(rows)
    sup={v:support(v) for v in L}
    sepsets=[]
    for S,Sc in bip:
        a=sum(1 for v in L if all(sup[v][i]==0 for i in Sc))
        b=sum(1 for v in L if all(sup[v][i]==0 for i in S))
        if a*b==len(L): sepsets.append(S)
    parent=list(range(K))
    def find(x):
        while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    for i in range(K):
        for j in range(i+1,K):
            sep=any((i in S)!=(j in S) for S in sepsets)
            if not sep:
                pi_,pj_=find(i),find(j)
                if pi_!=pj_: parent[pi_]=pj_
    if len({find(i) for i in range(K)})==1: b1_contexts.append(frozenset(L))
pairs=list(combinations(range(K),2))
def content_profile(L):
    prof=[]
    for (i,j) in pairs:
        vals=set((parts(v)[i],parts(v)[j]) for v in L)
        prof.append(len(vals))
    return tuple(sorted(prof))
set162=[L for L in b1_contexts if content_profile(L)==(32,32,32,32,32,32)]
def permute_mode(v,perm):
    p=parts(v); newp=[0]*K
    for i in range(K): newp[perm[i]]=p[i]
    out=0
    for i in range(K): out|=newp[i]<<(3*(K-1-i))
    return out
def permute_context(L,perm): return frozenset(permute_mode(v,perm) for v in L)
S4=list(permutations(range(K)))
fixed6=[L for L in set162 if all(permute_context(L,perm)==L for perm in S4)]
print(f"k=4 (raw): 162-set {len(set162)}, S4-fixed {len(fixed6)}")

# ---- containment pattern helper (uses RAW k=4 extraction always) ----
def containment_pattern_vs(target_list):
    results=[]
    for target in target_list:
        cnt=0
        for L in set162:
            allin=True
            for (i,j) in pairs:
                others=[c for c in range(K) if c not in (i,j)]
                local=[v for v in L if all(((v>>(3*(K-1-c)))&7)==0 for c in others)]
                pairvals=set()
                for v in local:
                    bi=(v>>(3*(K-1-i)))&7; bj=(v>>(3*(K-1-j)))&7
                    pairvals.add((bi<<3)|bj)
                fs=frozenset(pairvals)
                if not (fs <= target): allin=False; break
            if allin: cnt+=1
        results.append(cnt)
    return results

baseline = containment_pattern_vs(nonsplit6)
print(f"\nbaseline (raw vs raw) pattern: {sorted(baseline, reverse=True)}")
assert sorted(baseline,reverse=True)==[6,2,2,2,0,0]

# ---- GENUINE post-hoc relabeling of nonsplit6 only (mismatched, real test) ----
def relabel_pair_object(S, phi):
    # S is a frozenset of 6-bit ints; phi relabels each 3-bit block
    out=set()
    for v in S:
        a,b = split63(v)
        out.add((phi[a]<<3)|phi[b])
    return frozenset(out)

print("\n=== genuine mismatched relabel: nonsplit6 relabeled by phi, fixed6/set162 RAW ===")
survive=0; broken=0
break_examples=[]
for perm in autos:
    phi = {i:perm[i] for i in range(8)}
    if all(phi[i]==i for i in range(8)): continue  # skip identity
    relabeled = [relabel_pair_object(S,phi) for S in nonsplit6]
    pat = containment_pattern_vs(relabeled)
    if sorted(pat,reverse=True)==[6,2,2,2,0,0]:
        survive+=1
    else:
        broken+=1
        if len(break_examples)<5: break_examples.append((perm,sorted(pat,reverse=True)))

print(f"non-identity automorphisms tested: {len(autos)-1}")
print(f"pattern SURVIVES (still [6,2,2,2,0,0]): {survive}")
print(f"pattern BREAKS: {broken}")
if break_examples:
    print("example breaks (perm, resulting sorted counts):")
    for perm,pat in break_examples:
        print(" ", perm, "->", pat)

print("\n" + "="*70)
print("FOLLOW-UP: the sorted-pattern test above is mathematically GUARANTEED")
print("to survive relabeling (since phi acts diagonally on beta_pair, it must")
print("permute nonsplit6 as a SET onto itself -- confirming this now, then")
print("asking the sharper question: does phi ever MOVE the hub object H to a")
print("different element, or is H a genuine FIXED POINT of the full group?")
print("="*70)

# find which literal object is "the hub" H (raw, count==6)
hub_idx = [k for k,c in enumerate(baseline) if c==6][0]
H = nonsplit6[hub_idx]
print(f"\nhub H (raw) = {sorted(H)}")

# is relabeled nonsplit6 (as a SET) == original nonsplit6 (as a SET), for every phi?
set_preserved = 0
for perm in autos:
    phi={i:perm[i] for i in range(8)}
    relabeled_set = set(relabel_pair_object(S,phi) for S in nonsplit6)
    if relabeled_set == set(nonsplit6): set_preserved += 1
print(f"nonsplit6 preserved AS A SET under phi: {set_preserved}/96")

# orbit of H under the full 96-element group action (this is the real question)
orbit_H = set()
for perm in autos:
    phi={i:perm[i] for i in range(8)}
    orbit_H.add(relabel_pair_object(H,phi))
print(f"\norbit of H under all 96 automorphisms: size {len(orbit_H)}")
print(f"stabilizer order (96/orbit size): {96//len(orbit_H) if len(orbit_H) else 'n/a'}")
if len(orbit_H)==1:
    print(">>> H is a FIXED POINT of the full isometry group -- intrinsically distinguished.")
else:
    print(">>> H is NOT fixed -- it moves under some automorphisms.")
    print(f">>> orbit members: {[sorted(s) for s in orbit_H]}")
    print(">>> is the orbit == all 6 nonsplit objects (single transitive orbit)?",
          orbit_H == set(nonsplit6))

# for completeness: orbit structure of ALL 6 nonsplit objects under the 96-group
print("\norbit of each nonsplit6 element under the full group:")
seen=set()
for idx,S in enumerate(nonsplit6):
    if S in seen: continue
    orb=set()
    for perm in autos:
        phi={i:perm[i] for i in range(8)}
        orb.add(relabel_pair_object(S,phi))
    seen |= orb
    print(f"  starting from nonsplit6[{idx}]: orbit size {len(orb)}")
