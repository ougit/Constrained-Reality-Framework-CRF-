"""
KC-ZC205-03a basis-independence check.

Two separate questions bundled together, tested separately:

(A) Does the k=4 Lagrangian set L depend on the quotient-lift representative
    choice `rep`? ARGUMENT (not yet verified): span_modes(rows) closes under
    XOR with psc = {7<<pos_i}, so flipping any representative choice within
    its coset {v, v^7} is already absorbed by the psc generators -> L should
    be IDENTICAL regardless of rep, not just isomorphic. Test this directly
    with a different rep vector.

(B) Does the qualitative containment pattern found (one hub nonsplit-object
    shared by all 6 fixed contexts; 3 pairs of fixed contexts, each pairing
    with one more distinct partner object; 2 nonsplit objects entirely
    unused) survive a genuine change of local basis -- a bit-permutation
    automorphism of each carrier's 3-axis labeling (pi in S_3, preserves
    beta1 since popcount and intersection are permutation-invariant)?
    Apply pi to BOTH the k=4 construction and the ZC203 census consistently,
    recompute everything, and compare the multiset of group sizes.

KILL CONDITIONS (pre-registered):
KB1: if (A) is false (L changes with rep), the whole prior result is
     rep-dependent and must be flagged Candidate/gauge-dependent, full stop.
KB2: if (B)'s group-size multiset {6,2,2,2,0,0} does NOT reproduce under a
     nontrivial pi, the "hub + 3 pairs + 2 unused" structure is a labeling
     artifact, not geometry, and must be reported as such.
"""
from itertools import combinations, permutations

# ---------- (A): rep-dependence of the k=4 Lagrangian construction ----------
def build_fixed6(rep):
    K=4
    def parts(v): return [(v>>(3*(K-1-i)))&7 for i in range(K)]
    def b1f(a,b): return (bin(a).count('1')*bin(b).count('1')-bin(a&b).count('1'))%2
    def beta(u,v):
        pu,pv=parts(u),parts(v)
        return sum(b1f(pu[i],pv[i]) for i in range(K))%2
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
    fixed6 = [L for L in set162 if all(permute_context(L,perm)==L for perm in S4)]
    return set162, fixed6

rep_orig = [0,1,2,4]
rep_alt1 = [7,6,5,3]   # ALL representatives flipped (should be a true no-op per closure argument)
rep_alt2 = [7,1,2,4]   # ONE representative flipped (should also be a no-op per closure argument)

set162_o, fixed6_o = build_fixed6(rep_orig)
set162_a1, fixed6_a1 = build_fixed6(rep_alt1)
set162_a2, fixed6_a2 = build_fixed6(rep_alt2)

print("=== (A) rep-dependence of L ===")
print(f"rep_orig 162-set == rep_alt1 162-set (all-flipped): {set(set162_o)==set(set162_a1)}")
print(f"rep_orig 162-set == rep_alt2 162-set (one-flipped): {set(set162_o)==set(set162_a2)}")
print(f"rep_orig fixed6  == rep_alt1 fixed6 : {set(fixed6_o)==set(fixed6_a1)}")
print(f"rep_orig fixed6  == rep_alt2 fixed6 : {set(fixed6_o)==set(fixed6_a2)}")

print()
print("=== (B) local-axis bit-permutation basis check ===")
from itertools import combinations, permutations as perms

def bitperm3(x, sigma):
    # sigma: tuple, bit i of output comes from bit sigma[i] of input (both 0,1,2 positions)
    out=0
    for i in range(3):
        if (x>>sigma[i])&1: out|=(1<<i)
    return out

def build_nonsplit6(phi_blade):
    # phi_blade: function int(0..7) -> int(0..7), applied as relabeling to raw blade values
    def beta1p(a,b):
        a2,b2 = phi_blade(a), phi_blade(b)
        return (bin(a2).count('1')*bin(b2).count('1')-bin(a2&b2).count('1'))%2
    D=6; M=1<<D
    def split63(v): return (v>>3, v&7)
    def beta_pair(u,v):
        ua,ub=split63(u); va,vb=split63(v)
        return (beta1p(ua,va)+beta1p(ub,vb))%2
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
        if 0 in S and all(beta1p(x,y)==0 for x in S for y in S) and all((x^y) in S for x in S for y in S):
            Tsingle.append(frozenset(S))
    splitsets=set()
    for T1 in Tsingle:
        for T2 in Tsingle:
            splitsets.add(frozenset((a<<3)|b for a in T1 for b in T2))
    nonsplit6=[S for S in pair_mx if S not in splitsets]
    return nonsplit6

def build_fixed6_phi(phi_blade):
    K=4
    def parts(v): return [phi_blade((v>>(3*(K-1-i)))&7) for i in range(K)]
    def beta1p(a,b): return (bin(a).count('1')*bin(b).count('1')-bin(a&b).count('1'))%2
    def beta(u,v):
        pu,pv=parts(u),parts(v)
        return sum(beta1p(pu[i],pv[i]) for i in range(K))%2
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
        p=parts0(v); newp=[0]*K
        for i in range(K): newp[perm[i]]=p[i]
        out=0
        for i in range(K): out|=newp[i]<<(3*(K-1-i))
        return out
    def parts0(v): return [(v>>(3*(K-1-i)))&7 for i in range(K)]  # raw, for S4 relabel (independent of phi)
    def permute_context(L,perm): return frozenset(permute_mode(v,perm) for v in L)
    S4=list(perms(range(K)))
    fixed6 = [L for L in set162 if all(permute_context(L,perm)==L for perm in S4)]
    return set162, fixed6, parts

def containment_pattern(nonsplit6, set162, fixed6, K, parts):
    pairs=list(combinations(range(K),2))
    results=[]
    for nsidx in range(len(nonsplit6)):
        target=nonsplit6[nsidx]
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

id_phi = lambda x: x
sigma = (1,2,0)  # nontrivial cyclic bit-permutation of the 3 local axes
phi_perm = lambda x: bitperm3(x, sigma)

print("--- baseline (phi = identity), sanity re-check ---")
ns0 = build_nonsplit6(id_phi)
set162_0, fixed6_0, parts0f = build_fixed6_phi(id_phi)
print(f"  |nonsplit6|={len(ns0)}  |162-set|={len(set162_0)}  |fixed6|={len(fixed6_0)}")
pat0 = containment_pattern(ns0, set162_0, fixed6_0, 4, parts0f)
print(f"  containment counts per nonsplit-object: {sorted(pat0, reverse=True)}")

print("\n--- CONSISTENT relabel: phi applied to BOTH k=4 and ZC203 sides ---")
nsC = build_nonsplit6(phi_perm)
set162_C, fixed6_C, partsC = build_fixed6_phi(phi_perm)
print(f"  |nonsplit6|={len(nsC)}  |162-set|={len(set162_C)}  |fixed6|={len(fixed6_C)}")
patC = containment_pattern(nsC, set162_C, fixed6_C, 4, partsC)
print(f"  containment counts per nonsplit-object: {sorted(patC, reverse=True)}")

print("\n--- MISMATCHED relabel: phi applied to k=4 side ONLY, ZC203 stays raw ---")
nsM = build_nonsplit6(id_phi)          # ZC203 unchanged
set162_M, fixed6_M, partsM = build_fixed6_phi(phi_perm)   # k=4 relabeled
print(f"  |nonsplit6|={len(nsM)}  |162-set|={len(set162_M)}  |fixed6|={len(fixed6_M)}")
patM = containment_pattern(nsM, set162_M, fixed6_M, 4, partsM)
print(f"  containment counts per nonsplit-object: {sorted(patM, reverse=True)}")
