#!/usr/bin/env python3
"""Last suspect for the N-drift: back-reaction (Phi reshapes the graph that
reshapes Phi). Sever it: freeze the neighbour list at sweep 100. Measure the
decay RATE of (1-r) directly (log-linear fit) -- not the corr statistic that
was malformed last round (PM-171-04).
CONFIRM: |rate change| > 15% at every N AND the change grows with N.
KILL: change < 15% or no N-growth -> drift stays an honest open GAP.
Same seed pairs free/severed for direct comparison."""
import numpy as np, sys
EPS=1e-8; LN2=np.log(2); I_EFF=0.7007
EPS0=abs(I_EFF-LN2); D0=0.9403; KAPPA=0.15

def traj(N,k,gain,seed,budget,freeze_at=None):
    rng=np.random.default_rng(seed); dim=8
    P=rng.random((N,dim)); P/=P.sum(axis=1,keepdims=True)
    Phi=rng.random(N)*2*np.pi; lt=np.zeros(N); rows=np.arange(N)[:,None]
    frozen=None; rt=[]
    for s in range(budget):
        lP=np.log(P+EPS); H=(P*lP).sum(axis=1)
        KL=np.maximum(H[:,None]-P@lP.T,0); np.fill_diagonal(KL,0)
        if freeze_at is not None and s>=freeze_at:
            if frozen is None:
                Ki=KL.copy(); np.fill_diagonal(Ki,np.inf)
                frozen=np.argpartition(Ki,k,axis=1)[:,:k]
            idx=frozen
        else:
            Ki=KL.copy(); np.fill_diagonal(Ki,np.inf)
            idx=np.argpartition(Ki,k,axis=1)[:,:k]
        Knb=KL[rows,idx]
        rt.append(float(abs(np.mean(np.exp(1j*Phi)))))
        Phi=(Phi+gain*0.05*np.mean(Knb*np.sin(Phi[idx]-Phi[:,None]),axis=1))%(2*np.pi)
        P+=EPS0*rng.normal(size=(N,dim)); P=np.maximum(P,EPS); P/=P.sum(axis=1,keepdims=True)
        mass=1.0+lt*KAPPA; klm=Knb.mean(axis=1)
        tn=np.mean(Knb*np.sqrt(mass[idx]),axis=1)
        fire=tn>(1-np.exp(-klm/D0))*np.sqrt(mass)
        if fire.any():
            tgt=P[idx[fire]].mean(axis=1)
            P[fire]=np.maximum(np.array([rng.dirichlet(a) for a in (tgt+EPS0)/EPS0]),EPS)
            lt[fire]+=1
    return np.array(rt)

def rate(rt, lo=120):
    """decay rate of (1-r), log-linear, from after the freeze point to r=0.95"""
    hi=int(np.argmax(rt>0.95)) if (rt>0.95).any() else len(rt)-1
    if hi-lo<60: hi=len(rt)-1
    t=np.arange(lo,hi); y=np.log(np.maximum(1-rt[lo:hi],1e-9))
    return -float(np.polyfit(t,y,1)[0])

print("sever the back-reaction: freeze graph at sweep 100. gain=16, 2 seeds\n")
print(f"{'N':>4} {'seed':>5} | {'rate free':>10} {'rate severed':>12} | {'change':>8}")
print('-'*52)
BUD=700
byN={}
for N in (100,200,400):
    for sd in (12345,999):
        rf=traj(N,20,16,sd,BUD)
        rs=traj(N,20,16,sd,BUD,freeze_at=100)
        a,b=rate(rf),rate(rs)
        d=(b-a)/a
        byN.setdefault(N,[]).append(d)
        print(f"{N:>4} {sd:>5} | {a:>10.5f} {b:>12.5f} | {d*100:>+7.1f}%")
        sys.stdout.flush()

print("\nmean |rate change| by N:")
ms=[]
for N in sorted(byN):
    m=np.mean(byN[N]); am=np.mean(np.abs(byN[N]))
    ms.append((N,m,am))
    print(f"  N={N}: mean {m*100:+.1f}%   |mean| {am*100:.1f}%   (signs: {['+' if x>0 else '-' for x in byN[N]]})")
big=all(am>0.15 for _,_,am in ms)
grow=ms[-1][2]>ms[0][2]*1.3
consistent=all(np.sign(byN[N][0])==np.sign(byN[N][1]) for N in byN)
print()
if big and grow and consistent:
    print(">>> CONFIRM-BACKREACTION: severing changes the rate everywhere, the")
    print("    effect GROWS with N, signs consistent. Phi reshapes the graph that")
    print("    reshapes Phi -- and the room it has grows with N. The drift has a")
    print("    mechanism.")
elif not big or not consistent:
    print(">>> KILL: severing does not move the rate materially/consistently.")
    print("    Back-reaction is not the drift's cause. The N-drift stays an")
    print("    honest open GAP -- registered, unexplained, for the next visit.")
else:
    print(">>> AMBIGUOUS: effect present but no clear N-growth. Report only.")
