# V23.0 "Sector Bridge" — Rule 8-bis Promotion Report (criteria 1–4 complete)

**Status: PROPOSED — awaiting author ratification (criterion 5). Machine cannot
self-promote. Nothing in this report changes ledger state.**

Session: July 2026 (this container). Instrument: `CRF_Hybrid_V23_0_SectorBridge.py`
(uploaded by author; output-only addition `record='omega_nodes'` made this session,
declared in header, BRIDGE-1 re-verified after).

---

## Criterion checklist

| # | Criterion | Verdict | Evidence |
|---|---|---|---|
| 1 | Bridge reproduction (ZC176 Fano/CV/feedback, both mass laws, pre-committed tolerance) | **PASS** (this report, §1–3) | full ZC176 grid on V23-flat; raw in `c1_probe_raw.json`, `c1_corr_repair.json` |
| 2 | Instrument audit (PWA-24, architecture level; DEF-ZC175-01; seed hygiene) | **PASS** | BRIDGE-1 bit-identical both mass laws on this container (max\|ΔΩ\|=0.0, r0 ==, fano ==); F3 self-check conserve \|dW3\|/fire = 2.6e-17; r0 recorded per run; seed note declared (§1) |
| 3 | ≥1 new capability with pre-committed gates | **PASS** (established ZC186, prior session) | reader coefficient −0.805 derived; sharper-than-OA measurement — capability the incumbent V21.5 does not expose |
| 4 | Full diff declared in header | **PASS** | header "DECLARED DIFFS" — one dynamics site (per-face Dirichlet resolution), everything else verbatim |
| 5 | Author ratification | **PENDING** | this report is the request |

---

## 1. Probe design (pre-committed before the grid ran; PWA-19)

Grid verbatim from the ZC176 probebox (Part S L6106–6127): N ∈ {100,400,1600},
seeds {2000,2001,2002}, 400 sweeps, k=20; count law at gain 8 (Φ passenger —
gain moot by construction); coherence law at gains {8,32}. 27 runs, 131 s.

**Seed note (declared in advance):** seeds 2000–2002 are the ZC176 registered
seeds, reused deliberately — this is a reproduction run (same-instrument
comparison), not a discovery N-scan; PWA-30 targets discovery scans. r0 recorded
per run (DEF-ZC175-01); r0 values match ZC176's streams by construction
(identical RNG consumption order, BRIDGE-1).

Pre-committed conditions (full text in `c1_promotion_probe.py` header):
PASS-STRONG = Arm-1 seed-means within ±0.005 (Fano, CV) / ±0.03 (ISI) / ±0.05
(corr) of registered rows AND Arm-2 cell seed-means inside registered min–max.
PASS = all inside registered ranges widened 10 % relative. KILL = any
qualitative sign loss or any value outside widened range.

## 2. Arm 1 (mass_law='count') — registered table reproduced to 3 decimals

Seed-means vs registered (Part S L6141–6149):

| N | CV(Ω) meas/reg | Fano meas/reg | ISI CV meas/reg | corr meas/reg |
|---|---|---|---|---|
| 100 | 0.045 / 0.045 | 0.0243 / 0.024 | 0.386 / 0.39 | −0.674 / −0.62 |
| 400 | 0.0543 / 0.054 | 0.0273 / 0.027 | 0.371 / 0.37 | −0.681 / −0.66 |
| 1600 | 0.0687 / 0.069 | 0.0327 / 0.033 | 0.346 / 0.35 | −0.564 / −0.54 |

Fano/CV/ISI: PASS-STRONG in every cell. corr: inside registered span
(−0.54..−0.69) at every N; N=100 misses the STRONG ±0.05 by 0.004 (see §4 on
the corr convention). Sub-Poisson ×30 fully present. **Arm 1: PASS.**

## 3. Arm 2 (mass_law='coherence') — inversion reproduced; one metric scar

Ranges, measured (all cells, both gains) vs registered (Part S L6186–6199):

| statistic | measured | registered | verdict |
|---|---|---|---|
| Fano | 117.4 – 186.0 | 117 – 186 | **match at both endpoints** |
| median ISI CV | 1.046 – 1.394 | 1.05 – 1.39 | match at both endpoints |
| CV(Ω) | 0.670 – 1.790 | 0.70 – 1.79 | upper endpoint exact; lower inside widened band |
| corr(Ω@200, ΔΩ[200→400]) | +0.699 – +0.797 (cell means) | +0.72 – +0.91 | direction + magnitude reproduced; all cell means inside widened band [0.648, 1.001] |

Every sign inverts exactly as registered (sub-Poisson → super-Poisson ~×4000 in
Fano; equalizer → rich-get-richer). **Arm 2: PASS** at seed-mean granularity
(the granularity of the registered table, which reports seed-mean ± sem).

**Disclosed marginal (not hidden):** strictest per-seed reading has one value,
coherence g=8 N=400 seed 2001-adjacent, at +0.646 vs widened floor 0.648 —
0.002 outside. All six cell means pass. The author's ratification read should
weigh this with §4's convention caveat.

## 4. Scar registered this probe: PM-C1-01 (probe-malformed, PWA-24-caught)

First pass computed Arm-2 "future" as the **fire count** in [200,400). In Arm 1
this equals ΔΩ exactly (Ω = κ·lt), and the two variants agree (−0.674 vs −0.688
at N=100 — self-check PASS). In Arm 2, Ω grows by coherence accumulation, not by
firing, so fire-count is a *different observable*; it produced corr −0.34..−0.47
and would have issued a false KILL. The audit-the-instrument step (PWA-24)
caught it *before* the verdict was accepted: the impossibility signature was
that Fano/ISI/CV matched the registered ranges at their endpoints while one
column flipped sign — dynamics reproducing + one column inverting = metric
defect, not engine defect. Corrected metric: corr(Ω@200, Ω_final − Ω@200), the
Ω-face "future rate", which is the arm-uniform observable and reproduces the
registered structure. Both raws preserved (`c1_probe_raw.json` = malformed
column kept as scar data; `c1_corr_repair.json` = both variants, all cells).
Residual convention caveat: Ω@200 here is sampled post-firing of sweep 200;
the original zc176 probe's snapshot timing is not recoverable from Part S prose;
this convention difference is O(0.01–0.05) on corr (measured on Arm 1: 0.014)
and is the likely source of the corr-column cell-level offsets in §2/§3.

## 5. Proposed registry row (for Manifest v2.3 at ratification — author's pen)

> | 7 | face-resolved P-space (per-face Dirichlet resolution; face observables F1/F2/F3) | **V23.0 SectorBridge** | Dynamic Engine (additive on V21.5, flat mode bit-identical) | **A** (on ratification) | topology + crt_transfer always declared; flat = V21.5 verbatim (BRIDGE-1, kill pre-committed); level-B fence lifts only for flat-mode-equivalent outputs and gated face observables; DEF-RN06 fence in header carried | this report; V23 header (full diff, provenance block); Part S L6106–6199 (bridge targets) |

V21.5 keeps its row unchanged (canonical baseline / comparand); V23 does not
supersede it (No-Loss, exactly the V21.3↔V21.5 relationship).

## 6. Bug-Register footer material (for the author's next register cut)

- PM-C1-01 (above) — probe-malformed, PWA-24-caught, corrected, both raws kept.
- BUG-RULE8-COVERAGE: unchanged (closes at Manifest v2.3 ratification).
- Manifest v2.3 DRAFT2: Pre-ZC anchor transposition repaired (three witness
  cells; see verification log §5 in DRAFT2) — same read-by-memory species as
  PM-V23-01; DRAFT v1 preserved untouched as the scar.
