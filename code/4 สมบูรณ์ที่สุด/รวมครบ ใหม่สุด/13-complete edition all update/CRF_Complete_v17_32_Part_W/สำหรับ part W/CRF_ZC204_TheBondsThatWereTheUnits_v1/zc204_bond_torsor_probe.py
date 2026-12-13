"""
GAP-ZC135-adv: the element map between the 8 cross-face bonds of T_6=21 and the
8 units of Z15.  ZC139 proved the COUNTS agree ((p-1)(q-1)=phi(pq)).
Question: is there a map, and do we find it?

PRE-COMMITTED KILLS (read once):
KB1  candidate map  bond {a,b} (p|a, q|b)  ->  a+b mod N.
     If a+b is ever a NON-unit, or the map is not a bijection onto the units,
     the candidate is REFUSED.
KB2  equivariance: for u in (Z/N)*, u.{a,b} = {ua,ub} must map to u(a+b).
     If not, 'torsor' is REFUSED and only a bare bijection survives.
KB3  freeness: if any u != 1 fixes a bond, the action is not simply transitive
     -> torsor REFUSED.
KB4  canonicity: count how many equivariant bijections exist. Report the
     residual freedom honestly; do NOT call the map canonical if >1.
KB5  generality: must hold for N=pq across several prime pairs, not just 15.
Exact integers. No RNG.
"""
from math import gcd
from itertools import product

def bonds_and_units(p,q):
    N=p*q
    U=[a for a in range(N) if gcd(a,N)==1]
    mp=[a for a in range(1,N) if a%p==0 and a%q!=0]   # multiples of p
    mq=[b for b in range(1,N) if b%q==0 and b%p!=0]   # multiples of q
    return N,U,mp,mq

print("=== the structure ZC139 decomposed (T-canonical p=3,q=5) ===")
N,U,mp,mq=bonds_and_units(3,5)
print(f"  multiples of 3 : {mp}  ({len(mp)} = q-1)")
print(f"  multiples of 5 : {mq}  ({len(mq)} = p-1)")
print(f"  cross-face bonds = {len(mp)}x{len(mq)} = {len(mp)*len(mq)} ; units = {len(U)}")

print("\n=== KB1: the candidate map  bond -> a+b ===")
img={}
for a,b in product(mp,mq):
    s=(a+b)%N
    img[(a,b)]=s
allunit=all(gcd(s,N)==1 for s in img.values())
bij=sorted(img.values())==sorted(U)
print(f"  every image a+b is a unit : {allunit}")
print(f"  bijection onto the units  : {bij}")
for (a,b),s in sorted(img.items()):
    print(f"    {{{a:>2},{b:>2}}} -> {a}+{b} = {s:>2}   (mod3={s%3}, mod5={s%5})")
print(f"  KB1 fires (map refused): {not (allunit and bij)}")

print("\n=== KB2/KB3: is it (Z/N)*-equivariant, and is the action free? ===")
def act(u,ab):
    a,b=ab; return ((u*a)%N,(u*b)%N)
equiv=all(img[act(u,ab)]==(u*img[ab])%N for u in U for ab in img)
print(f"  equivariant  u.{{a,b}} -> u(a+b) : {equiv}")
fixers={u for u in U if u!=1 and any(act(u,ab)==ab for ab in img)}
print(f"  non-identity units fixing some bond: {fixers if fixers else 'none'}")
print(f"  action is free and transitive (|bonds|=|group|={len(U)}): {not fixers}")
print(f"  KB2/KB3 fire: {not equiv or bool(fixers)}")

print("\n=== KB4: how canonical? count equivariant bijections ===")
cands=[]
for u0 in U:
    m={ab:(u0*img[ab])%N for ab in img}
    if sorted(m.values())==sorted(U) and all(m[act(u,ab)]==(u*m[ab])%N for u in U for ab in img):
        cands.append(u0)
print(f"  equivariant bijections: {len(cands)} (one per base-point choice)")
diff={}
ok_diff=all(gcd((a-b)%N,N)==1 for a,b in img)
print(f"  is the difference a-b also a unit for every bond? {ok_diff}")
print(f"  => at least two RING-GIVEN maps (+ and -); the torsor has no")
print(f"     distinguished base point. Structure canonical; labelling is not.")

print("\n=== KB5: generality across N=pq ===")
for (p,q) in [(3,5),(3,7),(5,7),(3,11),(5,11),(7,11),(11,13)]:
    N2,U2,mp2,mq2=bonds_and_units(p,q)
    im={}
    good=True
    for a,b in product(mp2,mq2):
        s=(a+b)%N2
        if gcd(s,N2)!=1: good=False
        im[(a,b)]=s
    bij2=sorted(im.values())==sorted(U2)
    eq2=all(im[((u*a)%N2,(u*b)%N2)]==(u*im[(a,b)])%N2 for u in U2 for (a,b) in im)
    print(f"  p={p:>2} q={q:>2} N={N2:>3}: bonds {len(mp2)}x{len(mq2)}={len(im):>3} "
          f"phi={len(U2):>3} | units-valued {good} | bijection {bij2} | equivariant {eq2}")
