import numpy as np
# ============================================================
# ZC128.7 (corrected frame): firing/re-randomisation rate from ZC125's
#   Pr(sync) ∝ e^(-alpha D_KL).  NO Kuramoto/Rice (that was the killed PRED-ZC122-01).
# Firing = non-sync (re-randomise): nu_run ∝ <1 - Pr(sync)> = <1 - e^(-alpha D_KL)>.
# D_KL ∝ (1-cos theta) leading order (matches OA mean <1-cos>=(1-r), ZC128.6).
# Question: shape of nu_run(r) near operating point r* — is it (1-r), (1-r^2), or steeper?
# Robust claim (analytic): near r* the distribution concentrates, alpha<D_KL> -> 0,
#   so <1-e^(-aD)> ≈ a<D> = a*kappa*(1-r) -> nu_run ∝ (1-r) for ANY finite alpha, any scale.
# Verify numerically + locate where linear regime breaks.
# ============================================================
phi=(1+np.sqrt(5))/2; sphi=np.sqrt(phi); n=8; Kst=0.117503; rstar=0.997
th=np.linspace(-np.pi,np.pi,800001)
def fOA(x,r): return (1/(2*np.pi))*(1-x*0)*(1-r**2)/(1-2*r*np.cos(x)+r**2)
def nonsync(r,alpha,kappa):
    f=fOA(th,r); DKL=kappa*(1-np.cos(th))
    return np.trapezoid(f*(1-np.exp(-alpha*DKL)),th)   # <1 - e^{-a D}>
rs=np.array([0.05,0.2,0.4,0.6,0.8,0.9,0.95,0.97,0.99,0.997])

print("Verify: <1-e^{-a D_KL}> vs (1-r), normalised at r* ; D_KL=kappa*(1-cos), a*kappa varied")
for ak in [0.5,2.0,8.0]:   # a*kappa effective strength
    vals=np.array([nonsync(r,ak,1.0) for r in rs])
    ratio=(vals/(1-rs))/(vals[-1]/(1-rstar))     # ratio to (1-r) shape, =1 if ∝(1-r)
    ratio2=(vals/(1-rs**2))/(vals[-1]/(1-rstar**2)) # ratio to (1-r^2) shape
    print(f"\n a*kappa={ak}:")
    print("  r      <1-e^-aD>   /(1-r)shape   /(1-r^2)shape")
    for i,r in enumerate(rs):
        print(f"  {r:5.3f}   {vals[i]:.5f}    {ratio[i]:.4f}        {ratio2[i]:.4f}")

# The decisive near-r* check: implied sigma_step^2(r) = Gamma_branch / nu_run
print("\n=== implied sigma_step^2(r) under injection identity, near r* (a*kappa=2) ===")
ak=2.0; vals=np.array([nonsync(r,ak,1.0) for r in rs]); nurun=vals
sig=(Kst*(1-rs**2)/2)/nurun
print(" r       sig/sig(r*)   (1+r)/(1+r*)   |near r*: does sig ∝ (1+r)?|")
for i,r in enumerate(rs):
    print(f"  {r:5.3f}   {sig[i]/sig[-1]:.4f}        {(1+r)/(1+rstar):.4f}")
print("\nAnalytic near-r*: <1-e^-aD> -> a*kappa*(1-r), so nu_run ∝ (1-r);")
print("  branch ∝ (1-r)(1+r)  =>  sigma_step^2 ∝ (1+r)  [the (1+r) is disorder-per-event, NOT a flux]")
