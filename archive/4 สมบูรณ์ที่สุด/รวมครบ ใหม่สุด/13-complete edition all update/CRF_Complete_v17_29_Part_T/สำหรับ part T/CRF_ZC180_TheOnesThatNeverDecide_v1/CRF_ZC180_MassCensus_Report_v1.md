# CRF_ZC180_MassCensus_Report_v1.md
Date 2026-07-19. vs CRF_ZC180_MassCensus_Protocol_v1.md (recording
list and statistics locked before running). PWA-24 audit PASSED:
census wrapper dynamics byte-identical to CRF_Hybrid_V21_5_LoopRestored
(sole diff: two trailing comments on init lines; recorded). mass_law
reported in every row (engine iron rule). Grid: N=500, k=20, 550
sweeps, seeds {6000,6001,6002}. THIS IS A CENSUS: descriptions, not
verdicts. Fences held: no particle mapping, no constant matching.

## THE TABLE (medians over 3 seeds; per-seed in cell JSONs)

law        g  CV(Om)  skew   Fano    PR    top10  modes  fb(100->end)  corr(Om,Neff)
count      8   0.050  +0.19    0.03  0.998   2.2%    2-3     -0.469        +0.974
coherence  8   1.480  +2.37  210.9   0.314  14.3%      1     +0.692        -0.364
coherence 32   0.931  +1.01  191.5   0.535   7.2%    1-2     +0.682        -0.557

(PR = participation ratio; top10 = mass share of the 10 heaviest
nodes; fb = corr(Omega at s=100, growth s=100->550); modes = KDE peak
count at declared bandwidth/threshold.)

## WHAT THE CENSUS SHOWS (descriptive)

1. **The control reproduces manufactured sameness at N=500.** Count
   law: CV 5%, Fano 0.03, PR 0.998 — five hundred near-identical
   masses; feedback NEGATIVE (-0.47): the count law actively equalises.
   Matches ZC176's canonical arm.

2. **The coherence loop grows a heavy tail.** g8: CV 1.48, skew up to
   +3.8, single-mode spectrum with a long tail; the 10 heaviest nodes
   (2% of the population) hold ~14% of all mass; effective number of
   mass-carrying nodes ~ PR*N ~ 157 of 500. Feedback POSITIVE (+0.69):
   what is heavy at sweep 100 grows fastest thereafter. Rich-get-richer
   is the loop's native regime.

3. **Mass decouples from activity — and flips sign.** The most
   striking census fact. Under the count law, mass IS the fire count
   (corr +0.97, by construction). Under the coherence law the
   correlation goes NEGATIVE (-0.36 at g8, -0.56 at g32): the heaviest
   nodes are NOT the most-firing nodes. Mass in this law is stored
   neighbourhood coherence (accumulated cos(dPhi)*KL), and frequent
   firing — which resamples P toward the neighbourhood — is, if
   anything, associated with LESS stored mass. Descriptively: in the
   loop engine, matter is not activity; matter is held tension in a
   synchronised environment. (No promotion; recorded.)

3b. **The decoupling is a monotone ladder, not a weak trend.**
   Mass-stratified fire counts (coherence g8, s6000, 550 sweeps):
     Om [0.00, 2.46)   n=125   mean fires 309.8
     Om [2.46, 4.62)   n=125   mean fires  56.1
     Om [4.62, 18.70)  n=125   mean fires   8.8
     Om [18.70, 43.42) n= 75   mean fires   1.7
     Om [43.42, 103.90) n=45   mean fires   0.6
     Om [103.90, 264.01) n= 5  mean fires   1.6
   Across all six coherence cells: the 10 heaviest nodes fire 0.3-1.1
   times on average, against population means of 85-94 and lightest-50
   means of 328-406. The heaviest node in the census reaches Omega =
   263 (g8) / 418 (g32) — 58x the median — having fired essentially
   never. Descriptively: in the loop law, the nodes that hold the most
   mass are the nodes that almost never resolve.

4. **Gain reshapes the spectrum, and a second mode appears.** At g32
   the tail compresses (CV 0.93, top10 7%) and the KDE reports TWO
   modes in 2 of 3 seeds — the population starts splitting into a
   light class and a heavy class. Neutral labels only, per fence; the
   bimodality is a recorded number (declared bandwidth), not an
   interpreted one.

5. **g-shadow row for HYP-ZC176-01 (recorded, NOT adjudicated).**
   CV(Om): g8 = 1.480 +- 0.065; g32 = 0.944 +- 0.040 (N=500, budget
   550). CAVEAT declared: ZC176's grid used 400 sweeps; this census
   used 550; the rows are not directly comparable and the future
   HYP-ZC176-01 pre-commit must fix budget. This row is input
   material, nothing more.

## FIGURES (for the eventual paper, per governance figure rule)
- fig_zc180_spectra.png    — final Omega spectra, three configs (log-y)
- fig_zc180_growth.png     — percentile fan + 10 heaviest vs median
                             node trajectories (coherence g8)
- fig_zc180_decoupling.png — Omega vs N_eff scatter, the sign flip
                             across laws

## HANDOFF (questions the census raises; each needs its own pre-commit)
- H-lead 1: is the negative corr(Om, Neff) a stable signature of the
  coherence law across N and budget? (natural first gate)
- H-lead 2: is the g32 bimodality real structure or KDE artefact?
  (pre-commit a bandwidth-independent two-class test)
- H-lead 3: does the heavy class sit in identifiable Phi-sync
  neighbourhoods? (connects directly to GAP-ZC179-01(a): the
  percolated-environment conditioning — the loop engine is the
  instrument built for that question)
- H-lead 4 (structural rhyme, recorded NOT welded): a "coherence
  holder" appears independently on two faces of the corpus — w, the
  accumulator in the coherence mass law (holds cos(dPhi)*KL between
  events, and the census shows what it holds is NOT what it spends);
  and the third register of ZC156's mediated route (holds which-tick
  coherence so it can be read later in the charge basis). Same shape:
  a store standing between the field and the ledger. E4 independence
  is NOT established (both are engine-side constructions of the same
  author-era); DEF-RN06 forbids any identification. Recorded as a
  direction for a future pre-commit, nothing more.
- HYP-ZC176-01 remains open, now with an N=500 row on file.

## FENCE NOTE (a coincidence checked and rejected, recorded so it
## cannot revive)
The proximity d_s^{X_8} = 2.80 vs Tsirelson's bound 2*sqrt(2) = 2.8284
(1.0%) was raised and tested against source. REJECTED on three
independent grounds: (i) d_s^{X_8} is initialisation-dependent — the
same Part B table reports 4.72 under ISO init (tagged "No —
mismatch"); a quantity that moves from 2.80 to 4.72 with a setup
choice cannot equal an algebraic constant; (ii) category mismatch — a
diffusion exponent (with a declared regime range 2.4-2.8) versus a
dimensionless correlation ceiling; (iii) Part B already tags the
interpretation "pre-geometric vacuum dimension" as Hypothesis while
only the measurement is Confirmed. What survives is a different and
already-derived fact: 2*sqrt(2) = sqrt(8) = sqrt(n), i.e. Tsirelson is
a face of the mode count via the derived tensor structure
(C^3 (x) C^5, ZC113-114) — not via vacuum diffusion. Two shadows of
8 at different depths; one welded, one spurious.

E4 cap: single engine family; census output is OBS-grade material.
