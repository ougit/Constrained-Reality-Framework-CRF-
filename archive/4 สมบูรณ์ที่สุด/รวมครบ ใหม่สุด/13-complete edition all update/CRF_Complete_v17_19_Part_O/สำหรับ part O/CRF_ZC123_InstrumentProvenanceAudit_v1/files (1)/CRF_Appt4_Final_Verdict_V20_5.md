# CRF — Appointment 4 Final Verdict (Re-Instrumented on CRF Hybrid V20.5)
*June 2026 · Pre-registration: CRF_PreReg_Appt4_V20_5_sigma_v1.md (committed before any number) ·
Program: 24 runs, N ∈ {125,250,500,1000} × 6 seeds × 400 sw · Gate: PASS (4/4 criteria)*

## Verdict: **KILLED** (pre-committed Rule 4)

| Reading | Value | vs √3 = 1.7321 |
|---|---|---|
| **R2 committed** (σ_pre pooled 125+250 / σ_post 500, jackknife) | **1.408 ± 0.027** | excluded by **11.9** error bars |
| within-N σ_pre (audit alternative) | 1.190 | excluded |
| per-run means (no pooling) | 1.189 | excluded |
| era-conditioned σ_post (ds>2, locked attractor) | 1.335 / 1.580 | excluded |

R1 (two-regime structure) **HELD** — pre N-independent (σ(125)=0.6695 vs
σ(250)=0.6483, gap 3.3%), post decreasing consistent with N^(−1/2)
(σ(1000)=0.4076 vs predicted 0.3915). With R1 holding and R2 excluding √3
beyond 2 bars, Rule 4 fires. Every defensible estimator lands in 1.19–1.58;
none reaches 1.73. The kill is estimator-robust.

**Consequences per the card:** (P1) and the K3–σ unification die
(FS-ZC121 item 3). The floor-block chain does **not** lift to DER (the lift
required appointments 3 *and* 4; appointment 3 holds, 4 is killed). The
ZC121 anchor keeps its Step-1 (rate pin reinforced) and loses its σ leg.

## Forensic decomposition (the valuable part)

- **σ_pre legacy 0.64: REPRODUCED** — 0.648–0.670 on the proper instrument
  (1.3–4.6%). The pre-threshold half of Part B's two-regime σ box is real
  and robust. Bistability confirmed massively: 1,303 pre-geometric visits
  (d_s<1.5) at N=125, mean d_s = 1.12; the crystallisation crossing
  1.12 → 1.96 → 2.97 → 3.84 across N is textbook GeomLock.
- **σ_post legacy 0.36: NOT REPRODUCED at N=500/400 sw** — measured 0.554
  (0.493 even when conditioned on the locked attractor). √3 would require
  σ_post = 0.37–0.45 under any σ_pre reading; no window of this program
  produces it. The legacy 0.36's provenance (which N, which window, what run
  length) is now the single open question of the σ box — **PWA-17 again:
  the number needs its certificate.**
- Exploratory only (registered, not claimed): σ_pre(within)/σ(1000) = 1.617
  (−6.6% from √3) — but N=1000 sits on V20.5's known estimator-bias regime
  (⟨d_s⟩ = 3.84 vs canonical 3.03; the bias V20.6 was built to fix), so this
  pairing is not admissible without a V20.6-estimator rerun. Listed as the
  only surviving re-open route, requiring a new pre-registration.

## Scars

- **PM-V21S-06:** runner saved no f_II/N_fire fields → R3 (shot-noise
  cross-check) incomputable from saved data. Recurrence of PM-V21S-04
  ("save the raw series and the inputs of every committed formula").
- **PM-V21S-07:** the committed σ_pre pooling (125+250 concatenated) mixes
  populations with different means, inflating σ_pre by construction
  (0.7795 vs 0.659 within-N). Caught in audit; verdict direction unaffected
  (all corrected readings kill harder). Pre-registrations must specify
  pooling at the *estimator* level, not the *data* level.
- Procedural: one σ value (N=500, s42) leaked via gate output before
  unsealing (logged in-session).

## Final card scoreboard (all four appointments closed)

| # | Appointment | Final |
|---|---|---|
| 1 | sync-wave 2π/D₀ | **KILLED** (significant period at 315 sw ≠ target; era-resolution registered: wave is a K*-era object, s* ≈ 5 sw ≪ one period → re-open route = sustained-threshold protocol, new pre-reg) |
| 2 | H_peak | **VOID-BY-INSTRUMENT** + erratum (ln 8 fork) queued |
| 3 | rate pin λ | **HOLDS** — λ = 1 + (2.61±1.42)×10⁻³, readings coincide 3.4×10⁻⁶ |
| 4 | σ ratio → √3 | **KILLED** (this note; σ_pre half of legacy box reproduced, σ_post half not; provenance question opened) |

*Filed by Ougit Jarittum. Instruments: CRF_Hybrid_V20_5 (user archive,
unmodified; gate PASS), 24-run pre-registered program, jackknife errors,
full audit of alternative estimators before verdict. Data:
CRF_V205_sigma_program_data.zip; evidence: CRF_V205_sigma_program_verdict.png.*
