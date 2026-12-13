import numpy as np, json, time
EPS=1e-8; LN2=np.log(2); EPS0=abs(0.7007-LN2); D0=0.9403; KAPPA=0.15
def tau_sync_run(N,k,gain,seed,budget,target=0.9):
    """Verbatim V21.5 count-law dynamics; returns (tau_sync, r0). Stops
    25 sweeps after first r>=target (tau already recorded) -> fast."""
    rng=np.random.default_rng(seed)
    P=rng.random((N,8)); P/=P.sum(axis=1,keepdims=True)
    Phi=rng.random(N)*2*np.pi
    r0=float(abs(np.mean(np.exp(1j*Phi))))
    lt=np.zeros(N); rows=np.arange(N)[:,None]; tau=None
    for s in range(budget):
        lP=np.log(P+EPS); H=(P*lP).sum(axis=1)
        KL=np.maximum(H[:,None]-P@lP.T,0); np.fill_diagonal(KL,0)
        Ki=KL.copy(); np.fill_diagonal(Ki,np.inf)
        idx=np.argpartition(Ki,k,axis=1)[:,:k]; Knb=KL[rows,idx]
        dPhi=Phi[idx]-Phi[:,None]; mass=1.0+KAPPA*lt
        Phi=(Phi+gain*0.05*np.mean(Knb*np.sin(dPhi),axis=1))%(2*np.pi)
        P+=EPS0*rng.normal(size=(N,8)); P=np.maximum(P,EPS); P/=P.sum(axis=1,keepdims=True)
        klm=Knb.mean(axis=1); tension=np.mean(Knb*np.sqrt(mass[idx]),axis=1)
        fire=tension>(1-np.exp(-klm/D0))*np.sqrt(mass)
        for i in np.where(fire)[0]:
            tgt=P[idx[i]].mean(axis=0); P[i]=np.maximum(rng.dirichlet((tgt+EPS0)/EPS0),EPS); lt[i]+=1
        r=abs(np.mean(np.exp(1j*Phi)))
        if tau is None and r>=target: tau=s; break   # tau recorded, stop
    return tau, r0
def y(r): return 0.5*np.log((1+r)/(1-r))
if __name__=="__main__":
    t0=time.time()
    # bridge
    ts=[];r0s=[]
    for s in range(38401,38409):
        t,r0=tau_sync_run(400,20,32,s,2500)
        if t: ts.append(t); r0s.append(r0)
    st=np.mean([2*y(0.9)-2*np.log(x) for x in r0s]); K=(1.26+st)/np.mean(ts)
    print(f"K={K:.4f} <tau>={np.mean(ts):.1f} [{time.time()-t0:.0f}s]",flush=True)
    budgets={400:2500,800:2500,1600:4000,3200:6000}
    res={}
    for gain in (8,32):
        for N in (400,800,1600,3200):
            cs=[]
            for s in range(38001+N,38001+N+8):
                t,r0=tau_sync_run(N,20,gain,s,budgets[N])
                if t: cs.append(t*K-(2*y(0.9)-2*np.log(r0)))
            if cs:
                res[f"N{N}_g{gain}"]=(float(np.mean(cs)),float(np.std(cs)),len(cs))
                print(f"N={N:4d} g={gain:2d}: a={np.mean(cs):+.3f} sd={np.std(cs):.3f} n={len(cs)} [{time.time()-t0:.0f}s]",flush=True)
    json.dump(res,open("zc172_fast_result.json","w"),indent=1)
    print("DONE",flush=True)
