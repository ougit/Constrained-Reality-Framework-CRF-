# ZC187 Staging Note — GAP-ZC186-01 probe arc, session 1 (July 2026)

**Status: OBS-tier staging for the ZC187 paper. Nothing here is ledger state;
gap verdicts remain author-ratified-only. Instrument: canonical arm verbatim
V21.5/V23-flat (level A), mini-bridge PASS on this container (mean_neff exact
match, full budget); diagnostic arms are non-canonical probe-variants
(ZC153 align-off precedent), mechanism attribution only.**

All gates pre-committed before their runs (PWA-19); verdicts read once.
Seeds: calibration 33001–33008; confirmation + diagnostics fresh 34001–34008
(PWA-30). r0 recorded per run (DEF-ZC175-01). No constant matching (DEF-RN06).

---

## 1. The definition, calibrated and declared

ZC186's aligned-fraction criterion did not survive in source (probe code lost
with the prior session's container). Calibration scan over window family
w ∈ {π/12, π/8, π/6, π/4, π/3} on seeds 33001–8 shows the registered ZC186
residual curve (+0.044/+0.084/+0.125/+0.176/+0.188/+0.171/+0.091 at
r = 0.50..0.95) is **arithmetically impossible at w ≥ π/3** (von Mises ceiling)
and is reproduced at **w = π/8**. Declared definition for the arc: aligned ⇔
|θ| ≤ π/8 from the circular mean; levels r = 0.50, 0.575, 0.65, 0.725, 0.80,
0.875, 0.95 (±0.0375 bins); N=400, k=20, gain=32, count law.

## 2. OBS-ZC187-01 (proposed): the shape, reproduced on fresh seeds, per-sweep

Per-sweep residual Rs(r) = f_eng − f_vM (canonical arm, seeds 34001–8):

| r | 0.50 | 0.575 | 0.65 | 0.725 | 0.80 | 0.875 | 0.95 |
|---|---|---|---|---|---|---|---|
| Rs | +0.067 | +0.084 | +0.111 | +0.147 | +0.185 | +0.203 | +0.090 |
| ZC186 registered | +0.044 | +0.084 | +0.125 | +0.176 | +0.188 | +0.171 | +0.091 |

Positive at all 7 levels, interior peak (r=0.875). **Q1′ CONFIRM** under the
pre-committed gate. OBS-ZC186-02's phenomenon is real, reproducible, and now
carries a declared, portable definition.

## 3. OBS-ZC187-02 (proposed): genuine, not a pooling artifact

Per-sweep peak +0.203 vs pooled-bin peak +0.215 → ratio 0.944 > 0.7 →
**GENUINE** (pre-committed Q1″ gate). The sharpening lives inside single
snapshots; κ-mixing across an r-bin contributes ≤ 6% of the effect.

## 4. OBS-ZC187-03 (proposed): the shape is leptokurtic, not tail-trimmed

Window scan (calibration data): at w=π/12 the residual **rises monotonically
to +0.307 at r=0.95** (heavy core), while at w=π/3 the residual is **negative**
at high r (−0.020 at 0.95): mass beyond 60° *exceeds* von Mises. The engine's
phase distribution has a heavier core **and** a heavier far tail than von Mises
— leptokurtic — with the deficit in the shoulders. ZC186's mechanism prose
("firing trims the tail — a node that drifts too far is resolved back") is
therefore a candidate for a forward-correction of the same species as
BUG-ZC123-MECH-CLAUSE: the far tail is *fatter*, not trimmed, and (see §5)
firing accounts for at most about half the effect. OBS-ZC186-02 itself
(the observation) stands — reproduced above; only the mechanism clause is
touched. **Registered here as a proposed Forward-Correction for the author's
decision, not applied.**

## 5. OBS-ZC187-04 (proposed): mechanism decomposition — two channels of
comparable size, plus a deterministic floor

Peak per-sweep residual by arm (fresh seeds, same definition):

| arm | Rs_max | ratio to canonical | pre-committed reading |
|---|---|---|---|
| canonical | +0.203 | 1.00 | — |
| fire_off (no Born resolution) | +0.098 | 0.483 | INCONCLUSIVE (gate straddled) |
| weight_freeze (sweep-0 weights in phase law) | +0.082 | 0.404 | INCONCLUSIVE |
| both (frozen weights + no firing = **fully deterministic Φ flow**) | +0.095 | 0.467 | INCONCLUSIVE |

By the letter of the gates all three are INCONCLUSIVE (straddling 0.5) — and
that is itself the finding: **no single channel accounts for the shape, and no
ablation kills it.** Roughly half the sharpening survives in a fully
deterministic ω-free weighted-consensus transient with no stochastic input to
Φ whatsoever; the other half needs the stochastic churn (resolution events +
weight fluctuation, not additively separable at this resolution). Additional
structure: fire_off goes *negative* at low r (−0.017/−0.008) — the low-r part
of the sharpening is entirely firing-dependent; the peak region is not.

## 6. Q3 target (next sitting): the causes-first derivation

The deterministic floor is the tractable half. With frozen weights and no
firing, the linearised dynamics near sync are θ̇ = −c·L_w θ with L_w the
KL-kNN weighted-Laplacian; θ_i(t) = Σ_m c_m v_{m,i} e^{−λ_m t}. A
cross-section at fixed t is a **scale mixture across heterogeneous contraction
rates**, and scale mixtures are exactly leptokurtic relative to any
single-scale reference (the von Mises at matched r). Pre-registered derivation
path: predict Rs(r) for the deterministic arm from the spectrum/eigenvector
statistics of the frozen graph, no fit; gate to be pre-committed before the
computation (candidate: DER-CONFIRM if predicted Rs correlates > 0.8 with
measured across levels and predicts the peak level ±1 bin). The stochastic
half then becomes the *defined remainder* — and remains the candidate home
for a(N,g)'s bulk term (GAP-ZC172-01 link kept, not welded).

## 7. Scars this arc (for the register at next cut)

- **PM-ZC187-01**: first Q1 attempt ran at w=π/3 (arbitrary primary window)
  and returned INCONCLUSIVE for a phenomenon that is arithmetically invisible
  at that window (vM ceiling). Caught by checking the *feasibility* of the
  registered ZC186 values under the assumed definition before re-running.
  Discriminator: when reproducing a registered curve whose measurement
  definition is lost, first check which definitions could have produced those
  numbers at all; calibrate on one seed family, confirm on a fresh one.
- **PM-ZC187-02**: the probe's mini-bridge first FAILED because the early-stop
  (r>0.98×25) shortened the bridge run vs V21.5's fixed budget — an
  instrument-harness defect, not a dynamics defect (all budgets match exactly
  when sweep counts match). Fixed by running the bridge at full budget; gate
  correctly refused to read results until then (PWA-24 working as designed).

## Files
`zc187_shape_probe.py` (Q1/Q2 harness + gates), `zc187_confirm_probe.py`
(Q1′/Q1″/Q2 confirmation harness + gates), `zc187_window_calibration.json`,
`zc187_q1q2_residuals.json`, `zc187_confirm_raw.json`, `zc187_both_variant.json`,
`zc187_q1q2_runmeta.json`.
