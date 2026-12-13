import math
# ZC128.9 verify: recovery (firing feedback past budget mu0) + period bracket.
n=8; Kst=0.117503; sigPsi2=3.0e-4; p=(n+1)/(n+2); omp=1-p
phi=(1+5**0.5)/2; sphi=phi**0.5; Tavg=35.573
nu_eq=sphi/(n*Tavg); mu0=Kst/2; nu_crit=sigPsi2/mu0
print("=== recovery: order collapses when Gamma=sigPsi^2/nu_fire > budget mu0 ===")
print(f"  mu0=K*/2={mu0:.5f} (FIND-ZC127-01);  nu_crit=2 sigPsi^2/K*={nu_crit:.5f}/sw")
print(f"  nu_eq={nu_eq:.5f}/sw  ratio nu_eq/nu_crit={nu_eq/nu_crit:.3f} (<1 -> marginal, slow swing)")
print(f"  Gamma at nu_eq = sigPsi^2/nu_eq = {sigPsi2/nu_eq:.4f} > mu0 -> high-order state unsustainable")
print()
lo=1/nu_eq; hi=omp/sigPsi2
print("=== period bracket: two delta-form firing clocks ===")
print(f"  lower 1/nu_eq = n*Tavg/sqrt(phi)        = {lo:.1f} sw")
print(f"  upper (1-p)/sigPsi^2 = 1/((n+2)sigPsi^2)= {hi:.1f} sw")
print(f"  bracket [{lo:.0f}, {hi:.0f}] sw   observed [237,315] inside? {lo<=237 and 315<=hi}")
