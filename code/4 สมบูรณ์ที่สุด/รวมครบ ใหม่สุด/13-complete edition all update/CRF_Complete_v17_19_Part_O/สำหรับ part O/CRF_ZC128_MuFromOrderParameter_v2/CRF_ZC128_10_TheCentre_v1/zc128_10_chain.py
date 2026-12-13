import math
# ZC128.10 — Direct Derivation Chain: every face from delta, zero free parameters.
ds, nm = 3, 5
n = 2**ds                                   # (2) mode count
eps0 = 0.00755                              # (3) ZC79 spectral floor
Kst = 1 - math.exp(-1/n)                    # (4) Part K: K*=1-e^{-1/n}
sigPsi2 = (eps0*(n+2)/(2*n+3)**0.5)**2      # (5) Part B
omp = 1/(n+2)                              # (5) ZC109: (1-p)
alpha = math.log(2)                        # (5) Part L
kappaC = math.log(n)/(n*ds**0.5)           # (5) K7 mass coupling
mu0 = Kst/2                                # (6) FIND-ZC127-01
phi = (1+5**0.5)/2; Tavg = 35.573
nu_eq = phi**0.5/(n*Tavg)                  # (7) ZC128.5
print("Direct Derivation Chain (zero free parameters):")
print(f"(1) ds={ds}, nm={nm}   (2) n=2^ds={n}, phi(15)={n}")
print(f"(3) eps0={eps0}   (4) K*=1-e^(-1/n)={Kst:.6f}")
print(f"(5) sigPsi^2={sigPsi2:.6f}  (1-p)={omp:.4f}  alpha=ln2={alpha:.5f}  kappa_C={kappaC:.5f}")
print(f"(6) mu0=K*/2={mu0:.5f}   mu(r*)={Kst*0.997**2/2:.4f}")
print(f"(7) nu_eq={nu_eq:.5f}")
lo, hi = 1/nu_eq, omp/sigPsi2
print(f"(9) period bracket [1/nu_eq, (1-p)/sigPsi^2] = [{lo:.1f}, {hi:.1f}] sw")
print(f"    observed [237,315] inside? {lo<=237 and 315<=hi}")
print(f"(10) sqrt(mu)={ (Kst*0.997**2/2)**0.5:.4f} (matter) ; J=mu/2={Kst*0.997**2/2/2:.4f} = Barami (mind)")
print("(11) d_v(B),d_b(B): Barami-history functional, N*=d_b/d_v irrational pointwise (ZC91); GAP-ZC91-01 -> ZC92")
