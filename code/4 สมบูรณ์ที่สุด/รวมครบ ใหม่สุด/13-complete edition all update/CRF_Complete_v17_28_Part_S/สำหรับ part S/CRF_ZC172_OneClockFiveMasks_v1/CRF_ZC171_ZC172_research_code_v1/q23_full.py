import numpy as np, sys
src=open('zc170_budget.py').read().split("if __name__")[0]
exec(src)
k=20; gains=[1.0*1.4**i for i in range(11)]; Ns=[100,200,400]
print("Q3 intercept + Q2 slope, R2-gated. theory intercept=1.000\n")
print(f"{'budget':>7} | " + " ".join(f"N={n} (R2)   " for n in Ns) + " | slope[R2>.9]")
print('-'*72)
for budget in (300,900,1800):
    ints=[]; kcs=[]; r2s=[]
    for N in Ns:
        f=fit_Kc(N,k,gains,budget)
        if f: ints.append(f['intercept']); kcs.append(f['Kc']); r2s.append(f['R2'])
        else: ints.append(np.nan); kcs.append(np.nan); r2s.append(0)
    # slope only over N whose fit is valid
    Kv=np.array(kcs); Nv=np.array(Ns,float); R=np.array(r2s)
    good=(R>0.9)&~np.isnan(Kv)
    slope=float(np.polyfit(np.log(Nv[good]),np.log(Kv[good]),1)[0]) if good.sum()>=2 else np.nan
    cells=" ".join(f"{ints[i]:.3f}({r2s[i]:.2f})" for i in range(len(Ns)))
    ss=f"{slope:+.3f}" if not np.isnan(slope) else f"n/a({good.sum()}pt)"
    print(f"{budget:>7} | {cells} | {ss}"); sys.stdout.flush()
print("\nintercept -> 1.0 with budget = under-convergence artefact (like 0.473)")
print("slope 'n/a' at long budget = Kuramoto fit invalid (no transition to fit)")
print("  -> the fit BREAKING is itself the evidence there is no threshold")
