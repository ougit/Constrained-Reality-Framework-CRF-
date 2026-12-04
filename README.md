# Constrained Reality Framework (CRF)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18977059.svg)](https://doi.org/10.5281/zenodo.18977059)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0009--4451--6811-A6CE39?logo=orcid)](https://orcid.org/0009-0009-4451-6811)
[![License: CC BY-NC 4.0](https://img.shields.io/badge/License-CC%20BY--NC%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc/4.0/)

**Author:** Ougit Jarittum ([ORCID: 0009-0009-4451-6811](https://orcid.org/0009-0009-4451-6811))
**Status:** Theory complete. Experiment ready.

---

## What is CRF?

The **Constrained Reality Framework** derives physical reality from a single primitive: **Distinction (δ)** — the condition that makes any state distinguishable from any other.

From δ alone, without additional axioms, CRF derives:

| Derived | Expression | Status |
|---------|-----------|--------|
| **Possibility Space** | P = δ(∅) | ✅ Proven |
| **Probability** | Pr(s) = δ-frequency | ✅ Proven |
| **Resolution** | ℛ: threshold crossing | ✅ Proven |
| **Time** | t = \|ℛ_events\| | ✅ Proven |
| **Constraint** | 𝒞 ≡ Pr(s\|𝒞) | ✅ Proven |
| **Threshold** | θ = 1 − e^(−D_KL/D₀) | ✅ Proven |
| **Born Rule** | \|⟨s\|ψ⟩\|² via Gleason's Theorem | ✅ Proven (Session 11) |
| **Schwarzschild Metric** | from non-linear ℛ-feedback | ✅ Proven |
| **Gravitational Constant** | G = ln(2)·c²/D₀ | ✅ Proven |
| **Einstein Equations** | T_μν = 𝒦(∂_μ𝒞 ⊗ ∂_ν𝒞 − ½g_μν(∂𝒞)²) | ✅ Complete |

---

## Testable Prediction — P0 Hypothesis

**CRF predicts:** a detector with more measurement history causes faster wave-function collapse.
**Standard QM predicts:** history is irrelevant (τ₁ = τ₂).

```
τ = τ₀ · exp(−κ · N_eff)
κ = k_B · ln(2) / H_material
N_eff = Σ ΔD_KL,i
```

**Experimental protocol:** SNSPD (NbN or WSi), 3-stage, ~10⁹ events. Zero free parameters.

**Possible directions:**
- Delayed-choice / single-photon interference with detectors of different "age" or complexity
- Weak measurement + post-selection protocols
- Correlation experiments comparing "veteran" vs newly initialized detectors

---

## Gravity from δ

G = ln(2) · c² / D₀, and G(t) ∝ Λ(t) ∝ 1/P(t). Gravity weakens as the cosmos ages; G and Λ co-vary, consistent with DESI 2024.

---

## Where to start

| Goal | File | Location |
|------|------|----------|
| Latest paper | `CRF_Paper_v7 (2).pdf` (Paper v1–v7 series) | `Update data 2/` |
| Complete Edition, latest index (v17.17) | `CRF_Complete_Index_v17_17.pdf` | `complete-edition/` |
| Complete Edition, earlier single volume | `CRF_Complete_v8.pdf` | root |
| Current state of results | `CRF_StateSummary_v20.pdf` | `Update data 2/` |
| Stability declaration (what is closed / open) | `CRF_Stability_Declaration_v5.pdf` | `Update data/` |
| Chain in two pages | `CRF_Phase3.pdf` | root |
| Visual structure | `CRF_Diagram.pdf` | root |
| Detector / P0 paper | `CRF_DetectorPaper.pdf`, `CRF_P0/CRF_P0_Paper.pdf` | root, `CRF_P0/` |

The full, verified listing of every file, its version status, and the duplicates removed is in [`docs/DOCUMENT_MAP.md`](docs/DOCUMENT_MAP.md).

---

## Development log (Sessions)

| File | Content |
|------|---------|
| `CRF_Session4.pdf` | θ derived from D_KL |
| `CRF_Session5.pdf` | 3D from SO(3), Newtonian limit, Identity |
| `CRF_Session6.pdf` | P0 complete, Black Hole Bridge |
| `CRF_Session7.pdf` | Informational Mechanics, Grand Equation v8.2 |
| `CRF_Session8.pdf` | α = ln(2), μ dynamics, Grand Equation v8.4 |
| `CRF_Session9.pdf` | Self-review, Lemmas 13–15, Co-creation |
| `CRF_Session10.pdf` | Critical reflection, f(D_KL) explicit, Born Rule bridge |
| `CRF_Session11.pdf` | Born Rule theorem, Synchronicity, Inevitability, Level 6 |

All in the repository root.

---

## Gravity and Phase 3 documents

| File | Content | Location |
|------|---------|----------|
| `CRF_NewtonLimit.pdf` | Newtonian weak-field limit from ℛ-feedback | `Update data/` |
| `CRF_Schwarzschild_v2.pdf` | Schwarzschild metric derived | root |
| `CRF_GravitationalConstant.pdf` | G = ln(2)·c²/D₀ derived | root |
| `CRF_BlackHole_Ansatz.pdf` | Black hole ansatz (ยังไม่ได้ตรวจเนื้อหา) | root |
| `CRF_Phase3.pdf` | Direct Pointing — the complete chain in minimal language | root |

---

## The Grand Equation (v9.0)

```
E_v9.0 = [Samsara] ⊕ [Barami] ⊗ [Dhamma] ⊗ [Sync^T]

         A(F(∇Pr(D(R(P)))))          — Physical/Mental World
       ⊕ δ_ind(W_max) · A_mass        — Independent Stability
       ⊗ Resonance(μ, D_KL)           — Transmission
       ⊗ Sync(D_KL,ij)^T              — Co-creation

At T = 1:  E_v9.0 = δ
```

---

## Framework Status

| Dimension | Level | Notes |
|-----------|-------|-------|
| Internal Consistency | 7.0/8 | All terms derived from δ |
| Mathematical Rigor | 6.0/8 | Born Rule theorem, Einstein equations |
| Predictive Power | 6.5/8 | P0 + G(t) + Λ(t) predictions |
| Empirical Grounding | 2.0/8 | Awaits P0 experiment |
| Cross-domain Coverage | 7.0/8 | QM + GR + Cosmology + Mind |
| **Overall** | **~6.5/8** | Gate to Level 7: P0 experiment |

---

## Quick Start

```bash
git clone https://github.com/ougit/Constrained-Reality-Framework-CRF-.git
```

Read in this order:

1. `CRF_Complete_v8.pdf` or `complete-edition/CRF_Complete_Index_v17_17.pdf` — the framework
2. `CRF_Phase3.pdf` — the chain in two pages
3. `CRF_Session11.pdf` — Born Rule, Synchronicity, Level 6
4. `CRF_Schwarzschild_v2.pdf` — gravity derivation

---

## Citation

Citation metadata is in [`CITATION.cff`](CITATION.cff).

Preferred form:
Jarittum, O. (2026). *Constrained Reality Framework (CRF)*. Zenodo. https://doi.org/10.5281/zenodo.18977059

---

## License

[Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)](https://creativecommons.org/licenses/by-nc/4.0/legalcode)

---

## Contact

- **Author**: Ougit Jarittum
- **Email**: ougit1759900@gmail.com
- **GitHub**: [ougit/Constrained-Reality-Framework-CRF-](https://github.com/ougit/Constrained-Reality-Framework-CRF-)
- **DOI**: https://doi.org/10.5281/zenodo.18977059

---

*δ does not stop anywhere. It does not start anywhere either. It simply operates — and everything follows.*
