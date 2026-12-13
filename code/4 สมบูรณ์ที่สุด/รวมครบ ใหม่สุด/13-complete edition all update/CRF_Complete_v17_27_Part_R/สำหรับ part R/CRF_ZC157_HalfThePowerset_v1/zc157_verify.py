from math import gcd, comb
from itertools import combinations

def dist0(x,m):
    x%=m; return min(x,m-x)
def face_vec(m):
    return [1]+[2]*((m-1)//2) if m%2 else [1]+[2]*((m-2)//2)+[1]
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def btop(n): return [comb(n,k) for k in range(n)]

# 1) closure law
cl=[t for t in range(1,61) if t%3==0 and t%5==0]
print("closures t in [1,60]:", cl)

# 2) ladder
counts={}; traj=[]
for t in range(15):
    m=dist0(t,3)+dist0(t,5); counts[m]=counts.get(m,0)+1; traj.append(m)
print("counts:", dict(sorted(counts.items())), "sum:", sum(counts.values()))
print("trajectory:", traj)

# 3) generating identity
lhs=pmul(face_vec(3),face_vec(5)); rhs=btop(4)
print("conv:", lhs, "(1+x)^4-x^4:", rhs, "equal:", lhs==rhs)

# 4) pair scan
pairs=[(p,q) for p,q in combinations(range(3,16,2),2) if gcd(p,q)==1]
hold=[]
for p,q in pairs:
    c=pmul(face_vec(p),face_vec(q)); s=(p+q)//2 if (p+q)%2==0 else None
    if s and len(c)==s and c==btop(s): hold.append((p,q))
print("odd coprime pairs 3<=p<q<=15:", len(pairs), "identity holds at:", hold)

# 5) derived-family scan n_m=2^d-d
fam=[]
for d in range(1,8):
    nm=2**d-d
    if gcd(d,nm)!=1: fam.append((d,nm,"noCRT")); continue
    c=pmul(face_vec(d),face_vec(nm)); s=d//2+nm//2+1
    fam.append((d,nm,len(c)==s and c==btop(s)))
print("family scan:", fam)

# 6) selector scan 2^(d-1)=d+1
sel=[d for d in range(1,61) if 2**(d-1)==d+1]
print("2^(d-1)=d+1 solutions d in [1,60]:", sel)

# 7) n_m - d in family
print("n_m-d in family:", [(d,2**d-d-d) for d in range(1,8)])

# 8) detached-form scan n_m=2d-1
det=[]
for d in range(1,61):
    nm=2*d-1; matter=d//2+nm//2+1
    if matter==d+1: det.append((d,nm,gcd(d,nm)==1))
print("detached n_m=2d-1 agreement:", det)

# 9) anti-weld ratios
lam=[0.1892,0.1093,0.0631,0.0364]
occ=[counts[k]/15 for k in range(4)]
print("lambda ratios:", [round(lam[i+1]/lam[i],4) for i in range(3)], "1/sqrt3=0.5774")
print("occupation:", [round(o,4) for o in occ], "ratios:", [round(occ[i+1]/occ[i],4) for i in range(3)])
print("lam4/lam1:", round(lam[3]/lam[0],4), "1/(3sqrt3)=0.1925")
