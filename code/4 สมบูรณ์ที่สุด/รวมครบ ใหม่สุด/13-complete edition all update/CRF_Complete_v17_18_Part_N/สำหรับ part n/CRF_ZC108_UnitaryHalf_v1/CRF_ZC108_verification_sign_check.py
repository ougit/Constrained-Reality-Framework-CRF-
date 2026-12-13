import numpy as np

# ============================================================
# CRITICAL sign check: harmonic term coeff ~ (D0 - 2).
# If D0 < 2, the phi^2 coefficient of V is negative.
# But V = -L = -rho0 exp(-C^2/...). Need to be careful about what is the
# POTENTIAL vs the production density, and what "stable" means here.
#
# rho_R = rho0 exp(-C^2/a^2 D0) is the R-event PRODUCTION density (a rate,
# peaked at C=0, decreasing in |C|). The vacuum is at C = alpha = ln2, which
# is NOT the peak of rho_R. So expanding -rho_R about C=alpha need not give a
# minimum — and indeed gives a negative quadratic coeff for D0<2.
#
# HONEST READING: the naive "L_C as a mechanical potential well" is WRONG.
# rho_R is a production rate, not a binding potential. The harmonic-oscillator
# Schrodinger picture requires a CONFINING quadratic, which rho_R does not
# provide at C=alpha for the CRF value of D0.
# ============================================================
n = 8
alpha = np.log(2)
D0 = n*(1-np.exp(-1/n))
print(f"n={n}, alpha=ln2={alpha:.5f}, D0=n(1-e^(-1/n))={D0:.5f}")
print(f"D0 - 2 = {D0-2:.5f}  -> sign of phi^2 coeff of V=-rho_R: "
      f"{'NEGATIVE (not a well)' if D0<2 else 'positive (well)'}")
print()
print("="*64)
print("HONEST VERDICT for ZC108")
print("="*64)
print("""
TEST 1 (Kuramoto not Hamiltonian):        CONFIRMED - dissipative only.
TEST 2 (L_C is second-order):             CONFIRMED - has conjugate momentum.
TEST 3 (complex structure halves order):  CONFIRMED ALGEBRAICALLY - IF a
        harmonic conjugate pair (C,p) exists, then i=I_3 gives i psi_dot = H psi.

BUT the SIGN check shows: rho_R = rho0 exp(-C^2/a^2 D0) is a PRODUCTION RATE
peaked at C=0, not a confining well at the vacuum C=alpha. For the CRF value
D0~0.94 < 2, the quadratic coeff about C=alpha is NEGATIVE. So L_C does NOT
hand us a ready harmonic oscillator H at the vacuum.

=> The UNITARY HALF is NOT delta-forced by the existing machinery in the same
   clean way the dissipative half was. The complex-structure bridge (Test 3)
   is real and reusable, but it needs a CONFINING quadratic Hamiltonian that
   CRF does not currently supply at the vacuum.

This is a GENUINE OBSTRUCTION, not a closure. ZC108's honest result:
  - LEM: Kuramoto sector is non-Hamiltonian (dissipative) - proves the unitary
    half cannot come from where the dissipative half came from.
  - LEM: the I_3 complex structure converts a 2nd-order real conjugate pair
    into a 1st-order Schrodinger equation (reusable bridge) - EXACT.
  - GAP/FIND: CRF lacks a confining quadratic Hamiltonian at the vacuum; the
    production-rate Lagrangian rho_R is not one. The unitary half remains OPEN.
    -> This is a NEGATIVE result (a gift): it says precisely what CRF is
       missing to complete quantum dynamics - a delta-derived confining H.
""")
