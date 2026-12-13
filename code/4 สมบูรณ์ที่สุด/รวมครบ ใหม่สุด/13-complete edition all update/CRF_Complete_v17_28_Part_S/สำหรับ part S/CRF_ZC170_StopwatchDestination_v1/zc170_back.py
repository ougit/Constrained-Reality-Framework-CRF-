#!/usr/bin/env python3
"""
zc170_back.py -- the back-reaction. Does Phi act on the graph that acts on Phi?

THE QUESTION (author's intuition, and it exposes a hole in six rounds of my
own probing): I have been measuring lambda_2 of the D_KL graph and using it to
predict Phi. That treats the graph as a fixed stage on which Phi dances. But
the graph is recomputed every sweep from P; P is reset at every R-event; and
R-events fire on tension built from D_KL. If Phi feeds back into P -- through
the firing, through the interference -- then the two act on EACH OTHER, and a
one-way calculation is wrong by construction.

That would explain, in one stroke, every anomaly left standing:
  - c/(K*lam2) grows with N (1.24 -> 1.67 -> 2.02): the back-reaction has more
    room to act in a bigger system.
  - the decay is FASTER than mean-field: order in Phi tightens the graph,
    which speeds the ordering of Phi -- a positive feedback the one-way form
    cannot contain.
  - 2.046 shrinks with N while the mean-field journey integral grows.

PRE-COMMITTED (PWA-19), before any output:
  CONFIRM-BACKREACTION : lambda_2 correlates with r ALONG the trajectory
                         (|corr| > 0.5), AND severing the feedback (freeze the
                         graph after it forms, so Phi cannot reshape it)
                         changes the decay rate materially (>15%)
                         -> the graph and the phase field are coupled BOTH
                            ways; my one-way calculation was wrong; this is
                            the missing structure.
  KILL                 : lambda_2 does not track r, AND severing the feedback
                         leaves the rate unchanged
                         -> the graph really is a passive stage; the excess is
                            something else and the intuition is empty here.

Severing test: at sweep 100 (after the graph has formed), freeze the
neighbour list. Phi keeps evolving, P keeps evolving, but Phi can no longer
reshape WHO couples to WHOM. If back-reaction is real, the rate must drop.
"""
import numpy as np
EPS=1e-8; LN2=np.log(2); I_EFF=0.7007
EPS0=abs(I_EFF-LN2); D0=0.9403; KAPPA=0.15

def traj(N,k,gain,seed,budget,freeze_at=None):
    rng=np.random.default_rng(seed); dim=8
    P=rng.random((N,dim)); P/=P.sum(axis=1,keepdims=True)
    Phi=rng.random(N)*2*np.pi; lt=np.zeros(N)
    rows=np.arange(N)[:,None]
    rt=[]; lam_t=[]; frozen=None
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
        if s%10==0:
            W=np.zeros((N,N)); W[rows,idx]=Knb; W=0.5*(W+W.T)
            deg=W.sum(axis=1); dm=np.where(deg>0,1/np.sqrt(deg),0)
            L=np.eye(N)-(dm[:,None]*W*dm[None,:])
            lam_t.append((s,float(np.sort(np.linalg.eigvalsh(L))[1])))
        rt.append(float(abs(np.mean(np.exp(1j*Phi)))))
        Phi=(Phi+gain*0.05*np.mean(Knb*np.sin(Phi[idx]-Phi[:,None]),axis=1))%(2*np.pi)
        P+=EPS0*rng.normal(size=(N,dim)); P=np.maximum(P,EPS)
        P/=P.sum(axis=1,keepdims=True)
        mass=1.0+lt*KAPPA; klm=Knb.mean(axis=1)
        tn=np.mean(Knb*np.sqrt(mass[idx]),axis=1)
        fire=tn>(1-np.exp(-klm/D0))*np.sqrt(mass)
        if fire.any():
            tgt=P[idx[fire]].mean(axis=1)
            P[fire]=np.maximum(np.array([rng.dirichlet(a) for a in (tgt+EPS0)/EPS0]),EPS)
            lt[fire]+=1
    return np.array(rt), lam_t

def rate(rt,lo=20):
    hi=int(np.argmax(rt>0.95)) if (rt>0.95).any() else len(rt)-1
    if hi-lo<40: hi=len(rt)-1
    t=np.arange(lo,hi); y=np.log(np.maximum(1-rt[lo:hi],1e-9))
    return -float(np.polyfit(t,y,1)[0])

k=20; B=600
print("TEST 1 -- does lambda_2 track r ALONG the trajectory?\n")
print(f"{'N':>5} {'g':>3} | {'corr(r, lam2)':>14} | {'lam2 start':>11} {'lam2 @r=0.9':>12}")
print('-'*54)
c1=[]
for N,g in [(100,16),(200,16),(400,16),(200,24)]:
    rt,lam=traj(N,k,g,12345,B)
    ss=np.array([s for s,_ in lam]); lv=np.array([v for _,v in lam])
    rv=rt[ss]
    cor=float(np.corrcoef(rv,lv)[0,1])
    hit=np.argmax(rt>0.90) if (rt>0.90).any() else B-1
    l_at=lv[np.argmin(abs(ss-hit))]
    c1.append(cor)
    print(f"{N:>5} {g:>3} | {cor:>14.3f} | {lv[0]:>11.4f} {l_at:>12.4f}")

print("\nTEST 2 -- sever the feedback: freeze the neighbour list at sweep 100.")
print("          (Phi still evolves, P still evolves -- but Phi can no longer")
print("           reshape WHO couples to WHOM.)\n")
print(f"{'N':>5} {'g':>3} | {'rate free':>10} {'rate severed':>13} | {'change':>8}")
print('-'*50)
ch=[]
for N,g in [(100,16),(200,16),(400,16),(200,24)]:
    rf,_=traj(N,k,g,12345,B)
    rs,_=traj(N,k,g,12345,B,freeze_at=100)
    a,b=rate(rf),rate(rs)
    d=(b-a)/a
    ch.append(d)
    print(f"{N:>5} {g:>3} | {a:>10.5f} {b:>13.5f} | {d*100:>+7.1f}%")

C=np.array(c1); D=np.array(ch)
print()
print(f"  mean |corr(r, lam2)|      = {np.abs(C).mean():.3f}")
print(f"  mean |rate change| on sever = {np.abs(D).mean()*100:.1f}%")
print()
if np.abs(C).mean()>0.5 and np.abs(D).mean()>0.15:
    print(">>> CONFIRM-BACKREACTION: the graph is not a stage. Phi reshapes the")
    print("    graph that reshapes Phi. Every one-way calculation in ZC169/170")
    print("    was structurally incomplete.")
else:
    print(">>> KILL: the graph is a passive stage here. The excess is elsewhere.")
