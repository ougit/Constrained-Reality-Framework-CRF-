"""
WHY does partner=0 exclude T2, partner=4 exclude T0, partner=5 exclude T1?
Test: does each satellite partner's OWN diagonal-pair content (as a
2-carrier object) exactly equal one of the T_i's -- and is that T_i
precisely the excluded one?
"""
from itertools import combinations
def beta1(a,b):
    return (bin(a).count('1')*bin(b).count('1')-bin(a&b).count('1'))%2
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
for T1_ in Tsingle:
    for T2_ in Tsingle:
        splitsets.add(frozenset((a<<3)|b for a in T1_ for b in T2_))
nonsplit6 = [S for S in pair_mx if S not in splitsets]

excluded_by_partner = {0:'T2', 4:'T0', 5:'T1'}
print("partner | own-diagonal-pairs equals | matches excluded T_i")
for idx in [0,4,5]:
    S = nonsplit6[idx]
    own_diag = frozenset(a for a in range(8) if ((a<<3)|a) in S)
    matched_ti = next((f"T{i}" for i,T in enumerate(Tsingle) if T==own_diag), "no exact match")
    print(f"  partner {idx}: own diagonal = {sorted(own_diag)} = {matched_ti}  "
          f"| predicted-excluded = {excluded_by_partner[idx]}  "
          f"| MATCH: {matched_ti==excluded_by_partner[idx]}")
