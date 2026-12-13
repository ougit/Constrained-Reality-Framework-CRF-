# CRF — Appointment 4′ Outcome: VOID by Own Gate + The Irreproducibility Finding
*June 2026 · Pre-registration: CRF_PreReg_Appt4prime_converged_sigma_v1.md ·
Program: 18 runs (N∈{125,250,500} × 6 seeds × 1000 sw, burn-in 300) — completed 18/18*

## 1. Verdict: VOID (Rule 1, honored before reading R2′)

R3′ consistency gates, read first per pre-registration:

| Gate | Measured | Required | |
|---|---|---|---|
| ⟨d_s⟩(500, converged) | **3.0202** | 2.994 ± 0.15 | **PASS** |
| σ(500, converged) | **0.5657** | 0.358 ± 15% | **FAIL** |

Gate failed → no R2′ reading was taken as a claim. The converged-era ratio
question remains formally unanswered — but the gate failure itself produced
the session's sharpest finding.

## 2. The Irreproducibility Finding (forensics on the voided program)

Matched diagnostic: V20.5 (the extant file), N=500, **seed 42, 1000 sweeps** —
the exact run GeomLock v2 documents — compared window-by-window:

| Window | mean: ours / v2 | σ: ours / v2 |
|---|---|---|
| Full (0–1000) | 2.989 / 2.873 | 0.569 / 0.520 |
| Post-burn (300–1000) | 3.046 / 2.994 | **0.555 / 0.358** |
| Late (500–1000) | 3.057 / 2.963 | **0.553 / 0.285** |
| drift (300–900) | +0.00007 (R²=0.0004) / +0.00004 (R²=0.0003) | ✓ |

Plus the population check: six seeds at the converged window give σ =
0.554–0.575 (tight); v2's 0.358 is a >10σ outlier of that population —
not seed variance.

**Diagnosis.** The mean-pathway of the extant build reproduces the paper
everywhere (all window means, drift, all 400-sw statistics across all N,
the threshold crossing 1.09→2.01→2.99, σ_pre = 0.64–0.65). The
**σ-convergence pathway does not exist in this build**: our σ is flat across
windows while v2's falls 0.520→0.358→0.285 within the same run. Leading
mechanical hypothesis (unproven): the v2-era build's `ds_history` recorded a
smoothed/streak-averaged d_s (e.g., for the geometry-lock detector), whereas
the extant file records the raw per-sweep estimate — falling σ at constant
mean is the signature of progressive smoothing, not of dynamics. Direction
of vintage (which file is older) unknown.

## 3. Status consequences (council recommendations)

1. **Part B "Two-regime σ (0.64 pre / 0.36 post) — GI, Confirmed" → split:**
   - σ_pre = 0.64, N-independent, d_s≈1↔4 bistability: **Confirmed,
     reproduced** this session on the extant build (0.648–0.670; 1,303
     pre-geometric visits at N=125).
   - σ_post = 0.36: **Unreproduced — provenance alarm.** The value's
     generating instrument is not the extant V20.5 file; recovery of the
     original build (or its smoothing spec) is required before the number
     can be cited as measured.
   - Ratio → √3 (P1): reverts to **Open**. Killed in the matched-400-sw era
     (Appt 4: 1.408 ± 0.027); unmeasurable in the converged era on extant
     instruments (Appt 4′: void); the legacy 1.78 is a cross-era,
     cross-build quotient.
2. **PWA-17 (instrument provenance) escalates to its strongest form:** a
   GI-tier *Confirmed* number has been found whose instrument no longer
   exists as archived. Proposed corollary: GI-tier entries must archive
   the *exact build* (file hash) alongside engine+estimator+era.
3. Appointment 4 final scoreboard unchanged: **KILLED** (matched era), with
   the σ_post provenance alarm attached.

## 4. What would reopen this (registered, requires new pre-registration)
- Recovery of the v2-era V20.5 build (or its ds_history smoothing spec) from
  the user's archive → rerun Appt 4′ gates on it.
- Or: an analytic derivation of σ_post at the converged fixed point
  (TLS-class), making the simulator value moot.

## 5. Scars
- **PM-V21S-08:** Appt 4′ runner saved only the post-burn window
  (`ds_series` from sweep 300) — full-window forensics required one extra
  diagnostic run. Third recurrence of the save-everything lesson
  (PM-V21S-04, -06). Council should promote this from scar to rule:
  *committed programs archive the full raw series, unconditionally.*
- Operational (earlier this leg): foreground-queue timeout (missing `&`);
  resume recovered with zero loss.

*Filed by Ougit Jarittum. Honored gates: 1 (program void). Claims made: 0
from sealed readings; 1 irreproducibility finding from gate diagnostics.
Data: v205c/ (18 runs + full-series diagnostic), archived alongside.*
