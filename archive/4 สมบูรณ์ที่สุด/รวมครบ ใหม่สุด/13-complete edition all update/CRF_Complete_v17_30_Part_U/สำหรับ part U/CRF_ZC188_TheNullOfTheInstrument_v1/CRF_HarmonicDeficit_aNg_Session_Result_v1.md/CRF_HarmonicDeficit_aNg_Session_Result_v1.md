# Harmonic Deficit + a(N,g) — session result (July 2026, session 2 close)

**Status: both threads STAGED, neither closed. Two honest sub-results, one
methodological, both governed by the seed-discipline lesson this arc keeps
teaching. Fresh seeds throughout; DEF-ZC175-01 / DEF-RN06 / E4 OBS cap.**

---

## Thread 1 — the harmonic-deficit derivation: the mechanism shrank under seeds

### What was attempted
GAP-ZC187-01 last session identified the wc-residual as a sub-OA harmonic
deficit (a₂ < ρ²) and pointed to a causes-first derivation of a_n − ρ^n. This
session tried to derive it.

### What the derivation found (and why it did not close)
1. **k-dependence is non-monotone, sign-flipping.** The z₂ deficit at r=0.80
   runs −0.042/−0.024/−0.027/+0.006/+0.007 for k=5/10/20/40/80 — negative at
   small k, positive above k≈40. Not a clean 1/k finite-sampling law; two
   competing finite effects (sampling broadening vs over-averaging) cross near
   k=40. Canonical k=20 sits in the negative regime but not by a derivable
   margin.
2. **At fixed canonical k=20, the deficit is N-flat and near zero.** Across
   N=100–800 the z₂ deficit is −0.005/+0.007/−0.002/−0.009 — scatter about
   zero. The −0.027 deficit reported in GAP-ZC187-01 was a **specific seed
   family at N=400**, not the seed-averaged value.
3. **The wc-residual bow survives seed-averaging but is marginal.** With 16
   seeds at N=400 g=32 k=20, f_eng − f_wc is
   −0.005/−0.006/−0.013/−0.017/−0.027/−0.016/−0.002 at r=0.50..0.95 — a real
   negative bow, trough −0.027 at r=0.80, but significant at only **−2.6σ**
   (sem ~0.010). The GAP-ZC187-01 pooled trough of −0.049 was seed-inflated
   (mixed families, unequal weight).

### Honest verdict
The engine sits on wrapped Cauchy **to within ~2.6σ**; a genuine but marginal
negative bow of amplitude ~0.025 remains at r=0.72–0.875. This is **too small
and too shallow-in-significance to carry a causes-first derivation** right now:
there is no clean k-law, no N-trend, and the effect is at the edge of the seed
noise floor. Forcing a derivation onto a −2.6σ bow would be exactly the
value-first move the iron rules forbid.

**GAP-ZC187-01 restated (honestly):** the engine is wrapped-Cauchy /
Ott–Antonsen to within seed scatter at canonical (k=20); a marginal ~0.025
mid-range core deficit is measured but not yet significant enough to derive. To
promote it past "marginal OBS" needs a variance-reduction campaign (many more
seeds, or a paired-difference estimator against an analytic wc control) BEFORE
any mechanism is proposed. The harmonic picture (a₂ < ρ²) is the right
language but the wrong significance to close on. **PM-ZC188-02** registered:
a mechanism identified from a single seed family (last session's −0.027) must
be re-measured seed-averaged before it is derived — the deficit shrank 10× when
the family was averaged out.

## Thread 2 — a(N,g) to large N: the registered super-log may not survive

### Method
Exact ZC175 definition a(N,g) = τ_sync·K − [2y(0.9) − 2·ln r₀], K calibrated at
N=400 g=32 to the registered +1.26 (bridge check, not a trend fit). Fresh seeds
38001+ (PWA-30). Fast τ_sync-only runner (stops at sync; PM-ZC186-02
memory-safe).

### Result (g=32, the registered-comparison arm)

| N | a(N,32) measured | registered (ZC175) | seeds |
|---|---|---|---|
| 400 | +1.259 (sd 1.08) | +1.26 | 8 (bridge, calibrated) |
| 800 | +2.321 (sd 1.83) | +2.00 | 8 |
| 1600 | **+1.910** (sd —) | **+3.43** | **4 (underpowered)** |

N=400 reproduces by construction; N=800 is consistent with registered within
its spread (+2.32 vs +2.00). **N=1600 comes in at +1.91 on 4 fresh seeds —
well below the registered +3.43**, and does not continue the super-logarithmic
climb. If it holds under 8+ seeds, the registered "+1.26→+2.00→+3.43
super-logarithmic growth" is itself partly a seed-family fingerprint (the same
disease ZC175 diagnosed one layer down — the r₀-conditioning removed the
*shared* seed effect but not the *family-specific* trend at each N).

### Honest verdict
**Not closed, and pointing the opposite way from expected.** The lead is that
a(N,g)'s super-log growth may weaken or vanish at large N under proper
seed-averaging — which would *converge* with Thread 1 (if the engine is
wrapped-Cauchy to within scatter, the timing residual a(N,g) should also shrink
toward the OA-flow prediction at large N, not grow). But 4 seeds at N=1600 is
exactly the underpowered read the arc has been burned by twice this session, so
**no verdict is promoted.** N=1600 (8+ seeds) and N=3200 are the needed runs;
they exceed this environment's synchronous compute window (each N=1600 g=32 run
is ~10s, N=3200 ~25s; 8 seeds × both = beyond a single call, and background
processes do not persist here).

### Convergence hypothesis (HYP, not welded)
If Thread 2's N=1600 result holds, both threads say the same thing: **at large N
and proper seed conditioning, the engine converges onto the pure Ott–Antonsen
prediction** — the wc-residual (Thread 1) and the a(N,g) timing residual
(Thread 2) are two projections of one shrinking finite-size departure from the
manifold, and both vanish as N→∞. This is the "close two at once" the session
aimed at — but it closes them toward **zero effect**, not toward a derived
nonzero law, and it needs the large-N runs to confirm. Registered as
**HYP-ZC188-01**, explicitly, on the day it was thought of (DEF-ZC169-01
applied to self).

## Handoff for the large-N runs (next session or persistent compute)
- `zc172_fast.py`: τ_sync-only runner, verbatim count-law dynamics, early-stop
  at sync. K=0.0899 calibrated at N=400 g=32.
- Need: N=1600 g∈{8,32} at 8 seeds; N=3200 g∈{8,32} at 8 seeds. Budgets
  4000 / 6000. Pre-committed gate: does a(N,32) continue +3.43-style super-log
  (registered) or flatten (this session's 4-seed +1.91)? Hold seed family fixed
  and swap it once (PM-ZC188-01 discipline) before reading any trend.
- Thread-1 variance campaign: paired-difference estimator f_eng − f_wc against
  an analytic wc control at matched r, 64+ seeds, to move the −2.6σ bow to a
  verdict.

## Files
`zc172_fast.py`, `zc172_g32.json` (N=400/800 full, N=1600 4-seed partial),
`zc172_fast.log`. Thread-1 measurements inline (reproducible, seeds 39001–40508).
