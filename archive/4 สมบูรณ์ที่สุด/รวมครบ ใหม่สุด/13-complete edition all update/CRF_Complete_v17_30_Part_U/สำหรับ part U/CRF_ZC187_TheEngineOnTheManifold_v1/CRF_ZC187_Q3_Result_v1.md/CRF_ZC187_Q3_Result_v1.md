# ZC187 Q3 Result — GAP-ZC186-01 derivation attempt (July 2026, session 2)

**Status: OBS/derivation-attempt staging. The pre-committed derivation
KILLED; the post-mortem is the finding. Nothing here is ledger state.**

Pre-committed gate (PWA-19, written before any run, in
`zc187_q3_derivation.py` header): DER-CONFIRM iff corr(Rs_pred, Rs_meas) > 0.8
across 7 levels AND predicted peak within ±1 bin of measured (r=0.875).

---

## 1. Verdict: KILL (read once)

| level | 0.50 | 0.575 | 0.65 | 0.725 | 0.80 | 0.875 | 0.95 |
|---|---|---|---|---|---|---|---|
| Rs_meas (deterministic arm) | +0.001 | +0.006 | +0.018 | +0.034 | +0.064 | +0.082 | +0.045 |
| Rs_pred (frozen-spectrum scale mixture) | +0.022 | −0.012 | −0.028 | −0.027 | −0.018 | +0.003 | +0.025 |

corr(pred, meas) = **0.001**; predicted peak r=0.95 vs measured r=0.875.
**KILL** on the pre-committed gate. Per PM-ZC186-01 discipline: the failure
names a false assumption; it is data, not an occasion to tune.

## 2. Post-mortem — which assumption broke (four ablations)

The derivation had three stacked assumptions: (A) the leptokurtosis is a
linear Gaussian **scale mixture** over the frozen weighted-Laplacian spectrum;
(B) the mixture weights are uniform (p_m = 1/N); (C) near-sync small-angle
parametrisation of (r, f). The diagnosis chain:

1. **The phenomenon is real and single-snapshot.** Deterministic-arm θ at
   r≈0.875 has excess kurtosis **6.70** vs matched von Mises **0.56** (skew ≈ 0,
   symmetric). f-residual +0.149 in a single pooled snapshot — not a binning
   or pooling artifact. So OBS-ZC186-02 / OBS-ZC187-01 stand; the target is
   genuine leptokurtosis.

2. **The linear modal model does NOT reproduce it.** Drawing θ_i = Σ_m a_m
   v_{m,i} e^{−λ_m t} with a_m ~ IID Gaussian on the true frozen spectrum
   (399 modes, λ CV 0.281, 90 localised modes with participation < N/10) gives
   excess kurtosis **0.27** at r=0.875 — Gaussian, by CLT over ~399 modes.
   **Assumption A is false:** a linear scale mixture of this spectrum is *not*
   leptokurtic. The heterogeneity of contraction rates is real but insufficient;
   summing many modes Gaussianises.

3. **The leptokurtosis is path-dependent, not a state property of r.** Two
   initial conditions reaching the *same* r have different kurtosis:

   | r-bin | uniform IC | near-synced IC |
   |---|---|---|
   | 0.70–0.80 | +2.84 | — |
   | 0.85–0.95 | **+7.91** | **+0.20** |
   | 0.95–1.00 | +8.75 | +1.66 |

   Same dynamics, same r, opposite kurtosis. The heavy tails are manufactured
   by the **cold-start (uniform-phase) nonlinear coarsening transient**, not by
   the near-sync manifold the derivation linearised around. A system that starts
   already ordered never develops them.

4. **Nonlinearity contributes but is not the whole story.** At uniform IC,
   linearised drive (ΔΦ) gives kurtosis 3.75; full sin(ΔΦ) gives 6.53. The
   `sin` saturation roughly doubles the excess, but even the linearised cold
   transient is strongly leptokurtic (3.75 ≫ 0.27). The dominant source is the
   **uniform-IC transient history**; the sin nonlinearity amplifies it.

## 3. Corrected mechanism identification (for GAP-ZC186-01, replacing both
prior guesses)

- **v1 ZC186 prose** "firing trims the tail" — already corrected this session
  (ZC186 v2 Forward-Correction): far tail is *fatter*, and firing is ≤ ~half.
- **Q3 hypothesis** "linear scale mixture over the frozen spectrum" — **KILLED**
  here (corr 0.001).
- **What the data supports:** the sharper-than-Ott–Antonsen shape is the
  fingerprint of **nonlinear coarsening from a disordered (uniform-phase)
  initial condition** — a cold-start transient that leaves a heavy-tailed
  straggler population the near-sync (Ott–Antonsen/von Mises) theory is
  structurally blind to, because OA describes the *attracting manifold*, not the
  *approach* from far outside it. Firing (resolution) amplifies the low-r
  portion; the `sin` nonlinearity amplifies the peak; but the generator is the
  cold-start history. This is consistent with why the tail toll is constant in
  N (the transient shape is intensive) and why a(N,g) is strong-coupling and
  lives in the bulk (the coarsening is coupling-driven).

## 4. GAP-ZC186-01 status after this session

Narrowed, not closed. Restated: *derive the excess kurtosis of the cold-start
coarsening transient at fixed r* — a transient/initial-value problem, not a
manifold-deformation problem. The near-sync linearisation is the wrong tool
(proven here); the right frame is the nonlinear approach dynamics from
disorder. Candidate methods for next sitting: (i) self-consistent
mean-field for the phase-gap distribution during coarsening (Kuramoto cold-start
literature has heavy-tailed transients); (ii) measure kurtosis(r) collapse
across N and g to test intensivity before deriving. The a(N,g) bulk-term link
survives as a hypothesis (both are coupling-driven cold-transient objects),
not welded.

## 5. Scars this session

- **PM-ZC187-03**: the Q3 derivation linearised around the near-sync manifold to
  explain a residual that is generated *off* that manifold, during the approach
  from disorder. The KILL (corr 0.001) plus the IC-swap ablation (+7.91 vs +0.20
  at matched r) located the error precisely. Discriminator: before linearising
  around a fixed point to explain a distributional shape, test whether the shape
  is a property of the *state* (reproduced from any IC at that r) or of the
  *history* (IC-dependent); OA/von Mises reasoning is only licensed for the
  former. A path-dependent shape cannot be derived from the attractor's local
  spectrum.

## Files
`zc187_q3_derivation.py` (derivation + gate + KILL), `zc187_q3_result.json`.
Diagnosis ablations inline (IC-swap, linear-vs-sin, modal-model) — reproducible
from the seeds 34001–34008.
