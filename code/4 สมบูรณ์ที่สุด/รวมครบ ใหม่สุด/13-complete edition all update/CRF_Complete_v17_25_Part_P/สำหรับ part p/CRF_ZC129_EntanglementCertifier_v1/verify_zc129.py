import numpy as np

# ============ ZC129 machine verification (5 checks) ============
def ptB(rho):
    r=rho.reshape(2,2,2,2).copy(); return r.transpose(0,3,2,1).reshape(4,4)
def negativity(rho):
    ev=np.linalg.eigvalsh(ptB(rho)); return sum(abs(e) for e in ev if e<0)
def coh_l1(rho):
    n=rho.shape[0]; return sum(abs(rho[i,j]) for i in range(n) for j in range(n) if i!=j)
def trA(rho):
    r=rho.reshape(2,2,2,2); return np.einsum('ijil->jl',r)
def trB(rho):
    r=rho.reshape(2,2,2,2); return np.einsum('ijkj->ik',r)
def residual(rho):
    return coh_l1(rho)-coh_l1(np.kron(trA(rho),trB(rho)))
def r_jk(rho,j,k):
    pj,pk=np.real(rho[j,j]),np.real(rho[k,k]); return abs(rho[j,k])/np.sqrt(pj*pk) if pj*pk>0 else float('nan')
def state(v):
    v=np.asarray(v,dtype=complex); v/=np.linalg.norm(v); return np.outer(v,v.conj())

results=[]

# CHECK 1: D_KL-identical pair separated by r_jk
sing=state([0,1,-1,0]); clas=np.diag([0,.5,.5,0]).astype(complex)
c1 = abs(r_jk(sing,1,2)-1.0)<1e-9 and abs(r_jk(clas,1,2)-0.0)<1e-9
results.append(("C1: r_jk separates singlet(1)/classical(0) at identical distribution", c1))

# CHECK 2: r_jk necessary-not-sufficient (|++> separable but r=1)
pp=state([1,1,1,1])
c2 = abs(r_jk(pp,1,2)-1.0)<1e-9 and negativity(pp)<1e-9
results.append(("C2: |++> has r_jk=1 yet negativity=0 (r insufficient for entanglement)", c2))

# CHECK 3: cross-cut residual fixes the pure case (|++>=0, singlet=1)
c3 = abs(residual(pp))<1e-9 and abs(residual(sing)-1.0)<1e-9
results.append(("C3: cross-cut residual =0 for |++>, =1 for singlet (pure-state certifier)", c3))

# CHECK 4: residual tracks entanglement on ALL pure states tested
pures = {'singlet':[0,1,-1,0],'phi+':[1,0,0,1],'|00>':[1,0,0,0],
         '|++>':[1,1,1,1],'partial':[np.cos(.3),0,0,np.sin(.3)]}
ok=True
for nm,v in pures.items():
    rho=state(v); ent=negativity(rho)>1e-9; res=residual(rho)>1e-9
    if ent!=res: ok=False
results.append(("C4: residual>0 <=> entangled, for every PURE state tested", ok))

# CHECK 5: residual FAILS on Werner mixed states (the falsification signature)
# Werner p|sing><sing|+(1-p)I/4 : entangled iff p>1/3. residual>0 for all p>0.
I4=np.eye(4)/4
miss=[]
for p in [0.2,0.3,1/3]:
    rho=p*sing+(1-p)*I4
    ent=negativity(rho)>1e-9            # False below threshold
    res=residual(rho)>1e-9             # True (coherence persists)
    if (res and not ent): miss.append(round(p,3))
c5 = miss==[0.2,0.3,round(1/3,3)]      # residual mislabels exactly the sub-threshold band
results.append((f"C5: residual mislabels sub-threshold Werner p in {miss} (Werner wall p=1/3)", c5))

print("="*72)
for desc,ok in results:
    print(("PASS" if ok else "FAIL")+" | "+desc)
print("="*72)
print(f"TOTAL: {sum(ok for _,ok in results)}/5 passed")

# Numbers for the paper body
print("\n--- numbers for paper ---")
for nm,v in pures.items():
    rho=state(v)
    print(f"{nm:10s} r_jk(01,10)={r_jk(rho,1,2):.3f}  residual={residual(rho):.3f}  neg={negativity(rho):.4f}")
print("Werner threshold p* = 1/3 = %.4f" % (1/3))
for p in [0.2,1/3,0.4,1.0]:
    rho=p*sing+(1-p)*I4
    print(f"  p={p:.3f}: neg={negativity(rho):.4f}  residual={residual(rho):.3f}")
