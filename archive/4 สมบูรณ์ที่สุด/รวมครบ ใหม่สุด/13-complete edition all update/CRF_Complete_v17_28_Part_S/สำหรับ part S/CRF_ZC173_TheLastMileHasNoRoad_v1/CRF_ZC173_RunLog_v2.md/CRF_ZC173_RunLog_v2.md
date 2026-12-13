# ZC173 RUN LOG v2 — TRUE ARC WRAPPER (supersedes v1 verdicts; v1 preserved)
Date: 2026-07-16. Instrument: zc170_tau.py dynamics VERBATIM (from
CRF_ZC171_ZC172_research_code_v1.zip, supplied by author). Additions are
measurement-only: crossings at cuts {0.2,0.3,0.4}+0.9; full spectrum stored
at the arc's own sampling sweeps {50,150,250}; lam_eff per the declared Q3
rule. Grid: gains {8,16,24,32} x N {100,200,400} x seeds {12345,999,777},
budget 1200, 36/36 uncensored.

## GROUND-TRUTH VERIFICATION
Per-seed reproduction of OBS-ZC172-03 to within 1 sweep:
tau(g8, seed 12345) = 334/373/431 vs arc 335/374/432; seed 999 = 245/311/384
vs 246/312/385. K and lam2 match arc tables. The instrument IS the arc's.

## RESOLUTION OF PM-ZC173-02
"Canonical V21.3 dynamics" in ZC170-172 = the canonical LAWS (phase, mass,
firing, Born) in a reduced vectorized wrapper: NO spatial-bias init, no Psi,
no metric/sindy; K = 0.05*gain*mean(KL, first 200 sweeps); lam2 = mean at
sweeps {50,150,250} on the KL-WEIGHTED symmetrized kNN graph; tau from
sweep 0. v1's full-engine reconstruction (spatial-bias init) produced a
different transient era — hence its steeper slopes. v1 verdicts void;
v1 preserved as scar-adjacent record (species: PWA-4 — the wrapper is
source, not inferable).

## Q1 — tau_nl * K = c(r_cut): VERDICT = CONFIRM-Q1
  cut 0.2: N-spread  8.4%, gain-spread 14.1%, c = 4.930
  cut 0.3: N-spread  6.9%, gain-spread 13.9%, c = 4.003 (post-hoc 3.8: 5%)
  cut 0.4: N-spread  6.6%, gain-spread 13.9%, c = 3.306
All spreads < 15% at every cut; invariance NOT pinned to 0.3 (KILL-Q1 no).
Honest structure note (recorded, not promoted): a gain x N interaction is
visible inside the gate — at gain 8 c falls with N, at gain 24-32 it rises.
DEF-RN06 obeyed: no value-matching of any c against corpus constants.

## Q2 — two-term decomposition: VERDICT = NEITHER (record as AMBIGUOUS)
Pre-committed CONFIRM fails: total-product slope <= -0.25 holds ONLY at
gain 8 (-0.311); gains 16/24/32 give -0.232/-0.188/-0.162. And the
+0.10..+0.17 residual band does NOT reproduce as a stable band: residual
slopes run -0.24..+0.23 depending on cut and gain, crossing zero near
gain 16-24.
Pre-committed KILL also fails: residual slope differs from total slope by
0.17-0.40 at most cells (>> 0.05) — the subtraction changes the structure
materially.
No pre-committed row matches -> no verdict promoted. Recorded facts:
 (a) NEW OBS candidate: the total-product N-drift is GAIN-DEPENDENT,
     weakening monotonically with coupling: -0.311 -> -0.162 (g8 -> g32).
     (Measured inside the pre-registered Q2 computation; OBS tier.)
 (b) The post-hoc P2 "+0.138 linear-stage drift" does not reproduce on the
     canonical instrument with 3 seeds (tau_lin slopes -0.20..+0.05).

## Q3 — slow-mode spectral density: VERDICT = KILL-Q3 (with note)
Premise absent: no cell shows the +0.10..+0.17 lam2-only band. The fixed-
window multi-mode correction shifts every slope DOWNWARD by ~0.07 (wrong
direction). Window factor 2 not adjusted, per pre-commit. Suspect 9 dies;
note: it dies partly for lack of a patient — the positive band it was
built to explain did not reproduce.

## GAP-ZC172-01 STATUS
No pre-committed status row matches (C-Q1 + ambiguous-Q2 + K-Q3).
=> GAP-ZC172-01 stays OPENED (proposed), now with sharpened phenomenology:
the drift is a WEAK-COUPLING phenomenon (-0.31 at gain 8, fading to -0.16
by gain 32), and the nonlinear stage carries a per-cut invariant c(r_cut)
that survives cut-movement (Q1). Question sharpened for a future paper:
what makes the diffusion form over-predict order increasingly with N
specifically at weak coupling, fading as coupling grows?

## PM register (this session, the assistant's)
PM-ZC173-01 (PWA-24): sweep-0 instrument sampling in first calibration;
  caught by pre-committed anchor gate before any verdict read.
PM-ZC173-02 (PWA-4, resolved): protocol reconstruction attempted from
  papers; anchor-passing but WRONG regime (full-engine spatial-bias
  transient; slopes -0.37 vs canonical -0.31..-0.16). Lesson: an
  anchor-passing reconstruction is not the instrument; the wrapper file is
  source. Both datasets preserved (v1 grids + true grids).

## Files
zc173_true_g8_16.json, zc173_true_g24_32.json (verdict dataset);
zc173_grid_g*.json (v1 reconstruction dataset, preserved).
