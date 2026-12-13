import sys; sys.path.insert(0,'/tmp')
import warnings; warnings.filterwarnings('ignore')
from CRF_Hybrid_V21_4_chargetracker import CRFHybridV21_4
import numpy as np, json, time
seed=int(sys.argv[1]); SW=int(sys.argv[2]); Nn=int(sys.argv[3])
t0=time.time()
sim=CRFHybridV21_4(N=Nn,seed=seed,policy=None,record_full_trajectory=False)
for sw in range(SW): sim.sweep(sw)
N=sim.N; nsw=sim.sweep_counter+1
phases=['Pre','NearCrit','Mature']
pf={p:np.zeros(N) for p in phases}; allf=np.zeros(N); act={}
for ev in sim.event_log:
    i=ev['node']; p=ev['mat_name']; allf[i]+=1
    if p in pf: pf[p][i]+=1
    act[ev['act_name']]=act.get(ev['act_name'],0)+1
def st(arr):
    a=arr[arr>0]
    return None if a.size<2 else dict(nodes=int(a.size),mean=round(float(a.mean()),3),
        cv=round(float(a.std()/a.mean()),4),poisson=round(float(1/np.sqrt(a.mean())),4))
out=dict(seed=seed,N=N,nsw=nsw,total_fires=int(allf.sum()),runtime=round(time.time()-t0,1),
    rate_by_phase={p:st(pf[p]) for p in phases},
    unsplit_cv=round(float((allf/nsw).std()/(allf/nsw).mean()),4),
    act_dist=act,Q3=int(sim.Q3.sum()%3),Q5=int(sim.Q5.sum()%5),B_max=int(sim.B.max()))
open('/tmp/big_s%d.json'%seed,'w').write(json.dumps(out,indent=2))
