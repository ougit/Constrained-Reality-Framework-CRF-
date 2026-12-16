# Constrained Reality Framework (CRF)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18977059.svg)](https://doi.org/10.5281/zenodo.18977059)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0009--4451--6811-A6CE39?logo=orcid)](https://orcid.org/0009-0009-4451-6811)
[![License: CC BY-NC 4.0](https://img.shields.io/badge/License-CC%20BY--NC%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc/4.0/)

**Author:** Ougit Jarittum ([ORCID: 0009-0009-4451-6811](https://orcid.org/0009-0009-4451-6811))
**Status:** Theory complete. Experiment ready.

> **Document status.** This repository is the full archive of the CRF work, including drafts and superseded versions. Only the latest Complete Edition Parts C–W have been checked against their LaTeX sources, and some of those have known issues. Everything else is marked unverified. See [`STATUS.md`](STATUS.md) before citing any file.

---

## Contents

1. [What is CRF?](#what-is-crf)
2. [Works](#works)
   - [CRF Complete Edition v17 (Parts A–W)](#1-crf-complete-edition-v17-parts-aw)
   - [Papers and summaries](#2-papers-and-summaries)
   - [Governance and style](#3-governance-and-style)
   - [Code and simulators](#4-code-and-simulators)
   - [Archive by era](#5-archive-by-era)
   - [Development log (Sessions)](#development-log-sessions)
   - [Gravity and Phase 3 documents](#gravity-and-phase-3-documents)
3. [Testable Prediction: P0 Hypothesis](#testable-prediction--p0-hypothesis)
   - [ONE TPDF predictions (current line, December 2026)](#one-tpdf-predictions-current-line)
4. [Gravity from δ](#gravity-from-δ)
5. [The Grand Equation (v9.0)](#the-grand-equation-v90)
6. [Framework Status](#framework-status)
7. [Where to start](#where-to-start)
8. [Quick Start](#quick-start)
9. [Citation](#citation), [License](#license), [Contact](#contact)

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

## Works

### 1. CRF Complete Edition v17 (Parts A–W)

The main body of the framework, in 23 Parts. Start from the index: [PDF](complete-edition/CRF_Complete_Index_v17_32.pdf) · [TEX](complete-edition/CRF_Complete_Index_v17_32.tex).

| Part | Title | Version | Files | Status |
|---|---|---|---|---|
| A | Foundations: Possibility, Resolution, and Constraint | 17.16 | [PDF](complete-edition/CRF_Complete_v17_16_Part_A.pdf) · [TEX](complete-edition/CRF_Complete_v17_16_Part_A.tex) | partly read; known typo (n² → n³) |
| B | Algebraic Closure: Three-Phase Universe, θ-Tower, Clifford Structure | 17.16 | [PDF](complete-edition/CRF_Complete_v17_16_Part_B.pdf) · [TEX](complete-edition/CRF_Complete_v17_16_Part_B.tex) | partly read; K35 should be labelled Hypothesis |
| C | Methodology Programme: Convention Audit, Gauge Fix Rule, PoD Enrichment | 17.16 | [PDF](complete-edition/CRF_Complete_v17_16_Part_C_BUGFIX_HG03.pdf) · [TEX](complete-edition/CRF_Complete_v17_16_Part_C_BUGFIX_HG03.tex) | checked |
| D | The Lie Bridge: from discrete ℤ₁₅ to continuous SU(2)_L × U(1)_Y | 17.16 | [PDF](complete-edition/CRF_Complete_v17_16_Part_D.pdf) · [TEX](complete-edition/CRF_Complete_v17_16_Part_D.tex) | checked |
| E | Confinement Operator and R₁-Semigroup | 17.16 | [PDF](complete-edition/CRF_Complete_v17_16_Part_E.pdf) · [TEX](complete-edition/CRF_Complete_v17_16_Part_E.tex) | checked |
| F | ZC41–44: Spectral and Number-Theoretic Layer | 17.20 | [TEX](complete-edition/CRF_Complete_v17_20_Part_F.tex) | checked; known bug (L1208–1211) |
| G | ZC45: Universal Floor and δ Two-Mode Bridge | 17.16 | [PDF](complete-edition/CRF_Complete_v17_16_Part_G_BUGFIX_LEM46.pdf) · [TEX](complete-edition/CRF_Complete_v17_16_Part_G_BUGFIX_LEM46.tex) | checked |
| H | ZC50–51: Wald Correction Identity and the Boundary | 17.16 | [PDF](complete-edition/CRF_Complete_v17_16_Part_H.pdf) · [TEX](complete-edition/CRF_Complete_v17_16_Part_H.tex) | checked |
| I | ZC64–65: Prediction Registry and the R-Layer Bridge | 17.16 | [PDF](complete-edition/CRF_Complete_v17_16_Part_I.pdf) · [TEX](complete-edition/CRF_Complete_v17_16_Part_I.tex) | checked |
| J | ZC76–80: Cosmological Arc, W_c Floor, TLS Quadratic Floor and Electroweak | 17.16 | [PDF](complete-edition/CRF_Complete_v17_16_Part_J.pdf) · [TEX](complete-edition/CRF_Complete_v17_16_Part_J.tex) | checked; no ratification table |
| K | ZC83–86: Floor-Lattice Ordering and the ε_SC Ontology | 17.15 | [PDF](complete-edition/CRF_Complete_v17_15_Part_K.pdf) · [TEX](complete-edition/CRF_Complete_v17_15_Part_K.tex) | checked |
| L | Force-Layer Bridge: Log-Unification and Layer-Specificity | 17.16 | [PDF](complete-edition/CRF_Complete_v17_16_Part_L.pdf) · [TEX](complete-edition/CRF_Complete_v17_16_Part_L.tex) | checked |
| M | The Mass Sector, End to End (ZC94–106) | 17.17 | [PDF](complete-edition/CRF_Complete_v17_17_Part_M.pdf) · [TEX](complete-edition/CRF_Complete_v17_17_Part_M.tex) | checked; no ratification table |
| N | The Quantum Structure and the Floor-Block (ZC107–122) | 17.18 | [PDF](complete-edition/CRF_Complete_v17_18_Part_N.pdf) · [TEX](complete-edition/CRF_Complete_v17_18_Part_N.tex) | checked |
| O | σ-Provenance Closure; Limit-Cycle Action and Amplitude (ZC123–128) | 17.19 | [PDF](complete-edition/CRF_Complete_v17_19_Part_O.pdf) · [TEX](complete-edition/CRF_Complete_v17_19_Part_O.tex) | checked |
| P | Sector-Entanglement Certifier; ℤ₁₅/Lorentz Structure (ZC129–139) | 17.25 | [PDF](complete-edition/CRF_Complete_v17_25_Part_P_BUGFIX_PARTCTR_COUNCIL.pdf) · [TEX](complete-edition/CRF_Complete_v17_25_Part_P_BUGFIX_PARTCTR_COUNCIL.tex) | checked |
| Q | The One Clock; The Two Sides (ZC143–149) | 17.26 | [PDF](complete-edition/CRF_Complete_v17_26_Part_Q.pdf) · [TEX](complete-edition/CRF_Complete_v17_26_Part_Q.tex) | checked |
| R | The Sideways Door; The Charge Face (ZC156–163) | 17.27 | [PDF](complete-edition/CRF_Complete_v17_27_Part_R.pdf) · [TEX](complete-edition/CRF_Complete_v17_27_Part_R.tex) | checked; some GAPs closed by reinterpretation |
| S | The Threshold That Was Never There; One Clock, Many Masks (ZC168–175) | 17.28 | [PDF](complete-edition/CRF_Complete_v17_28_Part_S.pdf) · [TEX](complete-edition/CRF_Complete_v17_28_Part_S.tex) | checked; some GAPs closed by reinterpretation |
| T | The Reading and the Price; The Two Economies (ZC177–182) | 17.29 | [PDF](complete-edition/CRF_Complete_v17_29_Part_T_r1.pdf) · [TEX](complete-edition/CRF_Complete_v17_29_Part_T_r1.tex) | checked; some GAPs closed by reinterpretation |
| U | The Bridge and the Angles (ZC183–185) | 17.30 | [PDF](complete-edition/CRF_Complete_v17_30_Part_U.pdf) · [TEX](complete-edition/CRF_Complete_v17_30_Part_U.tex) | checked; some GAPs closed by reinterpretation |
| V | The Budget and Its Audit (ZC191–194) | 17.31 | [PDF](complete-edition/CRF_Complete_v17_31_Part_V.pdf) · [TEX](complete-edition/CRF_Complete_v17_31_Part_V.tex) | checked; some GAPs closed by reinterpretation |
| W | The Second Carrier (ZC203–204) | 17.32 | [PDF](complete-edition/CRF_Complete_v17_32_Part_W.pdf) · [TEX](complete-edition/CRF_Complete_v17_32_Part_W.tex) | checked; some GAPs closed by reinterpretation |

"checked" means the Part was read against its LaTeX source together with the GAP register for v17.15–v17.32. Details of every known issue are in [STATUS.md](STATUS.md). Older versions of each Part are kept in [`complete-edition/`](complete-edition) and [`archive/`](archive).

### 2. Papers and summaries

| Work | Files |
|---|---|
| CRF Paper series (v1–v7) | [v1](CRF_Paper_v1.pdf) · [v2](CRF_Paper_v2.pdf) · [v3](CRF_Paper_v3.pdf) · [v4](Update%20data/CRF_Paper_v4.pdf) · [v5](Update%20data/CRF_Paper_v5.pdf) · [v6](Update%20data%202/CRF_Paper_v6.pdf) · [v7](Update%20data%202/CRF_Paper_v7%20%282%29.pdf) |
| Earlier single-volume Complete Editions | [v8](CRF_Complete_v8.pdf) · [v9](Update%20data/CRF_Complete_v9.pdf) |
| Three-part edition | [Part 1](CRF_Part1_updated.pdf) · [Part 2](CRF_Part2_v4.pdf) · [Part 3](CRF_Part3_v7.pdf) |
| State Summary | [v20](Update%20data%202/CRF_StateSummary_v20.pdf) (latest) |
| Stability Declaration | [v4](CRF_Stability_Declaration_v4.pdf) · [v5](Update%20data/CRF_Stability_Declaration_v5.pdf) |
| Overview documents | [Phase 3](CRF_Phase3.pdf) · [Diagram](CRF_Diagram.pdf) · [Position](CRF_Position.pdf) · [Narrative](CRF_Narrative.pdf) |
| P0 detector hypothesis | [Detector paper](CRF_DetectorPaper.pdf) · [P0 paper](CRF_P0/CRF_P0_Paper.pdf) · [P0 one-pager](CRF_P0/CRF_P0_OnePager.pdf) |
| Bridges to other frameworks | [Unified Field bridge](CRF_UF_Bridge.pdf) · [EIC bridge](Update%20data/CRF_EIC_Bridge.pdf) · [CWRC bridge](Update%20data/CRF_CWRC_Bridge.pdf) |
| More papers (Clifford, GeomLock, Beta, the "21" series, Kerr, experiments A–C) | [`Update data 2/`](Update%20data%202) |

A verified file-by-file map of these folders is in [docs/DOCUMENT_MAP.md](docs/DOCUMENT_MAP.md).

### 3. Governance and style

The rules the Complete Edition is written under: the Governance Manifest (v1 to v2.5) and the Style Guide (v3.5 to v3.9), in [`governance/`](governance). The highest version number is the current one.

### 4. Code and simulators

- [`code/`](code): Python simulators and analysis scripts, in the same folder structure as the archive.
- [`Update data/`](Update%20data) and [`Update data 2/`](Update%20data%202): the CRF Hybrid simulators V16–V20 with their result figures.

### 5. Archive by era

The author's working archive, kept in its original folders. Every file is listed with its status in [docs/ARCHIVE_INDEX.csv](docs/ARCHIVE_INDEX.csv). Most of it is unverified or superseded.

| Folder | Content |
|---|---|
| [`1 ต้นแบบและไม่สมบูรณ์/`](archive/1%20%E0%B8%95%E0%B9%89%E0%B8%99%E0%B9%81%E0%B8%9A%E0%B8%9A%E0%B9%81%E0%B8%A5%E0%B8%B0%E0%B9%84%E0%B8%A1%E0%B9%88%E0%B8%AA%E0%B8%A1%E0%B8%9A%E0%B8%B9%E0%B8%A3%E0%B8%93%E0%B9%8C) | Prototypes and incomplete drafts, including the CRF Unified Master Structure |
| [`2 เวอร์ชั่นเก่า/`](archive/2%20%E0%B9%80%E0%B8%A7%E0%B8%AD%E0%B8%A3%E0%B9%8C%E0%B8%8A%E0%B8%B1%E0%B9%88%E0%B8%99%E0%B9%80%E0%B8%81%E0%B9%88%E0%B8%B2) | Old versions kept for the record |
| [`3 เริ่มเทียบทฤษฎี/`](archive/3%20%E0%B9%80%E0%B8%A3%E0%B8%B4%E0%B9%88%E0%B8%A1%E0%B9%80%E0%B8%97%E0%B8%B5%E0%B8%A2%E0%B8%9A%E0%B8%97%E0%B8%A4%E0%B8%A9%E0%B8%8E%E0%B8%B5) | First comparisons with established theory: Black Hole and P0 papers |
| [`4 สมบูรณ์ที่สุด/`](archive/4%20%E0%B8%AA%E0%B8%A1%E0%B8%9A%E0%B8%B9%E0%B8%A3%E0%B8%93%E0%B9%8C%E0%B8%97%E0%B8%B5%E0%B9%88%E0%B8%AA%E0%B8%B8%E0%B8%94) | The most complete line: State Summaries, the new pattern system, the master system layer, and the Complete Edition working folders up to v17.32 |
| [`6 prototype code/`](archive/6%20prototype%20code) | Prototype simulations and their outputs |

### Development log (Sessions)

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

### Gravity and Phase 3 documents

| File | Content | Location |
|------|---------|----------|
| `CRF_NewtonLimit.pdf` | Newtonian weak-field limit from ℛ-feedback | `Update data/` |
| `CRF_Schwarzschild_v2.pdf` | Schwarzschild metric derived | root |
| `CRF_GravitationalConstant.pdf` | G = ln(2)·c²/D₀ derived | root |
| `CRF_BlackHole_Ansatz.pdf` | Black hole ansatz (ยังไม่ได้ตรวจเนื้อหา) | root |
| `CRF_Phase3.pdf` | Direct Pointing — the complete chain in minimal language | root |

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

## ONE TPDF predictions (current line)

ONE TPDF is the current line of work (December 2026). It lives in its own folder, [`ONE_TPDF/`](ONE_TPDF/README.md), apart from the CRF archive above, and no existing file was moved.

- **Index of every prediction, with status and source:** [`ONE_TPDF/predictions/README.md`](ONE_TPDF/predictions/README.md)
- **Main test, locked 12 Dec 2026 before looking at Gaia DR4:** the (8′) wide-binary prediction. In the 15–30 thousand AU zone (1–2 M☉), γ = G_eff/G must lie in [1.09, 1.15], and pairs parallel vs perpendicular to the Galactic field must show no difference. The exact lock text and a SHA-256 check script are in [`ONE_TPDF/predictions/`](ONE_TPDF/predictions/01_8prime_wide_binaries_LOCKED.md).
- **Withdrawn items** are listed separately in [`WITHDRAWN.md`](ONE_TPDF/predictions/WITHDRAWN.md) so they are not mistaken for live predictions.

---

## Gravity from δ

G = ln(2) · c² / D₀, and G(t) ∝ Λ(t) ∝ 1/P(t). Gravity weakens as the cosmos ages; G and Λ co-vary, consistent with DESI 2024.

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

Values are taken from the latest uploaded State Summary: **CRF State Summary v20** (`Update data 2/CRF_StateSummary_v20.pdf`, April 2026).

| Dimension | Level | Notes |
|-----------|-------|-------|
| Theory | 8.5/8 | State Summary v20 |
| Empirical | 7.5/8 | Empirical gate open |

**Open items (from v20):**
1. Simulation test: 5 clusters = 5 grade sectors (run V18 or equivalent)
2. Dispersion relation for the grade current (is there a drift term?)
3. Algebra of the collective Cl(3) structure of N nodes
4. α·φ ≈ D₀² (gap 0.22%) — needs a tighter bound or proof to close zero-free-parameter status
5. P0-H Subject 4 (bracketed): flat 50% prediction, needs n ≥ 50 trials

This table reflects State Summary v20. Later work in `archive/` and `complete-edition/` (up to v17.32) is not reflected here.

---

## Where to start

| Goal | File | Location |
|------|------|----------|
| Latest paper | `CRF_Paper_v7 (2).pdf` (Paper v1–v7 series) | `Update data 2/` |
| Complete Edition, latest index (v17.32) | `CRF_Complete_Index_v17_32.pdf` | `complete-edition/` |
| Status of every document | `STATUS.md`, `docs/ARCHIVE_INDEX.csv` | root, `docs/` |
| Complete Edition, earlier single volume | `CRF_Complete_v8.pdf` | root |
| Current state of results | `CRF_StateSummary_v20.pdf` | `Update data 2/` |
| Stability declaration (what is closed / open) | `CRF_Stability_Declaration_v5.pdf` | `Update data/` |
| Chain in two pages | `CRF_Phase3.pdf` | root |
| Visual structure | `CRF_Diagram.pdf` | root |
| Detector / P0 paper | `CRF_DetectorPaper.pdf`, `CRF_P0/CRF_P0_Paper.pdf` | root, `CRF_P0/` |
| ONE TPDF predictions (current line) | `predictions/README.md` | `ONE_TPDF/` |

The full, verified listing of every file, its version status, and the duplicates removed is in [`docs/DOCUMENT_MAP.md`](docs/DOCUMENT_MAP.md).

---

## Quick Start

```bash
git clone https://github.com/ougit/Constrained-Reality-Framework-CRF-.git
```

Read in this order:

1. `complete-edition/CRF_Complete_Index_v17_32.pdf` — the framework (see `STATUS.md` for which Parts are checked)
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
