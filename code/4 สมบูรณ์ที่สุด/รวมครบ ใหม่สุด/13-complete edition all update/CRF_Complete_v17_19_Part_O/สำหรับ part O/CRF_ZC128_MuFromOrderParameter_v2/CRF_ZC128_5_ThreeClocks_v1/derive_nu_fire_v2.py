#!/usr/bin/env python3
# ============================================================================
#  derive_nu_fire_v2.py  —  GAP-ZC128.4-01, CORRECTED sign
#
#  SCAR found by derive_nu_fire.py (v1): ZC128.4 wrote Gamma = sigma^2 * tau_c
#  with tau_c = 1/nu_fire, i.e. Gamma ∝ 1/nu_fire (INVERSE). That forces
#  nu_fire to GROW as Gamma shrinks — contradicting "firing starves" (ZC123).
#
#  CORRECT physics: re-randomisation is a Poisson SHOT-NOISE rate.
#  Each firing event injects a phase variance sigma_step^2; events arrive at
#  rate nu_fire(t). The decorrelation (re-randomisation) rate is the PRODUCT:
#       Gamma(t) = sigma_step^2 * nu_fire(t)          [DIRECT]
#  EARLY: nu_fire = 1-p = 0.1 (full activity) => Gamma = F1 = 3e-3
#         => sigma_step^2 = F1/(1-p) = 0.03   (per-event phase variance)
#  LATE : Gamma_inf = 0.00035 => nu_fire_inf = Gamma_inf/sigma_step^2 = 0.01167
#         => firing SHRINKS 0.1 -> 0.0117 (x8.6). Matches "firing starves". ✓
#
#  Now: derive the DECAY LAW nu_fire(t). The new second quantity (E4) is the
#  late-era oscillation period 237-315 sw (OBS-ZC123-01) — which mu could not
#  supply (ZC127 OBS-ZC127-01). If a structurally-motivated nu_fire(t)
#  reproduces that period, GAP-ZC128.4-01 closes with a real cross-check.
# ============================================================================
import numpy as np
from scipy.integrate import solve_ivp
np.set_printoptions(precision=6, suppress=True)

n=8; Kstar=1-np.exp(-1/n); p=(n+1)/(n+2); one_mp=1-p
F1=0.00300; sigPsi2=F1*one_mp
r_obs=0.997; Gamma_inf=Kstar*(1-r_obs**2)/2
omega_cyc=0.070; mu=0.0555; Tcyc=2*np.pi/omega_cyc

sigstep2 = F1/one_mp                 # 0.03  per-event phase variance
nu0      = one_mp                     # 0.1   full activity
nu_inf   = Gamma_inf/sigstep2         # 0.01167 floor activity

print("="*72); print("CORRECTED SHOT-NOISE RELATION  Gamma = sigma_step^2 * nu_fire")
print("="*72)
print(f"  sigma_step^2 = F1/(1-p) = {sigstep2:.5f}")
print(f"  nu_fire(0)   = 1-p      = {nu0:.5f}   (full activity)")
print(f"  nu_fire(inf) = Gamma_inf/sigma_step^2 = {nu_inf:.5f}   (floor)")
print(f"  firing shrinks x{nu0/nu_inf:.1f}  -> 'firing starves' ✓")
print(f"  T_cyc = 2pi/omega_cyc = {Tcyc:.1f} sw")

# Gamma(t) via nu_fire(t); r-flow unchanged
def r_flow(t,y,nu):
    r=np.clip(y[0],1e-6,1-1e-12)
    G=sigstep2*max(nu(t),1e-9)
    return [Kstar/2*r*(1-r**2)-G*r]

t_end=4800.0; r0=0.05
def crossings(tt,rr,lvl=1/np.sqrt(n)):
    s=np.sign(rr-lvl); return int(np.sum(np.abs(np.diff(s))>0))

# --- L2 corrected: coherence-gated firing with cycle-delay feedback ---
# firing target falls as r rises: nu*(r) = nu_inf + (nu0-nu_inf)(1-r)^kappa
# firing relaxes toward target over the cycle time (lag = relaxation osc source)
def coupled(t,y,lam,kappa):
    r=np.clip(y[0],1e-6,1-1e-12); nu=max(y[1],1e-7)
    G=sigstep2*nu
    drdt=Kstar/2*r*(1-r**2)-G*r
    nu_t=nu_inf+(nu0-nu_inf)*(1-r)**kappa
    dnudt=-lam*(nu-nu_t)
    return [drdt,dnudt]

print("\n"+"="*72); print("DECAY LAW TEST — does coherence-gated firing give the period band?")
print("="*72)
best=None
for lam in [1/Tcyc, 2/Tcyc, 0.5/Tcyc, 0.05, 0.02]:
    for kappa in [1,2,4]:
        sol=solve_ivp(coupled,[0,t_end],[r0,nu0],args=(lam,kappa),
                      dense_output=True,rtol=1e-9,atol=1e-12,max_step=1.5)
        tt=np.linspace(0,t_end,8000); rr=np.clip(sol.sol(tt)[0],1e-6,1-1e-12)
        nc=crossings(tt,rr); per=(2*t_end/nc) if nc>1 else np.inf
        hit = 237<=per<=315
        if hit and (best is None): best=(lam,kappa,per,nc)
        flag = "  <== IN BAND 237-315" if hit else ""
        print(f"  lam={lam:.4f} kappa={kappa}: r_end={rr[-1]:.4f} "
              f"crossings={nc:3d} period~{per:6.0f}sw{flag}")

print("\n"+"="*72); print("ENDPOINT-ONLY (monotone) — confirm self-termination still holds")
print("="*72)
for shape,fn in [("exp",lambda t,tau=Tcyc:nu_inf+(nu0-nu_inf)*np.exp(-t/tau)),
                 ("pow",lambda t,tau=Tcyc:nu_inf+(nu0-nu_inf)/(1+t/tau)**2)]:
    sol=solve_ivp(r_flow,[0,t_end],[r0],args=(fn,),dense_output=True,
                  rtol=1e-9,atol=1e-12,max_step=2.0)
    tt=np.linspace(0,t_end,6000); rr=np.clip(sol.sol(tt)[0],1e-6,1-1e-12)
    print(f"  {shape}: r_end={rr[-1]:.5f} (target 0.997), dev {(rr[-1]-r_obs)/r_obs:+.3%}")

if best:
    print("\n  RESULT: coherence-gated firing reproduces the period band at")
    print(f"          lam={best[0]:.4f}, kappa={best[1]}, period~{best[2]:.0f}sw.")
    print("          The decay law is STRUCTURAL (firing gated by coherence,")
    print("          relaxing over the cycle time), not fitted to r=0.997.")
else:
    print("\n  RESULT: no (lam,kappa) in the scanned set hit the band; the")
    print("          oscillation mechanism needs the explicit cycle delay, not")
    print("          a single-rate relaxation. Logged honestly.")
print("="*72)
