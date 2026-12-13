#!/usr/bin/env python3
"""
CRF_MassSector_V2.py
====================
Second-generation mass-sector simulator. Where V1 *reported* the spectrum,
V2 *interrogates* the two open questions the council located in ZC103:

  TASK A (Direction 1 -- the boundary-rung term).
    ZC103-03 located the residual at the gen1->2 rung -- the crossing OUT of the
    R_H=1 reference, where the running cost c(R_H)=kappa_R(ln R_H - L0) has
    ln R_H = 0. ZC95 fixes c(R_H=1)=0 EXACTLY by construction (the electron IS
    the reference). So the deviation cannot be a modification of c (pinned to 0
    at the reference); it must be a SEPARATE offset b that switches on only when
    a generation leaves the reference. Test two forms and compare by AIC:
       (B1) one shared b across all sectors
       (B2) a per-sector b (lepton / up / down)
    against the no-boundary null. Uniform curvature s*(ln R_H)^2 already REJECTED
    in ZC103 (s differs ~400x between lepton rungs) -- the contrast is that a
    boundary offset is NOT a continuous function of ln R_H.

  TASK B (Direction 2 -- free R_H, then check Z15).
    Drop the assumption that quarks sit on the lepton {1,3,5} ladder. With
    kappa_R = f(15) and n_m = 5 BOTH FIXED (never tuned), solve for the R_H each
    quark generation would need, then ask -- post hoc -- whether those R_H land
    near a divisor-derived value of Z15 (1, 3, 5, 15, or a phi-mode). The data
    speaks first; structure is checked after (causes-after-results, the user's
    reverse-inference track). NOT adopted on a single coincidence (ZC89-E4).

DISCIPLINE (carried from V1, hardened)
  - kappa_R = f(15) and n_m = 5 are DERIVED inputs, fixed in every fit. Never tuned.
  - Exactly ONE thing is freed per track (b in Task A; R_H in Task B). Never both
    at once -- freeing R_H and b together over-fits a 1/n_m power trivially.
  - L0 cancels in every mass RATIO; all ratio tests are therefore parameter-free
    in L0 (PM-ZC103-01 lesson: cancel what cancels, never fold it in unevenly).
  - Every fitted value is LABELLED [FIT]; every derived one [DERIVED]; every
    data-inferred-then-checked one [INFER->CHECK].
  - AIC, not eyeball, decides whether an extra parameter earns its place.

OUTPUT
  - Console report (sectioned).
  - A machine-readable summary dict dumped to CRF_MassSector_V2_results.json
    (numbers only; figures deferred to integration per council decision).
"""

import math
import json
import numpy as np
from scipy.optimize import brentq

# ============================================================
# LAYER 0: the Key Identity fixes everything (unchanged from V1)
# ============================================================
def solve_key_identity():
    raw = [d for d in range(1, 12) if 3 * d == 2 ** d + 1]
    physical = [d for d in raw if (2 ** d - d) >= 2]
    return raw, physical

KEY_RAW, KEY_PHYS = solve_key_identity()
d_s = KEY_PHYS[0]                 # 3
n   = 2 ** d_s                    # 8
n_m = 2 ** d_s - d_s              # 5
Z15 = d_s * n_m                   # 15
sqrt_ds = math.sqrt(d_s)

def f(N):
    """Operation-group law (ZC101): kappa = ln|G| / (|G| sqrt(d_s))."""
    return math.log(N) / (N * sqrt_ds)

kappa_C = f(n)                    # 0.15007 (force coupling; |G|=8)
kappa_R = f(Z15)                  # 0.10423 (mass running; |G|=15) -- DERIVED, FIXED

# Extracted reference (ZC99 v2), used only for the L0 baseline where needed
L0_EXTRACTED = 1.4028

# ============================================================
# Observed masses (PDG, MeV)
# ============================================================
LEPTON = {'e': 0.51099895, 'mu': 105.6583755, 'tau': 1776.86}
QUARK  = {'u': 2.16, 'd': 4.67, 's': 93.4, 'c': 1270.0, 'b': 4180.0, 't': 172690.0}

# generation -> R_H on the canonical lepton ladder (ZC15/16)
R_LADDER = {1: 1.0, 2: 3.0, 3: 5.0}

def report(title):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)

results = {
    "constants": {
        "d_s": d_s, "n": n, "n_m": n_m, "Z15": Z15,
        "kappa_R_f15_DERIVED": kappa_R, "kappa_C_f8_DERIVED": kappa_C,
        "L0_EXTRACTED": L0_EXTRACTED,
    }
}

# ============================================================
report("LAYER 0-1: constants forced by the Key Identity (DERIVED, fixed)")
# ============================================================
print(f"d_s={d_s}, n=2^d_s={n}, n_m=2^d_s-d_s={n_m}, |Z15|=d_s*n_m={Z15}")
print(f"kappa_R = f(15) = {kappa_R:.6f}   [DERIVED, ZC101 -- FIXED in all fits]")
print(f"kappa_C = f(8)  = {kappa_C:.6f}   [DERIVED, ZC101/102 -- for reference]")

# ============================================================
# TASK A : the boundary-rung term (Direction 1)
# ============================================================
# Model (ratios, L0 cancels):
#   ln(m_g / m_1) = n_m * [ ln(R_g) - ln(R_1) ]                 # bare ladder
#                 + n_m * kappa_R * [ ln R_g - ln R_1 ]          # running (L0 cancels)
#                 + b_sector * 1[g > 1]                          # boundary offset
# With R on the lepton ladder {1,3,5}. We FIX kappa_R=f(15), n_m=5; free only b.
#
# The boundary indicator 1[g>1] is 1 for EVERY non-reference generation (gen2 AND
# gen3), so b is a single constant lift applied once a generation has left the
# reference -- NOT a per-rung continuous term. This is the structural contrast
# with the rejected uniform-curvature s*(ln R)^2.

report("TASK A: the boundary-rung offset b -- two forms, AIC-compared")

def ln_ratio_pred(R_g, R_1, b, use_running=True):
    """Predicted ln(m_g/m_1) with fixed kappa_R, n_m; optional boundary b."""
    bare = n_m * (math.log(R_g) - math.log(R_1))
    run  = n_m * kappa_R * (math.log(R_g) - math.log(R_1)) if use_running else 0.0
    return bare + run + b

# Observed ln-ratios relative to gen1 of each sector, on ladder R in {1,3,5}.
SECTORS = {
    'lepton': [LEPTON['e'], LEPTON['mu'], LEPTON['tau']],
    'up':     [QUARK['u'],  QUARK['c'],   QUARK['t']],
    'down':   [QUARK['d'],  QUARK['s'],   QUARK['b']],
}
R = [R_LADDER[1], R_LADDER[2], R_LADDER[3]]   # [1,3,5]

def sector_obs_lnratios(masses):
    m1, m2, m3 = masses
    return [math.log(m2 / m1), math.log(m3 / m1)]   # gen2/gen1, gen3/gen1

# --- Null model: no boundary term (b=0), running only -----------------------
def residuals_null():
    res = []
    for masses in SECTORS.values():
        o2, o3 = sector_obs_lnratios(masses)
        p2 = ln_ratio_pred(R[1], R[0], 0.0)
        p3 = ln_ratio_pred(R[2], R[0], 0.0)
        res += [o2 - p2, o3 - p3]
    return np.array(res)

# --- Model B1: one shared b -------------------------------------------------
# For a fixed b, each sector's two residuals are (o2 - p2_base - b) and
# (o3 - p3_base - b). Least squares over all 6 points: b* = mean(o - p_base).
def fit_B1():
    base_res = []
    for masses in SECTORS.values():
        o2, o3 = sector_obs_lnratios(masses)
        p2b = ln_ratio_pred(R[1], R[0], 0.0)
        p3b = ln_ratio_pred(R[2], R[0], 0.0)
        base_res += [o2 - p2b, o3 - p3b]
    base_res = np.array(base_res)
    b_star = base_res.mean()
    resid = base_res - b_star
    return b_star, resid

# --- Model B2: per-sector b -------------------------------------------------
def fit_B2():
    bs = {}
    resid_all = []
    for name, masses in SECTORS.items():
        o2, o3 = sector_obs_lnratios(masses)
        p2b = ln_ratio_pred(R[1], R[0], 0.0)
        p3b = ln_ratio_pred(R[2], R[0], 0.0)
        base = np.array([o2 - p2b, o3 - p3b])
        b_star = base.mean()
        bs[name] = b_star
        resid_all += list(base - b_star)
    return bs, np.array(resid_all)

def aic(resid, k):
    """Gaussian AIC: n*ln(RSS/n) + 2k. Lower is better."""
    nobs = len(resid)
    rss = float(np.sum(resid ** 2))
    rss = max(rss, 1e-300)
    return nobs * math.log(rss / nobs) + 2 * k, rss

res_null = residuals_null()
aic_null, rss_null = aic(res_null, k=0)

b1, res_b1 = fit_B1()
aic_b1, rss_b1 = aic(res_b1, k=1)

b2, res_b2 = fit_B2()
aic_b2, rss_b2 = aic(res_b2, k=3)

print("Model comparison (6 ln-ratio data points; kappa_R, n_m FIXED):")
print(f"  NULL  (no b, running only)   k=0  RSS={rss_null:.4f}  AIC={aic_null:+.3f}")
print(f"  B1    (one shared b)         k=1  RSS={rss_b1:.4f}  AIC={aic_b1:+.3f}")
print(f"        b_shared = {b1:+.4f}")
print(f"  B2    (per-sector b)         k=3  RSS={rss_b2:.4f}  AIC={aic_b2:+.3f}")
print(f"        b_lepton={b2['lepton']:+.4f}  b_up={b2['up']:+.4f}  b_down={b2['down']:+.4f}")
print()

best = min([("NULL", aic_null), ("B1", aic_b1), ("B2", aic_b2)], key=lambda x: x[1])
print(f"  Lowest AIC: {best[0]}  (Delta_AIC vs null = {best[1]-aic_null:+.3f})")
print("  Per-sector residuals after best model (these are the gen-by-gen misses):")
for name, masses in SECTORS.items():
    o2, o3 = sector_obs_lnratios(masses)
    p2b = ln_ratio_pred(R[1], R[0], 0.0)
    p3b = ln_ratio_pred(R[2], R[0], 0.0)
    bb = b2[name]
    r2, r3 = (o2 - p2b - bb), (o3 - p3b - bb)
    print(f"    {name:6s}: gen1->2 resid={r2:+.4f}, gen2->3 resid={r3:+.4f}")

results["task_A_boundary"] = {
    "null":  {"k": 0, "RSS": rss_null, "AIC": aic_null},
    "B1":    {"k": 1, "RSS": rss_b1, "AIC": aic_b1, "b_shared": b1},
    "B2":    {"k": 3, "RSS": rss_b2, "AIC": aic_b2, "b_per_sector": b2},
    "best":  best[0],
    "delta_AIC_best_vs_null": best[1] - aic_null,
}

# ============================================================
# TASK B : free R_H, then check against Z15 (Direction 2)
# ============================================================
# For each quark generation g with observed mass m_g, and a chosen sector
# reference mass m_ref at R_ref, solve for the R_g that the running-corrected
# ladder demands, with kappa_R=f(15), n_m=5 FIXED. Then report the nearest
# Z15-divisor and the % gap. L0 cancels because we anchor to the sector's gen1
# (its own reference), so only ratios enter.
#
#   ln(m_g/m_ref) = n_m*(1+kappa_R)*(ln R_g - ln R_ref)
#   => ln R_g = ln R_ref + ln(m_g/m_ref) / [ n_m*(1+kappa_R) ]
#
# (We use the running-folded coefficient n_m*(1+kappa_R) consistent with Task A's
#  bare+running structure; b is set to 0 here because Task B frees R, not b.)

report("TASK B: free R_H per quark generation, then check Z15 divisors")

Z15_DIVISORS = {1: 1.0, 3: 3.0, 5: 5.0, 15: 15.0}
# phi-modes mentioned in the corpus: phi(15)=8 and the matter/space split.
# We list a few structurally-motivated reference values to check against,
# WITHOUT fitting to them.
Z15_STRUCTURAL = {**Z15_DIVISORS, 'phi15=8': 8.0, 'n_m=5': 5.0, 'd_s=3': 3.0}

coef = n_m * (1.0 + kappa_R)

def free_R(m_ref, m_g, R_ref=1.0):
    return math.exp(math.log(R_ref) + math.log(m_g / m_ref) / coef)

def nearest_structural(Rval):
    best_name, best_val, best_gap = None, None, 1e9
    for name, v in Z15_STRUCTURAL.items():
        gap = abs(Rval - v) / v * 100.0
        if gap < best_gap:
            best_name, best_val, best_gap = name, v, gap
    return best_name, best_val, best_gap

task_b = {}
for sector, masses in [('up', [QUARK['u'], QUARK['c'], QUARK['t']]),
                       ('down', [QUARK['d'], QUARK['s'], QUARK['b']])]:
    m1, m2, m3 = masses
    R2 = free_R(m1, m2)   # gen2 R_H, anchored to gen1=ref(R=1)
    R3 = free_R(m1, m3)   # gen3 R_H
    n2 = nearest_structural(R2)
    n3 = nearest_structural(R3)
    print(f"{sector.upper():5s}: gen2 R_H = {R2:8.4f}  -> nearest {n2[0]} ({n2[1]:g}), gap {n2[2]:.1f}%")
    print(f"       gen3 R_H = {R3:8.4f}  -> nearest {n3[0]} ({n3[1]:g}), gap {n3[2]:.1f}%")
    task_b[sector] = {
        "gen2_R": R2, "gen2_nearest": n2[0], "gen2_gap_pct": n2[2],
        "gen3_R": R3, "gen3_nearest": n3[0], "gen3_gap_pct": n3[2],
    }

# Lepton control: should recover R close to {3,5} (it sits on the ladder)
print()
print("LEPTON control (should land near 3 and 5 if the ladder is right):")
lm = [LEPTON['e'], LEPTON['mu'], LEPTON['tau']]
R2L = free_R(lm[0], lm[1]); R3L = free_R(lm[0], lm[2])
print(f"       gen2 R_H = {R2L:8.4f} (ladder says 3),  gen3 R_H = {R3L:8.4f} (ladder says 5)")
task_b["lepton_control"] = {"gen2_R": R2L, "gen3_R": R3L}

results["task_B_freeR"] = task_b

# ============================================================
report("VERDICT (numerical, honest) -- what V2 settles beyond V1")
# ============================================================
print("TASK A:")
if best[0] == "NULL":
    print("  No boundary term earns its AIC. The residual is NOT a simple offset.")
elif best[0] == "B1":
    print(f"  ONE shared boundary offset b={b1:+.4f} is AIC-preferred across all")
    print("  three sectors -- evidence for a universal first-rung term, as ZC103")
    print("  conjectured. Candidate structural quantity; check b against CRF constants.")
else:
    print("  Per-sector b is AIC-preferred: the first-rung offset is NOT universal;")
    print("  it differs by sector, so it is tied to sector content, not pure geometry.")

print("\nTASK B:")
gaps = []
for s in ('up', 'down'):
    gaps += [task_b[s]['gen2_gap_pct'], task_b[s]['gen3_gap_pct']]
if max(gaps) < 5.0:
    print("  Free quark R_H values ALL land within 5% of a Z15-structural value.")
    print("  The quarks may live on Z15 after all -- just not the lepton {1,3,5}")
    print("  assignment. Strong reverse-inference signal (verify, do not adopt yet).")
elif min(gaps) < 5.0:
    print("  SOME free quark R_H land near a Z15 value, some do not. Partial signal;")
    print("  the quark assignment is structured but not a clean divisor map.")
else:
    print("  Free quark R_H do NOT cluster on Z15 divisors. The quark sector's scale")
    print("  is not a simple Z15 compression -- the gap is genuinely elsewhere.")

# ============================================================
# Dump machine-readable results (figures deferred to integration)
# ============================================================
with open("CRF_MassSector_V2_results.json", "w") as fh:
    json.dump(results, fh, indent=2)
print("\n[written] CRF_MassSector_V2_results.json")
