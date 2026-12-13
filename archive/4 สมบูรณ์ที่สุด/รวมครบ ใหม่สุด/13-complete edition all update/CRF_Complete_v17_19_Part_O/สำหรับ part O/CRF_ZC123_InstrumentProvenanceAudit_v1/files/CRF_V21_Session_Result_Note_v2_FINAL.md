# CRF V21-Class Session — Result Note v2 (FINAL)
**All four appointments decided or formally voided · pipelines pre-frozen · gate bit-identical**
*June 2026 · Gauge: T-canonical · Pre-registration: CRF_Simulator_Appointment_Card_v1.md (frozen, never edited) · Supersedes Interim v1 (preserved as history)*

---

## 0. Chain of custody

Engine: user-supplied `CRF_Hybrid_V21_3.py`. **Validation gate: PASS,
bit-identical** to the archived audit (every K3/K12 row, every event count,
ds to all printed digits). V21.5 instrument overlay: **bit-identity TRUE**
vs base. Wave runs used the declared **ds-off economy amendment**
(statistically neutral; verified by common-window check: sw 200–2400 r-stats
of ds-off runs (0.244–0.358) match canonical (0.292–0.302)). All analysis
pipelines were frozen before their data existed.

## 1. Final verdicts

### Appointment 1 — sync-wave 2π/D₀ = 6.6841 events: **KILL CONDITION MET**

Deciding set 5 × 4800 sw (N=500; seeds 777/123/42/2024/31415):

- A real, significant order-parameter oscillation **was found** — pooled
  whitened-spectrum peak at **315.1 sw, MC p = 0.033** (permuted-increment
  null); single seed s777 carries W/base = 45, p < 0.003.
- Unit conversion under every available clock: 315.1 sw = **8.90 events**
  (card clock, T_avg = 35.4) or **4.18 events** (run's own measured clock,
  75.4 ± 0.2 sw — identical across all five seeds). **Neither equals 6.684.**
- The card's own sweep-unit band (236.6–239.5 sw): excess insignificant
  (mean W/base 3.37 vs band median 2.23).
- **Period is not universal**: with identical clocks across seeds, detected
  periods scatter 237 → 315 sw — incompatible with a fixed event-period law.

Per FS-ZC122 as committed: **PRED-ZC122-01 fails → the quarter-cycle
mechanism is dead → K12 reverts to bare lock; THM-ZC122-02's δH_split
derivation reverts to conditional status** (theorem untouched as a theorem).

*Scoping caveats (registered, not softening):* (i) the oscillatory regime is
the very-late era (sw > 2400), never measured by any corpus instrument;
(ii) two seeds show sub-significant structure at 237–244 sw (W/base 6.9–7.7,
p ≈ 0.44–0.50). Frontier re-openable only under an era-resolved theory of
the wave with a new pre-registration.

### Appointment 2 — H_peak: **VOID-BY-INSTRUMENT** (unchanged from v1)

Engine produces only the mixture **total** (H_a = 1.778–1.788 ✓, the
registered 0.58% gap unchanged). Per-event H_after at Crit is unimodal
(min 1.385 over 676 events); phase-split node entropies indistinguishable
(1.784 vs 1.762). The peaked/uniform decomposition (0.304 / 2.055, digamma)
is Born-model analytic bookkeeping with no engine population (**FIND-A**).
The pre-run H_unif fork stands (**FIND-B**): PRED-ZC122-02's 0.1315 traces
entirely to H_unif = ln 8 and has no home in either layer. **Erratum queued**
for ZC122 PRED-02's value spec.

### Appointment 3 — rate pin: **HOLDS**

Pooled 2153 Crit events, 3 seeds: seam = 1.72753 ± 0.00247 (−0.261% ±
0.142% vs √3) → **λ = 1 + (2.61 ± 1.42)×10⁻³** (unity at 1.8σ); readings
A (entropy) and B (σ) coincide to 3.4×10⁻⁶. FS-ZC121 items 1–2 satisfied at
this run's own bar. **FIND-C:** seam is an *era*-quantity — full-Crit homes
at √3 (−0.26%) while late burn-passed Crit drifts +4.47%.

### Appointment 4 — σ_pre/σ_post → √3: **VOID-BY-INSTRUMENT**

Operational referent hunted through *all* candidate readings before the
verdict (within-run per-sweep scatter; block-mean scatter; across-run
scatter; attractor membership):

- Within-run: **floor-limited on both sides of N***  — block-mean σ ≈
  walker floor at N=350 (0.045–0.093 vs floor ≈ 0.072–0.079) and at N=500
  (0.053–0.073 vs ≈ 0.070–0.076). Structural σ ≈ 0 throughout.
- Across-run: σ(run means) at N=350 (8 seeds) = **0.072** — 9× below
  GeomLock's σ_pre = 0.64.
- Attractor scan: GeomLock's pre-threshold bistability is between
  **d_s ≈ 1 (pre-geometric)** and **d_s ≈ 4 (3D-locked)** (Part B source).
  **10/10 pre-threshold V21.3 runs (N = 200–350) sit in the 3D-locked
  attractor (3.15–3.37); zero visits to d_s ≈ 1.**

Conclusion: the committed observable lives in **CRF_GeomLock_v4's**
instrument/protocol and is not instantiated by V21.3's estimator or
dynamics era. Appointment 4 is **undecidable in V21-class**; deciding it
requires either GeomLock_v4 itself (user's archive) or a re-instrumented,
newly pre-registered protocol.

### Fifth channel — clocks

N_fire(t) peak 61–67 sw ≈ C_act ~ 2·T_avg = 70.8 sw (Part A observable),
distinct from geometry-re-election T_global (80–100 sw, Part B observable,
not instrumented here). Two-clock guard held throughout; the corpus clock
registry now carries **four** labelled entries: C_act (~71 sw, confirmed
here), T_global (80–100 sw, Part B), late-era sync-desync oscillation
(237–315 sw, seed-dependent, discovered here), and the killed K12 wave
(was: 237–240 sw universal).

## 2. The session's structural finding

**Three of four appointments resolved into the same statement: the GI/analytic
layer and the V21-engine layer are different maps.** Mixture components
(appt 2), GeomLock bistability + two-regime σ (appt 4), and arguably the
era-restricted seam (FIND-C) all exist in protocols/eras/models that V21.3
does not instantiate — while V21.3's own observables (H_a total, K3/K12
locks, λ pin) reproduce cleanly. The corpus needs an explicit
**instrument-provenance column** on GI-tier entries: *which engine, which
estimator, which era certified this number.* (Proposed below as the session's
main council agendum.)

## 3. Scars (preserved; v1 scars PM-V21S-01/02/03 carried forward)

- **PM-V21S-04:** sigma recon round 1 saved only mean/std, no series — block
  analysis impossible; 9 minutes lost to rerun. Save raw series by default
  in any scatter-decomposition instrument.
- **PM-V21S-05 (near-miss):** the 315-sw peak briefly suggested
  "6.684 events under a 47-sw clock" — no measured clock in any run is
  47 sw (all are 75.4 ± 0.2). The lure was caught by demanding the clock be
  *measured, not solved-for*. (PWA-14 family; the killed appointment stays
  killed.)

## 4. Proposed registrations (council agenda, next sitting)

1. **K12 reversion** to bare lock (per pre-commitment); Entropy Double
   chain status rollback; δH_split derivation → conditional.
2. **Erratum ZC122/PRED-02** (H_unif = ln 8 → digamma fork; FIND-A/B).
3. **PWA-16 (candidate):** identity homes are eras, not regime labels (FIND-C).
4. **PWA-17 (candidate):** GI-tier numbers must carry instrument provenance
   (engine + estimator + era); cross-engine confirmation is a *new
   measurement*, not a lookup. (Generalizes this session's three voids/kills.)
5. **Clock registry** (four entries above) — bookkeeping only, no relations
   claimed.
6. **Late-era oscillation** (237–315 sw, seed-dependent, sync-desync,
   r swinging 0.07–1.0): new phenomenon, OBS-tier, instrument attached
   (whitened-spectrum pipeline). Candidate connection to ZC110 lifecycle at
   late era — *not claimed*, listed for future probing.

## 5. Promotion ledger (final, this session)

| Item | Status |
|---|---|
| Floor-block chain (THM-ZC118-01, THM-ZC120-01) | stays **DER-candidate** — appt 3 ✓ but appt 4 undecidable in V21-class; E4 deferral remains, now with a named path (GeomLock_v4 or re-instrumentation) |
| K12 | **reverted to bare lock** (appt 1 kill) |
| THM-ZC122-01 (K* = D₀/n) | untouched (theorem) |
| THM-ZC122-02 (δH_split derivation) | **conditional** (grounding killed) |
| PRED-ZC122-02 | **instrument-void**; erratum queued |
| FIND-ZC121-01 (rate pin) | **reinforced** at V21 precision |

*Filed by Ougit Jarittum. Deciding instruments: V21.3 (gate bit-identical),
V21.5 overlay (bit-identity verified), 5×4800-sw wave set (ds-off amendment,
common-window verified), 10-run pre-threshold attractor scan, 3×800-sw
event-level CSVs, Part B/N source reads. All pipelines frozen before data.*
