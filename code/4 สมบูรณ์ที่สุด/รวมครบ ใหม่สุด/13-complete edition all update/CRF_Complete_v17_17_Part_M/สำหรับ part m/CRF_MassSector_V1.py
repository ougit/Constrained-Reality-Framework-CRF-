#!/usr/bin/env python3
"""
CRF_MassSector_V1.py
====================
The first dedicated mass-sector simulator in ~100 papers.

PURPOSE
  Take ONLY the delta-chain primitives (d_s and the Key Identity
  3 d_s = 2^d_s + 1, which fixes d_s=3) and compute the charged-fermion
  spectrum from first principles -- form before value, value now tested.

WHAT IT COMPUTES (no fitting in the core; fits only where a gap is declared)
  1. The T-canonical constants forced by the Key Identity.
  2. kappa_R (mass running) and kappa_C (coupling) as derived in ZC101/ZC102.
  3. The lepton spectrum via the accumulation running -> checks the 0.23%
     residual (GAP-ZC101-02) at LEADING order, then probes a sub-leading term.
  4. The quark sector as a 6-mass over-determination of the SAME two constants
     (GAP-ZC94/95-01) -- pass = closure, fail = honest falsification signal.

DISCIPLINE
  - Core constants are DERIVED (causes-first), never tuned.
  - Where a value is extracted from data, it is LABELLED [EXTRACTED].
  - Sub-leading / fit attempts are LABELLED [PROBE] and judged against
    over-determination, not adopted on a single coincidence (ZC89-E4).
"""

import math
import numpy as np

# ============================================================
# LAYER 0: the Key Identity fixes everything
# ============================================================
def solve_key_identity():
    """3 d_s = 2^d_s + 1 has solutions d_s in {1,3}. d_s=1 is degenerate
    (n_m = 2^1-1 = 1, |Z15| collapses); the physical solution with nontrivial
    matter content (n_m = 2^d_s - d_s >= 2) is d_s=3. Return the physical one."""
    raw = [d for d in range(1, 12) if 3*d == 2**d + 1]
    physical = [d for d in raw if (2**d - d) >= 2]   # require >=2 matter modes
    return raw, physical

KEY_RAW, KEY_PHYS = solve_key_identity()
d_s = KEY_PHYS[0]                      # = 3, physical solution
n   = 2**d_s                           # = 8  (Clifford dim / total modes)
n_m = 2**d_s - d_s                     # = 5  (matter split)
Z15 = d_s * n_m                        # = 15 (|Z15| via CRT)
sqrt_ds = math.sqrt(d_s)

# ============================================================
# LAYER 1: the two scale constants (ZC101/ZC102, DERIVED)
# ============================================================
def f(N):
    """The operation-group law: kappa = ln|G| / (|G| sqrt(d_s))."""
    return math.log(N) / (N * sqrt_ds)

kappa_C = f(n)      # force coupling, G = Clifford modes, |G| = 8
kappa_R = f(Z15)    # mass running,  G = (Z15,+),         |G| = 15

# Extracted reference (lepton poles, ZC99 v2) -- LABELLED
kappa_R_EXTRACTED = 0.1045
L0_EXTRACTED      = 1.4028

# ============================================================
# LAYER 2: the mass formula and the accumulation running
# ============================================================
# Parameter-free ladder (ZC15/16): m_H propto R_H^{n_m}, R_H = 15/|H| in {1,3,5}
# Running correction (ZC95/99):    c(R_H) = kappa_R * (ln R_H - L0)
#   so the corrected ratio between rungs is  (R2/R1)^{n_m} * exp(n_m * [c2 - c1])
# Leptons sit one per generation at R_H in {1, 3, 5}.

R_LADDER = {1: 1.0, 2: 3.0, 3: 5.0}    # generation -> R_H

def corrected_ratio(R_hi, R_lo, kR, L0):
    """Mass ratio between two rungs with the running correction folded in."""
    base = (R_hi / R_lo) ** n_m
    c_hi = kR * (math.log(R_hi) - L0)
    c_lo = kR * (math.log(R_lo) - L0)
    return base * math.exp(n_m * (c_hi - c_lo))

# ------------------------------------------------------------
# Observed masses (PDG, MeV) -- the test data
# ------------------------------------------------------------
LEPTON = {'e': 0.51099895, 'mu': 105.6583755, 'tau': 1776.86}
QUARK  = {'u': 2.16, 'd': 4.67, 's': 93.4, 'c': 1270.0, 'b': 4180.0, 't': 172690.0}

def report(title):
    print("\n" + "="*64); print(title); print("="*64)

# ============================================================
report("LAYER 0-1: constants forced by the Key Identity")
# ============================================================
print(f"Key Identity 3 d_s = 2^d_s + 1  -> solutions {KEY_RAW}; physical (n_m>=2): d_s={KEY_PHYS[0]}")
print(f"  d_s = {d_s},  n = 2^d_s = {n},  n_m = 2^d_s - d_s = {n_m},  |Z15| = {Z15}")
print(f"  kappa_C = f(8)  = {kappa_C:.8f}   (coupling; K7 gap 0.047%)")
print(f"  kappa_R = f(15) = {kappa_R:.8f}   (running; vs extracted {kappa_R_EXTRACTED})")
print(f"  leading residual on kappa_R = {(kappa_R-kappa_R_EXTRACTED)/kappa_R_EXTRACTED*100:+.4f}%")

# ============================================================
report("LAYER 2a: lepton spectrum -- extract (kappa_R, L0) and cross-check")
# ============================================================
# Two lepton ratios over-determine nothing (2 ratios, 2 constants) but they
# let us recover (kappa_R, L0) independently and compare to f(15).
mu_e   = LEPTON['mu']  / LEPTON['e']
tau_mu = LEPTON['tau'] / LEPTON['mu']
# c(R) needed = (1/n_m)*ln(obs / ladder)
def c_needed(obs, R_hi, R_lo):
    base = (R_hi/R_lo)**n_m
    return (math.log(obs) - math.log(base)) / n_m + 0  # = c_hi - c_lo lumped
# Solve the 2x2: c(3)-c(1) and c(5)-c(3)
d_c_21 = (math.log(mu_e)   - math.log((3/1)**n_m)) / n_m   # c(3)-c(1)
d_c_32 = (math.log(tau_mu) - math.log((5/3)**n_m)) / n_m   # c(5)-c(3)
# c(R) = kR (ln R - L0); c(1) = kR(0 - L0) = -kR L0
# c(3)-c(1) = kR ln3 ; c(5)-c(3) = kR (ln5-ln3)
kR_from_21 = d_c_21 / math.log(3)
kR_from_32 = d_c_32 / (math.log(5) - math.log(3))
print(f"mu/e   = {mu_e:.3f},  tau/mu = {tau_mu:.4f}")
print(f"c(3)-c(1) = {d_c_21:+.5f}  -> kappa_R = {kR_from_21:.5f}")
print(f"c(5)-c(3) = {d_c_32:+.5f}  -> kappa_R = {kR_from_32:.5f}")
print(f"  [EXTRACTED] mean kappa_R = {(kR_from_21+kR_from_32)/2:.5f}")
print(f"  [DERIVED]   f(15)        = {kappa_R:.5f}")
print(f"  Two lepton ratios give DIFFERENT kappa_R ({kR_from_21:.4f} vs {kR_from_32:.4f}).")
print(f"  => a single (kappa_R,L0) does NOT fit both lepton ratios exactly;")
print(f"     the spread IS the residual structure (GAP-ZC101-02 lives here).")

# ============================================================
report("LAYER 2b: PROBE sub-leading term -- can it close the lepton spread?")
# ============================================================
# Hypothesis: c(R) = kR(lnR - L0) + s * (lnR)^2  [a curvature term]
# Fit kR, L0, s to the THREE lepton constraints (e=ref, mu, tau).
# 3 data (2 independent ratios) vs 3 params -> can it absorb the spread
# while keeping kR near f(15)? If the fitted kR snaps to f(15), the
# sub-leading term is the residual's home.
def lepton_residual_3param(params):
    kR, L0, s = params
    def c(R): return kR*(math.log(R)-L0) + s*(math.log(R))**2
    pred_mu  = (3/1)**n_m * math.exp(n_m*(c(3)-c(1)))
    pred_tau = (5/1)**n_m * math.exp(n_m*(c(5)-c(1)))
    return [math.log(pred_mu/mu_e_full), math.log(pred_tau/tau_e_full)]
mu_e_full  = LEPTON['mu']/LEPTON['e']
tau_e_full = LEPTON['tau']/LEPTON['e']
# 2 equations, 3 unknowns -> 1-param family. Pin kR=f(15) and solve L0,s.
# c(3)-c(1) = kR ln3 + s (ln3)^2 = d_c_21*? ... solve with kR fixed:
kR_fix = kappa_R
# d_c_21 = kR_fix*ln3 + s*(ln3)^2  ;  d_c_32 = kR_fix*(ln5-ln3) + s*((ln5)^2-(ln3)^2)
A = np.array([[ (math.log(3))**2 ],
              [ (math.log(5))**2 - (math.log(3))**2 ]])
b = np.array([ d_c_21 - kR_fix*math.log(3),
               d_c_32 - kR_fix*(math.log(5)-math.log(3)) ])
s_21 = b[0]/A[0,0]
s_32 = b[1]/A[1,0]
print(f"With kappa_R FIXED at f(15)={kR_fix:.5f}, the curvature term s needed is:")
print(f"  from ratio mu/e:   s = {s_21:+.6f}")
print(f"  from ratio tau/mu: s = {s_32:+.6f}")
if abs(s_21) > 1e-9 and abs(s_32) > 1e-9:
    print(f"  ratio s_32/s_21 = {s_32/s_21:.4f}")
print(f"  => if a SINGLE s closed both, the sub-leading term would be confirmed.")
print(f"     {'CONSISTENT' if abs(s_21-s_32)<0.005 else 'NOT consistent'}: "
      f"|s_21 - s_32| = {abs(s_21-s_32):.6f}")

# ============================================================
report("LAYER 3: quark sector -- 6 masses over-determine (kappa_R, L0)")
# ============================================================
# Assign quarks: up-type {u,c,t} and down-type {d,s,b} each as a 3-generation
# ladder at R_H in {1,3,5}. Extract the per-sector running and see if the
# SAME kappa_R (=f(15)) governs them, or if they need their own constants.
def sector_kappa(masses3):
    m1, m2, m3 = masses3
    r21 = m2/m1; r32 = m3/m2
    dc21 = (math.log(r21) - math.log((3/1)**n_m)) / n_m
    dc32 = (math.log(r32) - math.log((5/3)**n_m)) / n_m
    kR_a = dc21 / math.log(3)
    kR_b = dc32 / (math.log(5)-math.log(3))
    return r21, r32, kR_a, kR_b

for label, m3 in [("UP   (u,c,t)", [QUARK['u'],QUARK['c'],QUARK['t']]),
                  ("DOWN (d,s,b)", [QUARK['d'],QUARK['s'],QUARK['b']])]:
    r21, r32, kR_a, kR_b = sector_kappa(m3)
    print(f"{label}: r21={r21:.1f}, r32={r32:.1f}  ->  "
          f"kappa_R(gen1->2)={kR_a:.4f},  kappa_R(gen2->3)={kR_b:.4f}")
print(f"  [DERIVED] f(15) = {kappa_R:.4f}  (what BOTH should equal if closed)")
print()
print("Reading: if the four quark kappa_R values cluster near f(15)=0.104,")
print("the sector closes on the derived constant. If they scatter, quarks")
print("carry structure beyond the lepton ladder (the s/d anomaly from before).")

# ============================================================
report("VERDICT (numerical, honest)")
# ============================================================
allk = []
for m3 in [[QUARK['u'],QUARK['c'],QUARK['t']],[QUARK['d'],QUARK['s'],QUARK['b']]]:
    _,_,ka,kb = sector_kappa(m3); allk += [ka,kb]
allk += [kR_from_21, kR_from_32]
allk = np.array(allk)
print(f"All extracted kappa_R values (4 quark + 2 lepton):")
print(f"  {np.round(allk,4)}")
print(f"  mean={allk.mean():.4f}, std={allk.std():.4f}, f(15)={kappa_R:.4f}")
print(f"  spread/mean = {allk.std()/allk.mean()*100:.1f}%")
print()
if allk.std()/abs(allk.mean()) < 0.10:
    print("  -> TIGHT cluster: one running constant governs all fermions. CLOSURE plausible.")
else:
    print("  -> WIDE scatter: a single kappa_R does NOT govern all six quarks +")
    print("     leptons on the naive {1,3,5} ladder. The quark sector needs more")
    print("     structure (confirmed). GAP-ZC94/95-01 is NOT closed by this ladder.")
    print("     This is the honest negative the council reached -- now quantified.")
