# CRF V21-Class Session — Interim Result Note v1
**The four appointments at local statistics (3 seeds × 2400 sw + 3 × 800 sw event-level), with instrument audits**
*June 2026. Gauge: T-canonical. Pre-registration: CRF_Simulator_Appointment_Card_v1.md (frozen, unmodified).*

---

## 0. Validation gate — PASS (bit-identical)

V21.3 unmodified, N=500 seed=777, 800 sweeps, this machine vs archived audit:
every row identical to all printed digits — K3/K12 all four regimes, event
counts (252/676/3380/3266, total 7574), ds late (3.4119 ± 0.5357). The local
machine reproduces the user's machine **bit-for-bit** (same RNG path). No
instrument doubt survives the gate. V21.5 overlay verified **bit-identity
TRUE** vs base at equal seed (dynamics untouched; instruments are pure
functions of state).

## 1. Appointment readings

| # | Target (card, frozen) | Reading | Verdict |
|---|---|---|---|
| 1 | T_wave = 2π/D₀ = 6.6841 ev ≈ 236.6–239.5 sw | pooled wave-band point estimate **234.1 / 240.9 sw — inside band** — but Monte-Carlo p = 0.58 vs random-walk null (per-seed p = 0.25–0.48) | **UNDECIDED** — signal, if present, is below the random-walk noise floor at 3×2400 sw. Decision deferred to the external 5×4800-sw set (pre-registered same pipeline). NOT a kill: a kill requires a period found *elsewhere*; none was found anywhere. |
| 2 | H_peak = 0.1315 nats | **VOID-BY-INSTRUMENT** (see §2) — the engine does not instantiate the mixture's component decomposition; no measurable referent exists for *any* of the three pre-registered values (0.1315 / 0.2747 / 0.3040) | **NOT TESTABLE in V21-class as committed.** Mixture **total** H_a is reproduced: full-Crit per-event H_after mean = 1.7782 (s777) vs corpus 1.788 (0.55%) — the long-registered 0.58% gap, unchanged. |
| 3 | λ = 1 within the run's own error bar; both readings coincide | pooled over 2153 Crit events (3 seeds): seam = 1.72753 ± 0.00247 (−0.261% ± 0.142% vs √3) → **λ = 1 + (2.61 ± 1.42)×10⁻³ — unity at 1.8σ**; readings A/B coincide to 3.4×10⁻⁶ | **HOLDS at V21 precision** (~10⁻³; the corpus's 28.4 ppm pin is a corpus-consensus-level precision, not reachable from 2×10³ events). No drift detected. |
| 4 | σ_pre/σ_post → √3 as ε_N → 0 | — | **PENDING external multi-N program** (protocol corrected: across-seed scatter of run-mean d_s, 12 seeds/N; see §3). |
| 5th | T_global ≈ 80–100 sw (sanity) | N_fire(t) channel: clear spectral peak **61–67 sw** in 2 seeds (P/AR1 ≈ 3.1–3.2), 147 sw weak in 1; mean per-node wait (late window) = 70.8 sw | **CHANNEL IDENTIFICATION, not a miss.** Source check (ZC110 keybox): T_global 80–100 sw was measured on **geometry re-election (Part B protocol)** — a different observable than N_fire. Our 61–67 sw peak matches Part A's **C_act oscillation ~ 2·T_avg = 70.8 sw** within ~10%. The corpus now has a *third* labelled clock candidate; V21.5 did not instrument geometry re-election directly. Two-clock guard respected; no cross-reporting. |

## 2. Instrument-audit findings (the session's main physics yield)

**FIND-A (mixture referent).** Per-event H_after at Crit is **unimodal**
(mode ≈ 1.78–1.84; min over 676 events = 1.385) — no 0.30-entropy component,
no 2.05-entropy component, at any time. Node-level P entropy split by phase at
the f_II ≈ 0.147 lock window: Phase-II = 1.784 ± 0.010, Phase-I = 1.762 ±
0.011 — **entropically indistinguishable**. Conclusion: mixture #21's
peaked/uniform decomposition (H_p = 0.304, H_u = 2.0548, digamma) is a
**Born-model analytic layer**, not a population the V21 engine produces. Only
the mixture *total* H_a is an engine observable. PRED-ZC122-02 therefore needs
re-instrumentation before it can be confirmation-class; its "archived value"
clause is now answered: the archived value exists (0.3040, Part B #21 / TLS
v3) and is analytic, not measured.

**FIND-B (the H_unif fork, sharpened).** Pre-run flag confirmed: the ZC122
inversion's 0.1315 traces entirely to H_unif = ln 8; the corpus machinery's
own H_unif is 2.0548 (digamma), under which the same inversion gives 0.2747,
and the self-consistent archived component is 0.3040. Within digamma
machinery: (1−0.147)·2.0548 + 0.147·0.304 = 1.797 ≈ measured 1.78–1.79. The
T-ideal 0.1315 has no home in either the analytic layer or the engine.
→ Erratum candidate for ZC122's PRED-02 spec (value, not theorem; THM-ZC122-01/02 untouched).

**FIND-C (seam is an era-quantity).** Full-Crit seam = √3 within −0.26%
(pooled), but the *burn-passed-only* Crit sub-population (later Crit
recurrences) sits at +4.47%. K3's home is the **lock era**, not the Crit
label per se. Regime labels are not exchangeable with eras when extracting
identity constants (PWA-14 family; proposed as a PWA-16 candidate:
"identity homes are eras, not labels").

**FIND-D (r(t) is a random walk at quiet phase).** Post-lock order parameter
has increment autocorrelation r₁ ≈ 1.0; any wave detection must whiten by
first-difference and test against a permuted-increment null — the naive
autocorr/FFT instrument (V21.5 v1 analyze()) produced edge-pinned artifacts
and was discarded before any physics was read from it (PM-PROBE discipline
applied; scar recorded below).

## 3. Scars (preserved)

- **PM-V21S-01:** V21.5 analyze() v1 read I3 from a W0=150 window, excluding
  the lock era where K3 homes — seam came out +3.8…+5.3% and λ ≈ 0.95–0.96.
  Caught by cross-checking against the gate audit before any verdict.
  (Same family as PWA-14: the window selected a different population than the
  theorem's quantity.)
- **PM-V21S-02:** V21.5 analyze() v1 read I2 as post-lock population entropy
  (fII_pop = 1.0, "peaked" = everyone). Caught by the FALLBACK label the
  instrument was designed to emit.
- **PM-V21S-03 (operational):** 12 sigma runs launched before checking
  nproc = 1; killed to protect the appointment runs. pkill self-match
  footgun (pattern in own cmdline) cost two empty tool calls; fixed with
  bracket pattern.

## 4. What remains / external program

External package (`CRF_V21_external_run_pkg.zip`, repacked):
- **(A) I4 sigma profile** — N ∈ {125…1500} × 12 seeds, σ = across-seed
  scatter of run-mean late-window d_s; ratio across N* ≈ 503. Decides
  appointment 4.
- **(B) I1 long wave** — N=500 × 4800 sw × 5 seeds; same whitened +
  permuted-increment pipeline decides appointment 1.

Promotion status: **unchanged** — floor-block chain stays DER-candidate (E4
deferral requires appointments 3 *and* 4; 3 holds, 4 pending). K12 stays
Hypothesis (GI) (appointment 1 undecided). PRED-ZC122-02 reclassified
**instrument-void pending re-instrumentation** (FIND-A/B), with the H_unif
erratum queued.

*Filed by Ougit Jarittum. Instruments: V21.3 (gate, bit-identical), V21.5
overlay (bit-identity verified), event-level CSVs (3 × 800 sw), series NPZ
(3 × 2400 sw), Part B source reads (mixture #21, two-regime σ, GeomLock).*
