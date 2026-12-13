import numpy as np
# ZC128.6 number-lock (PWA-14). delta-constants only; verify the exact quantities the paper claims.
phi=(1+np.sqrt(5))/2; sphi=np.sqrt(phi); n=8; Kst=0.117503; eps=0.00755
sigPsi2=(eps*(n+2)/np.sqrt(2*n+3))**2
Tavg=2*n*Kst/((n-1)*eps); nu_eq=sphi/(n*Tavg); rstar=0.997
theta=Kst*sphi; F1=sigPsi2/(1-(n+1)/(n+2)); br=Kst*(1-rstar**2)/2

# (1) OA collective divergence closed form  D_coll = -ln(1-r^2)
th=np.linspace(-np.pi,np.pi,800001); 
def fOA(x,r): return (1/(2*np.pi))*(1-r**2)/(1-2*r*np.cos(x)+r**2)
checks=[]
for r in [0.2,0.5,0.8,0.95,0.997]:
    f=fOA(th,r); Dnum=np.trapezoid(f*np.log(2*np.pi*f),th); Dcf=-np.log(1-r**2)
    m1=np.trapezoid(f*(1-np.cos(th)),th); tail=fOA(np.pi,r)*2*np.pi
    checks.append((r,Dnum,Dcf,m1,1-r,tail,(1-r)/(1+r)))
print("THM-ZC128.6-01 OA closed forms (numeric vs closed):")
print(" r      Dcoll_num  -ln(1-r2)   <1-cos>   (1-r)    2pi*f(pi)  (1-r)/(1+r)")
for c in checks: print(f"{c[0]:5.3f}  {c[1]:9.5f}  {c[2]:9.5f}   {c[3]:.5f}  {c[4]:.5f}   {c[5]:.5f}    {c[6]:.5f}")
maxerrD=max(abs(c[1]-c[2]) for c in checks); maxerrM=max(abs(c[3]-c[4]) for c in checks)
maxerrT=max(abs(c[5]-c[6]) for c in checks)
print(f"max|Dnum-closed|={maxerrD:.2e}  max|<1-cos>-(1-r)|={maxerrM:.2e}  max|tail-closed|={maxerrT:.2e}")

# (2) firing-rate endpoints + forced injection variance + scar value
nu_early=nu_eq/(1-rstar**2)
sig_step2=Kst*(1-rstar**2)/(2*nu_eq)            # forced by Gamma_branch = sig_step2 * nu_run
lam_full=nu_early*Tavg; fII_full=1-np.exp(-lam_full)
lam_eq=nu_eq*Tavg                                # = sqrt(phi)/n
print("\nNumber-lock:")
print(f"  sqrt(phi)={sphi:.6f}  K*={Kst}  eps0={eps}  sigPsi^2={sigPsi2:.6e}")
print(f"  T_avg={Tavg:.4f}  nu_eq={nu_eq:.6f}/sw  tau_fire={1/nu_eq:.2f}  theta=K*sqrt(phi)={theta:.6f}")
print(f"  F1={F1:.6f}  branch(r*)=K*(1-r*^2)/2={br:.6e}  1-r*^2={1-rstar**2:.6f}")
print(f"  nu_run(r->0)=nu_eq/(1-r*^2)={nu_early:.6f}/sw   (scar value 1-p=0.1 -> ratio {nu_early/0.1:.2f}x)")
print(f"  lambda_full={lam_full:.3f} -> f_II,full=1-e^-lam={fII_full:.6f} (full activity check)")
print(f"  lambda_eq=nu_eq*T_avg={lam_eq:.6f}  vs sqrt(phi)/n={sphi/n:.6f}  (match {np.isclose(lam_eq,sphi/n)})")
print(f"  sigma_step^2 (forced by branch-match)={sig_step2:.6f}")
print(f"  D_coll(r*)=-ln(1-r*^2)={-np.log(1-rstar**2):.5f}  (log-accumulation gift)")
