# ZC173 RUN LOG v1 — executed against CRF_ZC173_PreCommit_v1.md
Date: 2026-07-16. Engine: CRF_Hybrid_V21_3 verbatim (subclassed wrapper,
gain-ladder on the phase law; ds-estimator/event-log skipped, declared).
Grid: gains {8,16,24,32} x N {100,200,400} x seeds {12345,999,777} = 36 runs,
all uncensored. Cuts {0.2,0.3,0.4}, sync 0.9, all cuts from the same runs.

## INSTRUMENT RECONSTRUCTION (PWA-4 record)
The original ZC170-172 wrapper was NOT recoverable (Drive searched; only
pre-ZC50-era probes found). Protocol reconstructed and ANCHOR-VERIFIED
before any Q verdict was read:
  - lam2, K = mean of samples at sweeps {100,150,200} (steady era):
    lam2 = 0.3745/0.2871/0.2109 vs ZC170 anchors 0.374/0.286/0.220 (0.1-4%)
    K(g8) = 0.0223/0.0207/0.0212 vs 0.021/0.020/0.019 (3-11%)
  - tau protocol: burn-in 200 sweeps (full canonical dynamics, gain on),
    re-randomize Phi at t=200, crossings counted relative to t=200.
    Product anchors: 2.688/2.163/1.594 vs 2.677/2.046/1.869 (0.4/5.7/14.7%,
    all inside the +-15% gate; falling pattern reproduced).
  - Q3 formalization declared before data: m-set = {i>=2: lam_i < 2*lam2},
    lam_eff = harmonic mean of the m-set (weight 1/lam_i). Factor 2 not
    adjusted at any point.

## PM (this session, the assistant's)
PM-ZC173-01 (species PWA-24): first calibration sampled K/lam2 at sweep 0;
  both off 2-3x, product pattern destroyed (4.26/1.65/0.74). Caught by the
  pre-committed anchor gate BEFORE any Q verdict was read. Scar preserved.
PM-ZC173-02 (instrument caveat): all ZC173 verdicts are conditional on the
  reconstructed protocol above. Anchor-verified on the product; NOT verified
  against the exact ZC172 suspect-8 probe configuration (unrecoverable).

## Q1 — tau_nl * K = c(r_cut): VERDICT = CONFIRM-Q1
Per-cut grids (seed-means) in zc173_analysis output. Spreads:
  cut 0.2: N-spread 11.7%, gain-spread 10.5%, c = 4.788
  cut 0.3: N-spread 12.9%, gain-spread 10.7%, c = 3.900  (post-hoc 3.8 OK)
  cut 0.4: N-spread 13.8%, gain-spread 12.2%, c = 3.213
All cuts < 15% in BOTH directions; c depends on r_cut (allowed).
KILL-Q1 did not fire (invariance is NOT pinned to r_cut = 0.3).
Honest note: c rises mildly & monotonically with N in 10/12 gain rows —
below the gate, recorded as structure-not-promoted (E4).
DEF-RN06: no value-matching of c against any corpus constant performed.

## Q2 — two-term decomposition: VERDICT = KILL-Q2
Total-product slope: -0.357..-0.377 (steep, <= -0.25 at every gain: the
precondition held). Residual slope: -0.254..-0.348 — same sign, and within
0.05 of the total slope at cut 0.4 (all gains) and mostly at 0.3.
The post-hoc +0.10..+0.17 LINEAR-stage band did NOT reproduce: tau_lin
slopes are -0.37..-0.48 at every cut and gain. Decomposition NOT forced.

## Q3 — slow-mode spectral density: VERDICT = KILL-Q3
Precondition (lam2-only slope in +0.10..+0.17) absent. Fixed-window
multi-mode correction moves the slope the WRONG way at every cut/gain
(e.g. -0.44 -> -0.48). Per the pre-commit: KILL with a note, no retune of
the window factor. Suspect 9 dies; one more exclusion on record.
m-counts: N=100 {5-8}, N=200 {7}, N=400 {6-7}.

## GAP-ZC172-01 STATUS (per pre-decided logic)
KILL-Q2 fired => GAP-ZC172-01 stays OPENED as written in ZC172 (proposed;
ratification in governance step). The tau_nl per-cut invariant (Q1) survives
as an OBS-tier candidate; the P2 decomposition claim is the part that dies.

## Protocol-sensitivity flag (must appear in the paper)
Fixed-gain total slope here (-0.36..-0.38) is steeper than the ZC172 gain-8
anchors imply (-0.26); N=400 product low by ~15% (borderline in-gate).
The drift object reproduces in sign and steepness class; magnitude is
protocol-sensitive at the ~0.1 level. Author decision required before
ratifying KILL-Q2/Q3 as final: accept under reconstructed protocol, or
first recover/re-derive the ZC172 probe configuration.
