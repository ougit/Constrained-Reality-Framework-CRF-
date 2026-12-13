# ZC152 session results — "The Space the Instrument Cannot Type"
## Verdicts against pre-committed conditions (probe: zc152_ppt_probe.py, canonical engine verbatim)

**Engine integrity (before anything):** real max|N|=0.00e+00; P2 global/factor
max dN = 1.33e-15 — identical to ZC150's recorded values. Canonical confirmed.

---

## KQ0 — kinematic existence: **PASSES, by explicit construction**
- Pure product controls: max|Neg| = 7.8e-16, max|CCNR−1| = 8.9e-16 (exact).
- **Bound-entangled states exist on the T-canonical 3⊗5 cut** (dim 15 > 6;
  vanishes at 2⊗2/2⊗3 — structural discriminator, not value-match).
  Embedded Horodecki σ_a family, engine's own negativity + new CCNR:

  | a | Neg | CCNR | region |
  |---|-----|------|--------|
  | 2.5 | 0.0000 | 0.9524 | separable (control ≤1 ✓) |
  | 3.2 | 0.0000 | **1.0297** | **PPT yet entangled — certified** |
  | 3.6 | 0.0000 | **1.0924** | **PPT yet entangled — certified** |
  | 4.0 | 0.0000 | **1.1567** | **PPT yet entangled — certified** |
  | 4.5 | 0.0469 | 1.2381 | NPT (control ✓) |

  Tiles UPB state: Neg = 0.0000, CCNR = **1.0874** — certified.
- **GAP-ZC131-01's edge is real, nonempty, and now has a working lamp**:
  the realignment/CCNR functional certifies into the negativity-blind region
  on the CRF cut, machine-verified.

## KQ1 — instrument controls: **ALL PASS** (product =1 exact; 200 random
separable mixtures max CCNR = 1.0000; max-ent rank-3 gives Neg=1.0000,
CCNR=3.0000 — theory exact).

## KQ2/KQ3 — the verdict pair (paired per-seed, seed-level 3σ, fr ∈ {0.1,0.4})
Raw result: **KQ3-B fired on all four observables at both fire rates**
(fr=0.1: excessT +0.2219±0.0046, dCCNR +0.4363±0.0109, dNeg +0.1220±0.0055,
dλmin −0.0741±0.0029; fr=0.4 same signs, smaller).

## KQ3-C — attribution panel (pre-committed, unconditional): **REDIRECTS**
- K_ALIGN = 0, fr = 0.1: deformation **identical** to K = 0.5
  (excessT +0.2216 vs +0.2219) — **the coupling contributes nothing**.
- fr = 0.9: all observables null (engine mean|offdiag| 0.00549 = null 0.00551).
- Suspect: correlation time — paired design equalized n but not n_eff.

## KQ3-D — window-scaling discriminator (pre-committed before run):
**ARTIFACT verdict fires**
fr = 0.1, W ∈ {100, 400, 1600}, both K values:

| W | excessT (K=.5 / K=0) | dCCNR (K=.5 / K=0) | dNeg (K=.5 / K=0) |
|---|---|---|---|
| 100 | +0.2219 / +0.2216 | +0.4363 / +0.4352 | +0.1220 / +0.1215 |
| 400 | +0.1260 / +0.1252 | +0.2110 / +0.2097 | +0.0154 / +0.0154 |
| 1600 | +0.0683 / +0.0677 | +0.1009 / +0.1004 | **+0.00002 [null] / +0.00004 [null]** |

- dNeg decays to exact null (×6000): **the ensemble-level NPT entanglement was
  pure finite-window artifact.**
- excessT/dCCNR decay ≥3× consistent with continued ~1/√W washout; no plateau
  established; **K = 0 ≡ K = 0.5 at every scale** — whatever residue remains at
  finite W is mixing-rate structure, not coupling and not selection.

---

## Session verdict (tiers strict)

1. **KQ3-A stands at the true-stationary level, now at multi-instrument
   strength (OBS):** ZC150/151's structureless verdict survives (a) a
   PT-independent instrument (CCNR), (b) the ensemble object ρ̄ the scalar
   instruments could not type, (c) a bound-entanglement-capable certifier.
   The canonical realized dynamics does not populate the negativity-blind
   sector: within numerical reach, the stationary measure is structureless
   in the missing space too.
2. **FIND (Gift, HYP): the missing space is real and certified on the CRF
   cut.** Bound entanglement exists on 3⊗5 because the gauge puts the cut
   beyond the Peres–Horodecki sufficiency dims (2⊗2, 2⊗3) — and CCNR
   certifies it (σ_a band + Tiles, all detected). GAP-ZC131-01 gains its
   first instrument AND its first dynamical population datum.
3. **FIND-ZC150-02 sharpened (third clause added):** the generative law's
   signature is a deformation of induced ρ̄ that (i) survives window-scaling,
   (ii) is not attributable to mixing time, (iii) lives toward the PPT cone
   the per-state instruments cannot type. An operational three-clause
   falsifier — any candidate law can now be killed or crowned in one probe.
4. **PM-ZC152-01 (scar, kept):** paired-n design without paired n_eff
   produced a 40σ false deformation (false ensemble-NPT included); caught by
   the pre-committed attribution + scaling panels within the session
   (PWA-24 fired and caught). Reversed face of PM-ZC151-01: autocorrelation
   as structure-creator, not error-understater.
5. **Type-blindness demonstrated live (OBS):** the same runs match the
   structureless measure at scalar level while showing 40σ apparent
   structure at ρ̄ level — the two instrument classes read different
   spaces. The channel a selector could hide in is real; it now has a lamp
   and a burglar alarm.

**E4 honesty:** still single ENGINE. Multi-instrument ≠ multi-domain; all
new units capped at OBS/HYP. Over-weld guard held: GAP-ZC131-01 and
GAP-ZC142-01 are stated as intersecting at the PPT cone of ρ̄ (OBS), not
identified.

**Forward routes:** (α) second-domain candidate for the deformation
signature: Part P certification data / a formally independent engine;
(β) the ZC152 paper (this record + KQ files as source); (γ) BUG-BARAMI-
COLLISION still the only OPEN bug.

*Recorded 3 July 2026. Probe and kill-condition files accompany this record.*
