# ZC173 PRE-COMMIT (PWA-19) — written before any probe output is seen
# Date: 2026-07-16 (session continuation of ZC171/ZC172 arc)
# Author: Ougit Jarittum. Engine: canonical V21.3 dynamics verbatim,
# measurement wrappers only. Governance: DEF-RN06 in force throughout.

## OBJECT

Post-hoc observations from the ZC172 suspect-8/decomp probes (recorded as
candidates, NOT promoted):

  (P1) tau_nl := t(r>0.9) − t(r>0.3) is flat in N (spread 3–20%) and scales
       ~1/K across gains; tau_nl·K ≈ 3.8 across the whole grid.
  (P2) The two-term form tau_total = tau_lin + c/K decomposes the GAP-ZC172-01
       drift into (a) an arithmetic term c·λ₂(N), sign and size explained by
       fixed-k geometry, and (b) a residual +0.138 drift in the LINEAR stage,
       opposite in sign, unexplained.

ZC173 tests whether P1 is a real invariant and whether P2's reframing of
GAP-ZC172-01 is forced by the data.

## KNOWN CONTAMINATION HAZARD (declared before running)

The stage boundary r = 0.3 is a hand-chosen constant — the same species as
the 0.19 that manufactured a fake two-face twice in ZC172 (PM-ZC172-02/-03)
and the count-level 3.0 that manufactured the 0.19-coincidence. Therefore
EVERY verdict below is gated on boundary-robustness: nothing counts as
CONFIRM unless it survives moving the cut.

## Q1 — Is tau_nl·K = const a real invariant?

Method: measure tau_nl at cuts r_cut ∈ {0.2, 0.3, 0.4}, gains {8, 16, 24, 32},
N {100, 200, 400}, 3 seeds. For each cut separately, compute
c(r_cut) = tau_nl·K per cell.

  CONFIRM-Q1 : within EACH cut, c is flat in N (spread < 15%) AND flat in
               gain (spread < 15%), 3 seeds. c may depend on r_cut (fine —
               the invariant is per-cut); N-flatness and 1/K-scaling must
               survive every cut.
  KILL-Q1    : N-flatness or 1/K-scaling holds at r_cut = 0.3 only
               → the "invariant" was the cut. Same disease, third instance.
               Record PM, close the candidate.
  AMBIGUOUS  : spreads 15–30% → report; do not name an invariant.

FORBIDDEN (DEF-RN06): matching c ≈ 3.8 (or any c(r_cut)) against ε₀, κ, D₀,
2.046, ln2, or any corpus constant. No welds. If a structural derivation of c
is wanted, it must run causes-first in a later paper.

## Q2 — Does the two-term form dissolve the arithmetic half of the drift?

Method: per cell, residual := (tau_total − c(r_cut)/K)·K·λ₂ = tau_lin·K·λ₂,
with c taken from Q1's grid mean (one number per cut, not per cell — no
per-cell tuning). Log-log slope of residual vs N, per gain, per cut.

  CONFIRM-Q2 : total-product slope is steep (≤ −0.25 at fixed gain) while the
               residual's slope is materially different and REPRODUCES the
               +0.10..+0.17 band seen post-hoc, across cuts and gains
               → the decomposition is forced; the (−) half of the drift is
               c·λ₂(N), closed by arithmetic + known fixed-k geometry.
  KILL-Q2    : residual slope ≈ total slope (within 0.05) at other cuts/gains
               → decomposition not forced; GAP-ZC172-01 stays as opened.

## Q3 — Suspect 9: is the linear-stage +drift the slow-mode spectral density?

Hypothesis (stated with its predicted sign BEFORE measurement): λ₂-only
relaxation underestimates tau_lin increasingly with N because the number of
slow Laplacian modes near λ₂ grows with N at fixed k. Multi-mode prediction:
tau_multi ∝ effective relaxation from the lowest m modes (weight 1/λ_i,
i = 2..m; m chosen by a FIXED spectral window λ_i < 2λ₂, not tuned).

  CONFIRM-Q3 : tau_lin·K·λ_eff (λ_eff from the fixed-window multi-mode sum)
               has |slope vs N| < 0.05 where the λ₂-only version has
               +0.10..+0.17, across ≥2 gains and ≥2 cuts
               → mechanism found; GAP-ZC172-01 item (b) closes.
  KILL-Q3    : multi-mode correction does not flatten (or overshoots sign)
               → spectral density is not it; suspect 9 dies; the residual
               stays open with one more exclusion on record.
  AMBIGUOUS  : flattens at one gain only → report.

Window rule fixed now: m = #{i : λ_i < 2·λ₂}. The factor 2 is declared here,
before data; it will NOT be adjusted after seeing results. If 2 fails and a
different factor would "work", that is a KILL with a note, not a retune.

## GAP-ZC172-01 STATUS LOGIC (decided now)

  If CONFIRM-Q1 + CONFIRM-Q2 + CONFIRM-Q3:
      GAP-ZC172-01 → CLOSED (proposed): drift = c·λ₂ arithmetic + slow-mode
      density, both mechanisms named and measured.
  If CONFIRM-Q1 + CONFIRM-Q2 + KILL-Q3:
      GAP-ZC172-01 → REFRAMED (proposed), per GAP-ZC116-01(a) precedent:
      from "what makes tau·K·λ₂ fall with N?"
      to   "what makes the LINEAR stage exceed single-mode diffusion with N
            (+0.10..+0.17), when the nonlinear stage is exactly c/K?"
  If KILL-Q1 or KILL-Q2:
      GAP-ZC172-01 stays OPENED as written in ZC172. The tau_nl candidate is
      recorded as a scar (a cut-manufactured pattern), species PM-ZC172-02.

## SCOPE / DISCIPLINE

- No engine modification. No per-cell tuning. All constants in mappings are
  declared in this file; any constant not declared here that appears in a
  probe is a PWA-24 violation and voids the run.
- phi_var, if measured, uses the corpus pooled estimator (PM-ZC171-05).
- All three questions run before any verdict is read (no peeking at Q1 to
  redesign Q3).
- Verdicts in the eventual ZC173 paper are PROPOSED pending ratification,
  as in ZC171/ZC172.
