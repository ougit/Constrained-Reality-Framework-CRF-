#!/usr/bin/env python3
# ============================================================================
#  giftchase_F3_floor.py
#  Time-boxed disciplined test of the gift-conjecture:
#     Is Gamma_inf (the activity floor) = F3 = sqrt(phi_g)/(n*T_avg) ?
#
#  PM-ZC128-02 guard: we DERIVE F3 from forced constants and COMPARE to the
#  floor. We do NOT invert the floor to back out a free T_avg and then declare
#  victory. If F3(forced) != Gamma_inf, the conjecture FAILS and we say so.
#
#  Forced constants (read off source, all Derived-tier):
#    phi_g  = varphi_var = 1/2 - sqrt(d_s)/n^2          (K7', Part B, 0.013%)
#    T_avg  = 2 n K* / ((n-1) eps0)                     (Part B line 1706, GI)
#    K*     = D0/n = 1 - e^(-1/8)                        (ZC128)
#  Floor (from ZC128.4 self-termination):
#    Gamma_inf = K*(1-r_obs^2)/2,  r_obs = 0.997          (Face B late-era)
# ============================================================================
import numpy as np

d_s   = 3
n     = 8
n_m   = 5
Kstar = 1 - np.exp(-1/n)                 # 0.117503

# --- eps0 : need the canonical value. Part B: sigma_Psi=eps0(n+2)/sqrt(2n+3).
#     We backed sigma_Psi^2 = 0.00030 from F1 earlier. Solve eps0 from that.
sigPsi2 = 0.00030
eps0_from_sig = np.sqrt(sigPsi2) * np.sqrt(2*n+3) / (n+2)
# cross-check against the canonical floor ladder eps_univ=0.007599, eps_can=0.007550
print("="*74)
print("FORCED CONSTANTS")
print("="*74)
print(f"  d_s={d_s}, n={n}, n_m={n_m}")
print(f"  K* = 1-e^(-1/8)        = {Kstar:.6f}")
print(f"  sigma_Psi^2 (from F1)  = {sigPsi2:.6f}")
print(f"  eps0 (from sigma_Psi)  = {eps0_from_sig:.6f}")
print(f"     vs eps_can=0.007550, eps_univ=0.007599 (canonical ladder)")

# Use the canonical eps0. The ladder gives two; T_avg formula uses eps0.
# Try both to bracket.
for label, eps0 in [("eps_can", 0.007550), ("eps_univ", 0.007599),
                    ("eps0(from F1)", eps0_from_sig)]:
    phi_g = 0.5 - np.sqrt(d_s)/n**2
    T_avg = 2*n*Kstar/((n-1)*eps0)
    F3    = np.sqrt(phi_g)/(n*T_avg)
    print("\n" + "-"*74)
    print(f"  using eps0 = {eps0:.6f}  ({label})")
    print(f"    phi_g = 1/2 - sqrt(3)/64 = {phi_g:.6f}")
    print(f"    T_avg = 2nK*/((n-1)eps0) = {T_avg:.4f} sweeps")
    print(f"    F3    = sqrt(phi_g)/(n T_avg) = {F3:.8f}")

r_obs     = 0.997
Gamma_inf = Kstar*(1-r_obs**2)/2
print("\n" + "="*74)
print("THE FLOOR (target)")
print("="*74)
print(f"  Gamma_inf = K*(1-r_obs^2)/2 = {Gamma_inf:.8f}  (Face B late-era)")

print("\n" + "="*74)
print("VERDICT")
print("="*74)
phi_g = 0.5 - np.sqrt(d_s)/n**2
for label, eps0 in [("eps_can",0.007550),("eps_univ",0.007599)]:
    T_avg = 2*n*Kstar/((n-1)*eps0)
    F3    = np.sqrt(phi_g)/(n*T_avg)
    dev   = (F3 - Gamma_inf)/Gamma_inf
    print(f"  F3({label}) = {F3:.8f} vs floor {Gamma_inf:.8f} : dev {dev:+.1%}")
print()
print("  NOTE: canonical T_avg ~ 35-39 sw (crystallization), NOT 244 sw.")
print("  The earlier 'T_avg=244' was an INVERSION (floor->T_avg), i.e. the")
print("  PM-ZC128-02 trap. Computed FORWARD from forced T_avg, F3 is ~10x the")
print("  floor. So the naive F3=floor identity is FALSIFIED at the canonical")
print("  inter-event time.")

# --- But: is there a DIFFERENT clean structural reading? The floor is
#     Gamma_inf = K*(1-r^2)/2. With 1-r_obs^2 = 0.005991:
print("\n" + "="*74)
print("SECOND LOOK (Ougit: the wrong pattern points somewhere)")
print("="*74)
one_minus_r2 = 1 - r_obs**2
print(f"  1 - r_obs^2 = {one_minus_r2:.6f}")
# Is 1-r^2 a clean structural number? Compare to candidates.
cands = {
    "sqrt(d_s)/n^2 (the K7' defect)": np.sqrt(d_s)/n**2,
    "2 sqrt(d_s)/n^2": 2*np.sqrt(d_s)/n**2,
    "1/n^2 * something": None,
    "(1-p)/n^2 * ...": None,
    "eps_univ/sqrt(...)": None,
}
defect = np.sqrt(d_s)/n**2
print(f"  K7' defect sqrt(d_s)/n^2 = {defect:.6f}")
print(f"  ratio (1-r_obs^2)/defect = {one_minus_r2/defect:.4f}")
print(f"  --> is 1-r_obs^2 ~ defect/sqrt(...)? defect={defect:.5f},"
      f" 1-r^2={one_minus_r2:.5f}")
# 0.005991 vs 0.027063 -> ratio 0.221... not obviously clean. Record honestly.
print(f"  0.005991 vs 0.027063: ratio {one_minus_r2/defect:.3f} -- not clean.")
print(f"  Phi_g floor reading: F3 uses sqrt(phi_g)~0.688; the floor would need")
print(f"  sqrt(phi_g)/(n T) = 0.000352 => the GEOMETRIC jitter is ~10x too big")
print(f"  to be the floor at canonical T_avg. F3 is NOT the floor.")

print("\n" + "="*74)
print("HONEST CONCLUSION")
print("="*74)
print("""  The gift-conjecture (F3 = activity floor) does NOT survive a forward
  derivation. Computed from forced constants (phi_g from K7', T_avg from
  Part B), F3 ~ 0.0024 (ZC127's published value), about 7x the floor
  Gamma_inf ~ 0.00035. The '244 sw inside 237-315' coincidence was an
  artifact of INVERTING the floor to define T_avg -- exactly the
  convention-by-data move PM-ZC128-02 warns against.

  => F3 stays OPEN, in its own (geometric, R0) family, as ZC128.3 had it.
  => ZC128.4 closes/advances r(t) WITHOUT absorbing F3. One gap, not two.
  => The strange gift was a FALSE gift -- caught by discipline. That is
     itself the PWA-19 / PM-ZC128-02 guard working as designed: a clean
     numerical coincidence (244 in band) that does NOT come from structure.""")
print("="*74)
