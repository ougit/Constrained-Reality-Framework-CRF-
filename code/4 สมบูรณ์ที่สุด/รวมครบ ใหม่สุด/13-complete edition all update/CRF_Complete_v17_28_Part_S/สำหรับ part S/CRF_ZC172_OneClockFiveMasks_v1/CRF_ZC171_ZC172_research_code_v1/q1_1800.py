import numpy as np, sys
src=open('zc170_budget.py').read().split("if __name__")[0]
exec(src)
k=20; gains=[1.0*1.4**i for i in range(11)]; Ns=[100,200,400]
print("budget 1800 (+ spectral gap):")
Kcs=[]
for N in Ns:
    f=fit_Kc(N,k,gains,1800)
    Kcs.append(f['Kc'] if f else np.nan)
    print(f"  N={N}: Kc={f['Kc']:.5f} R2={f['R2']:.3f}" if f else f"  N={N}: --")
    sys.stdout.flush()
Kv=np.array(Kcs); Nv=np.array(Ns,float); g=~np.isnan(Kv)
slope=float(np.polyfit(np.log(Nv[g]),np.log(Kv[g]),1)[0])
print(f"  slope@1800 = {slope:+.3f}   (was +0.592@300, +0.329@900)")
print(f"\n>>> slope trajectory 300->900->1800: +0.592 -> +0.329 -> {slope:+.3f}")
if slope<0.329: print("    CONFIRM-Q2: N-growth of K_c keeps shrinking with budget. It is time, not threshold.")
print("\nspectral gap lambda_2 (for the tau derivation):")
for N in Ns:
    _,_,l2=run_once(N,k,1.0,12345,200,want_spec=True)
    print(f"  N={N}: lambda_2={l2:.5f}  (k/N={k/N:.4f})")
    sys.stdout.flush()
