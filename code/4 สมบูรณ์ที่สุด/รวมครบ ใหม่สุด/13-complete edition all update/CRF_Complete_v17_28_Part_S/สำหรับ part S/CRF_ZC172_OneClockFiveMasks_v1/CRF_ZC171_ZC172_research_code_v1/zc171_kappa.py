#!/usr/bin/env python3
"""zc171_kappa.py -- is kappa the ORDERER of the phase field, or an algebraic
coincidence at kappa=0.15007?

DER-ZC169-01: phi_var = 1/2 - kappa/(n ln2) = 1/2 - sqrt(ds)/n^2 = 0.47294.
ZC169 glosses this: kappa is "the amount each R-event crystallises matter --
and therefore the amount it ORDERS THE PHASE FIELD."  That is a MECHANISM
claim: crystallisation consumes phase disorder.

But zc171_loop.py replaced the mass law wholesale (event-counter -> coherence
accumulator; masses differ by orders of magnitude; tau tripled; product moved
6.5x) and phi_var DID NOT MOVE (0.4684 / 0.4729 / 0.4790 across three arms).
kappa, n, ds were never varied -- so the number may be pinned by the PARAMETERS
and not by the DYNAMICS they parameterise.

If kappa really orders the field, phi_var MUST track kappa with slope
    d(phi_var)/d(kappa) = -1/(n ln2) = -0.18031.

PRE-COMMITTED (PWA-19):
  CONFIRM-KAPPA : slope within +-25% of -0.18031 AND R^2 > 0.9
      -> kappa IS the orderer. ZC169's mechanism is real physics.
  KILL-KAPPA    : |slope| < 0.05  (phi_var flat in kappa)
      -> kappa is NOT the orderer. 1/2 - kappa/(n ln2) is an algebraic
         coincidence at kappa=0.15007. DER-ZC169-01's mechanism clause joins
         BUG-ZC123-MECH-CLAUSE as narrate-a-mechanism-the-engine-lacks.
         OVER-WELD: a value-match holding at one kappa and dying elsewhere is
         not a structural result.
  AMBIGUOUS: 0.05-0.135 or R^2 < 0.9 -> report; derive nothing.

This is the over-weld test the corpus mandates: CHECK IT AT ANOTHER VALUE.
"""
import numpy as np, json, sys
src = open('/home/claude/zc171_loop.py').read().split('if __name__')[0]
exec(src)

KAPPAS = [0.05, 0.10, 0.15007, 0.20, 0.30]
N_LIST = (100, 200, 400)
GAIN = 16
BUDGET = 1200
n_modes = 8
PRED = -1.0 / (n_modes * np.log(2))

print(f"predicted slope d(phi_var)/d(kappa) = -1/(n ln2) = {PRED:.5f}")
print(f"DER-ZC169-01 at kappa=0.15007 -> phi_var = 0.47294\n")
print(f"{'kappa':>8} | " + " ".join(f"N={n:<7}" for n in N_LIST) + " | mean")
print("-"*52)

rows = []
for kap in KAPPAS:
    globals()['KAPPA'] = kap          # engine constant, varied
    vals = []
    for N in N_LIST:
        pv = []
        for sd in SEEDS:
            r = run(N, 20, GAIN, sd, BUDGET, mass_law='count', lam_at=())
            pv.append(r['phivar'])
        vals.append(float(np.mean(pv)))
    m = float(np.mean(vals))
    rows.append({'kappa': kap, 'per_N': vals, 'phivar': m,
                 'pred': 0.5 - kap/(n_modes*np.log(2))})
    print(f"{kap:>8.5f} | " + " ".join(f"{v:<9.4f}" for v in vals) +
          f"| {m:.4f}   (formula says {0.5 - kap/(n_modes*np.log(2)):.4f})")
    sys.stdout.flush()

x = np.array([r['kappa'] for r in rows])
y = np.array([r['phivar'] for r in rows])
A = np.vstack([x, np.ones_like(x)]).T
coef, *_ = np.linalg.lstsq(A, y, rcond=None)
slope, icpt = float(coef[0]), float(coef[1])
pred = A @ coef
ssr = float(np.sum((y-pred)**2)); sst = float(np.sum((y-y.mean())**2))
R2 = 1 - ssr/sst if sst > 0 else np.nan

print()
print(f"measured slope   = {slope:+.5f}    (predicted {PRED:+.5f})")
print(f"measured intercept = {icpt:.5f}    (predicted 0.50000)")
print(f"R^2 = {R2:.4f}")
print(f"ratio measured/predicted = {slope/PRED:.3f}")
print()
if abs(slope - PRED) <= 0.25*abs(PRED) and R2 > 0.9:
    v = ("CONFIRM-KAPPA: phi_var tracks kappa at the predicted slope.\n    "
         "kappa IS the orderer of the phase field. DER-ZC169-01's mechanism\n"
         "    is real. The loop-invariance means only that the loop does not\n"
         "    change kappa.")
elif abs(slope) < 0.05:
    v = ("KILL-KAPPA: phi_var is FLAT in kappa. kappa does NOT order the\n"
         "    phase field. 1/2 - kappa/(n ln2) is an algebraic coincidence at\n"
         "    kappa=0.15007 -- an OVER-WELD. DER-ZC169-01's mechanism clause\n"
         "    joins BUG-ZC123-MECH-CLAUSE.")
else:
    v = (f"AMBIGUOUS (slope {slope:+.5f}, R^2 {R2:.3f}): report; derive "
         f"nothing.")
print(f">>> {v}")

json.dump({'rows': rows, 'slope': slope, 'pred': PRED, 'R2': R2,
           'intercept': icpt},
          open('/home/claude/zc171_kappa.json','w'), indent=1, default=str)
