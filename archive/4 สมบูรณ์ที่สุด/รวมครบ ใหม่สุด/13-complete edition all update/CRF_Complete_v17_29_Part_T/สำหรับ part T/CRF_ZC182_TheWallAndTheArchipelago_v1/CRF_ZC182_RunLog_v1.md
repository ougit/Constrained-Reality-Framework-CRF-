# CRF_ZC182_RunLog_v1.md — vs CRF_ZC182_PreCommit_v1.md
Date 2026-07-20. Deterministic reproduction of ZC181 coherence cells
(seeds 7000/7001/7002); determinism audit PASSED (total fires
42513/41762/42571 match the ZC181 record exactly). Part 2 uses
existing ZC180 g32/g8 data with gates locked before computing.
Verdicts read once.

## PART 1 (GATED) — BARRIER-CONFIRM + LOCUS-KILL: GAP-ZC181-01 CLOSED
Hazard over (mass tercile x C tercile), exposure from snapshots
s>=100, fires assigned exact mass + nearest-snapshot C (declared):
  At fixed mid-C: h(m-T1)/h(m-T3) = 117.9 / 143.2 / 90.9  (gate > 20)
  At fixed bottom mass: h(C-low)/h(C-high) = 1.15 / 1.14 / 1.12
    (gate KILL at < 1.5 — fires)
**The one-way valve is the sqrt(mass) barrier working alone.** At
fixed mass, local coherence barely moves the firing rate. The causal
chain is therefore MEDIATED, not parallel:
  C (where you stand) -> what you accumulate -> mass -> barrier ->
  hazard.
Coherence builds the wall; the wall does the blocking. GAP-ZC181-01
closes with a mediation structure, not a competition.

## PART 2 (GATED) — TWO-CLASS-CONFIRM, with a recorded surprise
g32 (subject): BIC1-BIC2 = +187/+193/+195 (gate > 10), class
separation 1.77-1.93 in ln units (> 1.0). CONFIRMED: the two-class
structure at g32 is real, not a KDE artefact.
RECORDED SURPRISE: the g8 control — pre-committed expectation "single
class" — shows STRONGER two-class evidence (+249/+260/+251, sep
1.93-2.26). The two-class mass spectrum is a GENERAL property of the
coherence law, not a high-gain novelty; ZC180's g32 KDE bimodality was
merely the first place it became visible at the declared bandwidth.
The control expectation was wrong and is recorded as such.
POST-HOC exploratory (labelled): assigning nodes to the two mixture
components at g8 recovers the two economies almost exactly —
  light class: 275 nodes, mean fires 167.7, mean Om 2.9
  heavy class: 225 nodes, mean fires   4.0, mean Om 30.4
The two-class spectrum appears to be the mass-face image of the
division of labor (post-hoc; its own pre-commit required before any
promotion).

## PART 3 — OBSERVATION ANNEX (recorded; described, not confirmed)
A. Affinity-graph d_s (params locked): SATURATED — the full affinity
   graph is near-complete; walks mix in < 4 steps; camera returns ~0.
   Recorded as an instrument fact.
A'. Mutual-kNN graph d_s (POST-HOC camera, labelled): starts 1.0-3.3
   at s=0 and decays to ~0.4-0.9 late, noisy across seeds — the
   informational neighbourhood graph becomes low-dimensional /
   fragmented as the run matures. Exploratory; no claim.
B. ISLANDS: the coherent region (C > 0.10) is an ARCHIPELAGO, not a
   continent: ~150-200 qualifying nodes in 50-70 islands, largest
   ~50-130. The 10 final-heaviest nodes: no two share an island in
   any seed (all distinct labels; several momentarily outside any
   island at the final snapshot). Pattern, stated neutrally: at most
   ONE heavy node per island — each coherent patch appears to grow
   its own single massive object. (Descriptive; a proper test needs
   island tracking through time with its own pre-commit.)
C. SHORE STABILITY: the mass hierarchy is FROZEN early —
   Spearman(Om at s=100, Om at s=540) = 0.896/0.911/0.883 — while the
   coherence geography is FLUID: ~25% of top-quartile-C nodes at
   s=100 are bottom-quartile at s=500. The wealth is frozen; the
   geography drifts.
D. BETA BRIDGE (first possibility-ledger observable on V21.5):
   dH per Born resample is essentially ZERO (median +0.003 to +0.007
   against H ~ ln 8 = 2.08; tercile-independent). In this engine the
   resample is entropy-neutral — its possibility ledger is
   qualitatively different from the V20.x ledger. Recorded;
   DEF-RN06: no cross-engine number comparison.

## Standing state after ZC182
- GAP-ZC181-01: CLOSED (barrier alone; mediation chain named).
- H-lead 2: RESOLVED and widened (two classes are general; the
  classes appear to BE the shores — post-hoc, pre-commit pending).
- New leads for the ledger: one-heavy-per-island (B); frozen
  hierarchy vs fluid geography (C); entropy-neutral resample (D);
  kNN-graph dimensional decay (A').
- E4 cap throughout; annex findings are OBS-grade descriptions.
