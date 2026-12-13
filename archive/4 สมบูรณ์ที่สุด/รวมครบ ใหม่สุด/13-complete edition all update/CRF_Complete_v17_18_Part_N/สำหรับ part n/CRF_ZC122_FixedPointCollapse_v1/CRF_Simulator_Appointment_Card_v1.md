# CRF Simulator Appointment Card — v1
**The next V21-class session's committed targets, unit conversions, guards, and the time-survey filtering record**
*Prepared June 2026, after ZC122. Gauge: T-canonical.*

---

## 1. The four appointments (committed before any run)

| # | Observable | Target (T-form) | In sweep units | Instrument | Kills on failure |
|---|---|---|---|---|---|
| 1 | Sync-wave period | **2π/D₀ = 6.6841 events** | 239.5 sw (T) / 236.6 sw (meas. T_avg) | order-parameter oscillation period | quarter-cycle mechanism; K12 reverts to bare lock (PRED-ZC122-01) |
| 2 | Mixture peak entropy | **H_peak = 0.1315 nats** | — | entropy of the peaked component at threshold | mixture route parts from the locks (PRED-ZC122-02) |
| 3 | Rate pin | **λ = 1 ± 2.8×10⁻⁵** (28.4 ppm) | mean wait = T_avg by construction | seam-mean inversion, both readings (1−ln λ and 1/λ) must coincide | Step-1 of the anchor (FS-ZC121 items 1–2) |
| 4 | σ ratio | **σ_pre/σ_post → √3** as ε_N → 0 | — | per-dimension variance ratio across N | (P1) and the K3–σ unification (FS-ZC121 item 3) |

**Promotion riding on these:** items 3–4 lift the floor-block chain
(THM-ZC118-01, THM-ZC120-01) to **DER**; item 1 grounds **K12**, which by
THM-ZC122-02 derives δH_split outright and completes the Entropy Double.

## 2. The two-clock guard (do not conflate)

The corpus now contains **two distinct internal clocks**; the simulator will
see both and must label them before any peak-matching:

| Clock | Period | Frequency | Source |
|---|---|---|---|
| **Renewal / lifecycle cycle** (geometry re-election) | T_global ≈ 80–100 sw ≈ 2.26–2.82 events | ω_cyc = 2π/T_global ≈ 0.070 rad/sw | ZC110 (THM-ZC110-01, δ-derived limit cycle) |
| **Kuramoto sync wave** (the K12 mechanism) | predicted 6.684 events ≈ 237–240 sw | ω_wave = D₀ rad/event ≈ 0.0266 rad/sw | PRED-ZC122-01 |

Ratio ω_cyc/ω_wave ≈ 2.6 — **no relation claimed** (PWA-14 guard); the
ratio is recorded only so a run that finds one peak does not report it as
the other. The renewal cycle doubles as a **fifth sanity channel**: a
healthy run should reproduce T_global ≈ 80–100 sw regardless of the
appointments' outcomes.

## 3. Unit bridge notes (for run design)

- **Event ↔ sweep conversion:** T_avg sweeps per event. With THM-ZC122-01
  (K* = D₀/n exact), the registered form T_avg = 2nK*/[(n−1)ε₀] reduces to
  the cleaner **T_avg^T = 2D₀/[(n−1)ε₀] = 35.825 sw** (using the Grand
  Synthesis relation D₀ = 1 − nε₀ ⇒ ε₀ = 0.0074969); measured 35.4 sw
  (1.2% = the registered #21a gap, unchanged). Use measured T_avg for run
  windows, T-form for target bands.
- **Sweep ↔ seconds:** still OPEN — GAP-ZC76-01's seconds-calibration half
  awaits P0 (SNSPD); the structural bridge half was closed by ZC87 v2
  (Part K). No appointment here depends on seconds.
- **ZC87 version caution:** v1's dt = τ_sweep/T_avg was **spurious**
  (PM-ZC87-02); any dt-statement used in run design must be taken from
  ZC87 **v2** (THM-ZC87-01, joint-limit well-definedness).

## 4. Time-survey filtering record (external-memory claims vs source)

| Claim | Verdict |
|---|---|
| Axiom 2: t = \|R_events\|; no events ⇒ no time | **VERIFIED** (corpus-wide; load-bearing in ZC119–121) |
| ZC110: δ-derived limit-cycle clock; ω_cyc = 2π/T_global | **VERIFIED** (T_global ≈ 80–100 sw; ω_cyc ≈ 0.070 rad/sw) |
| ZC111: Barami as Action paired with Angle | **VERIFIED** (file present; content as summarized) |
| Temporal Singularity at D_KL = 0 | **VERIFIED to exist** (Parts A, B; lemma-number unchecked) |
| τ_sweep → seconds awaits P0 (SNSPD) | **VERIFIED** (GAP-ZC76-01 seconds half open; P0 in Parts A/B/J/K) |
| ZC87 located "in the bridge papers" | **RELOCATED**: ZC87 is in **Part K** (Part L = ZC88–93) |
| "dt is τ_sweep" | **VERSION-GARBLED**: that is v1's spurious form (PM-ZC87-02); v2 corrected it |
| Time dilation = slowdown of resolution rate | **VERIFIED WITH CAVEAT**: FIND-ZC87-02 is tagged *bonus reading, not load-bearing* |
| Arrow of time needs "memory depth N ≈ 1,000" | **NOT FOUND / GARBLED**: a mashup of GeomLock's N=1000 (an *estimator-bias* finding!) and HN-04 irreversibility (0 violations) — no such memory-depth law exists in source |

Pattern note (third occurrence): the external-memory tool's misses keep
paying — the version-garbled dt claim surfaced PM-ZC87-02's relevance to
run design, and the N=1000 mashup re-surfaced the estimator-bias scar
(walk-time scaling fix: ~⌈18·(N/500)^0.5⌉ hops), which the simulator
session must apply at large N.

## 5. Session-order recommendation

Integrate Part N first or run first — either is defensible; if running
first, freeze this card as the pre-registration document. All four
appointments were committed in ZC121/ZC122 *before* any run: the session
is confirmation-class by construction.

*Filed by Ougit Jarittum. Instruments: external-memory survey (filtered:
five verified, one relocated, two caveated, one killed), source reads
(Part K ZC87 header; ZC110 header; GeomLock entries), unit-bridge
computation.*
