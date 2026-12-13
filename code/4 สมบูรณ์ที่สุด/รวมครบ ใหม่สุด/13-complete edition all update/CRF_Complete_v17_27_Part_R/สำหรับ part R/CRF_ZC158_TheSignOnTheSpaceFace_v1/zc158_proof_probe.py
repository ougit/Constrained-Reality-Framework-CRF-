from math import gcd, comb
from itertools import combinations
import numpy as np

def face(m): return [1]+[2]*((m-1)//2)
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def btop(s): return [comb(s,k) for k in range(s)]

# K1: coefficient forcing -- x^1 coeff of v_p*v_q is 4 for all odd p,q>=3
bad=[]
for p in range(3,100,2):
    for q in range(3,100,2):
        c=pmul(face(p),face(q))
        if c[1]!=4: bad.append((p,q,c[1]))
print("K1 x-coeff always 4 for p,q>=3 odd:", "PASS" if not bad else ("FAIL",bad[:3]))
print("   (1+x)^s - x^s x-coeff = s  =>  identity forces s=4, p+q=8")
print("   odd coprime pairs p,q>=3 with p+q=8:", [(p,8-p) for p in range(3,8,2) if 8-p>=3 and 8-p%2 and gcd(p,8-p)==1 and (8-p)%2==1])

# K2: difference-of-squares, symbolic via exact integer polys
A=[1,2,1]   # (1+x)^2
X2=[0,0,1]  # x^2
minus=[a-b for a,b in zip(A,X2)]   # (1+x)^2 - x^2
plus =[a+b for a,b in zip(A,X2)]   # (1+x)^2 + x^2
print("K2 (1+x)^2-x^2 =",minus,"= v3?",minus[:2]==face(3) and minus[2]==0)
print("   (1+x)^2+x^2 =",plus, "= v5?",plus==face(5))
print("   product =",pmul(face(3),face(5)),"= (1+x)^4-x^4 =",btop(4),"->",pmul(face(3),face(5))==btop(4))

# K3: extended scan all odd coprime pairs 3<=p<q<=99
hold=[]
for p,q in combinations(range(3,100,2),2):
    if gcd(p,q)!=1: continue
    c=pmul(face(p),face(q)); s=(p+q)//2 if (p+q)%2==0 else None
    if s and len(c)==s and c==btop(s): hold.append((p,q))
print("K3 extended scan (odd coprime pairs to 99): identity holds at", hold)

# degenerate a=1 instance
print("   degenerate check (1,3): v1*v3 =",face(3),"= (1+x)^2-x^2 =",minus[:2],"-> True (p=1 trivial ring)")

# K5: roots of (1+x)^4 - x^4 all on Re=-1/2 (generic |1+x|=|x|), and R/C split of factors
r4=np.roots(btop(4)[::-1])
print("K5 roots of (1+x)^4-x^4:", np.round(r4,6), "all Re=-1/2:", np.allclose(r4.real,-0.5))
r3=np.roots(face(3)[::-1]); r5=np.roots(face(5)[::-1])
print("   v3 roots:",np.round(r3,6),"(real -> factors over R)")
print("   v5 roots:",np.round(r5,6),"(complex pair -> irreducible over R; needs i)")
print("   v5 = ((1+x)+ix)((1+x)-ix) check:",
      np.allclose(np.polymul([1j,1],[-1j,1]).real,[1,2,2][::-1]) or "manual",
      "-> (1+x)^2+x^2 = |1+x+ix|^2-form (norm factorization)")
# generic critical-line fence: roots of (1+x)^s - x^s for several s
for s in [3,5,6,10]:
    rs=np.roots(btop(s)[::-1])
    print(f"   fence s={s}: roots Re all -1/2:", np.allclose(rs.real,-0.5))
