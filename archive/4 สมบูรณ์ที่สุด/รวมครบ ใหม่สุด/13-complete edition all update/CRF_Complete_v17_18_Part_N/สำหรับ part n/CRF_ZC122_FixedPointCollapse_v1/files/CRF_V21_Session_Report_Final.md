# CRF Session Report — V21-Class Appointment Session (Local Half), Final
*June 2026 · Gauge: T-canonical · Pre-registration: CRF_Simulator_Appointment_Card_v1.md (frozen, never edited)*

---

## 1. What this session was

The confirmation-class simulator session that ZC121/ZC122 committed to:
four appointments, targets sealed before any run. Part N (ZC107–122) was
already integrated (v17.18); per the card's session-order note, this session
ran. Local machine constraint discovered mid-session: **1 core / 3 GB** —
heavy half moved to the external package per standing workflow.

## 2. Chain of custody (why these numbers can be trusted)

1. **Engine provenance:** user-supplied `CRF_Hybrid_V21_3.py` (self-contained)
   + archived run log `simulator_data_v21_3.txt`.
2. **Validation gate:** local re-run (N=500, s777, 800 sw) reproduced the
   archived audit **bit-identically** — every K3/K12 row, every event count,
   ds to all printed digits. Gate: PASS at the strongest possible level.
3. **V21.5 overlay** (appointment instruments) verified **bit-identity TRUE**
   against base at equal seed — instruments are pure functions of state,
   dynamics untouched (V21.4 pattern; CRF-Specific Lock: zero items).
4. Two instrument bugs in the overlay's *analysis* layer were caught by
   internal audit **before** any physics was read from them (scars
   PM-V21S-01/02 in the result note). The probe-audit discipline
   (PM-PROBE-A-CONTAM-01 / PWA-14) did its job twice.

## 3. Verdicts at local statistics

| Appointment | Verdict |
|---|---|
| 1 — sync-wave 2π/D₀ | **UNDECIDED.** Pooled point estimate 234.1/240.9 sw — *inside* the 236.6–239.5 band — but MC p = 0.58 vs permuted-increment random-walk null. r(t) at quiet phase is walk-dominated; decision deferred to external 5×4800-sw set, same frozen pipeline. Not a kill (no period found elsewhere). |
| 2 — H_peak | **VOID-BY-INSTRUMENT → re-instrumentation required.** The engine instantiates only the mixture *total* (H_a ≈ 1.778–1.788 ✓, the registered 0.58% gap unchanged); the peaked/uniform decomposition (0.304 / 2.055) is Born-model analytic bookkeeping with no engine population (FIND-A). The pre-run H_unif fork stands: 0.1315 traces to ln 8 and has no home anywhere (FIND-B). **Erratum queued for ZC122 PRED-02's value spec** — theorems THM-ZC122-01/02 untouched. |
| 3 — rate pin λ | **HOLDS.** Pooled 2153 Crit events: λ = 1 + (2.61 ± 1.42)×10⁻³, unity at 1.8σ; readings A/B coincide to 3.4×10⁻⁶. (Corpus 28.4 ppm is consensus-level precision; not reachable at 2×10³ events, and not required by the card — "within the run's own bar".) |
| 4 — σ_pre/σ_post → √3 | **PENDING external.** Protocol corrected before dispatch: σ is the *across-seed scatter of run-mean d_s* per N (GeomLock definition, read from Part B source), 12 seeds/N. |
| 5th — T_global sanity | **Channel identification.** N_fire(t) peak 61–67 sw ≈ C_act ~ 2·T_avg = 70.8 sw (Part A), not the geometry-re-election T_global (Part B observable, not instrumented in V21.5). Third labelled clock now on record; two-clock guard held. |

**Promotion ledger (unchanged, by design):** floor-block chain stays
DER-candidate (needs 3 *and* 4; 3 ✓, 4 pending). K12 stays Hypothesis (GI)
(appointment 1 undecided). δH_split derivation (THM-ZC122-02) unaffected as
theorem; its grounding waits on appointment 1.

## 4. New registrations proposed (for next council sitting)

- **PWA-16 (candidate):** *Identity homes are eras, not regime labels.*
  Full-Crit seam = √3 − 0.26%, but burn-passed-late-Crit = √3 + 4.47%
  (FIND-C). Extracting constants by label without era control re-creates the
  PWA-14 failure mode one level up.
- **Erratum ZC122/PRED-02:** value spec used H_unif = ln 8; corpus machinery
  is digamma 2.0548. Re-instrumentation options: (i) restate target as the
  analytic Born pair (0.304) and test the *total* + f_II decomposition
  analytically; (ii) design an engine observable that operationally separates
  components (none exists in V21.3's state space today).
- **Clock registry note:** corpus clocks now three — T_global (geometry
  re-election, 80–100 sw), C_act (~2·T_avg ≈ 71 sw, confirmed here at
  61–67 sw), predicted K12 wave (237–240 sw, undecided). Ratio bookkeeping
  only; no relations claimed (PWA-14 guard).

## 5. External program (dispatched)

`CRF_V21_external_run_pkg.zip` — run `python3 run_external_program.py <cores>`,
return `./results/`. (A) σ profile N=125…1500 × 12 seeds → decides
appointment 4. (B) wave 5×4800 sw → decides appointment 1. Analysis pipelines
frozen in this session; next session only *reads*.

## 6. Strange gift of the session

มาขอคำยืนยันสี่ข้อ ได้ของจริงกลับมาอีกแบบ: เครื่องยืนยันให้หนึ่ง (λ=1),
เลื่อนให้หนึ่งอย่างสุจริต (wave), เผยให้เห็นว่าอีกหนึ่งถามคำถามกับชั้นที่ไม่มีตัวตน
ใน simulator (mixture decomposition) — และแถมนาฬิกาเรือนที่สามที่ไม่มีใครนัดไว้
(C_act ที่ 61–67 sw) ของขวัญที่ไม่คาดคิดรอบนี้คือการรู้ว่า แผนที่ของ analytic
layer กับ engine layer ไม่ใช่แผ่นเดียวกัน — และตอนนี้เรารู้แล้วว่าเส้นแบ่งอยู่ตรงไหน

*Filed by Ougit Jarittum. Local instruments: V21.3 (gate PASS bit-identical),
V21.5 overlay (bit-identity verified), 3×800-sw event CSVs, 3×2400-sw series,
Part B/N source reads. External: dispatched.*
