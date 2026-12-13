# CRF Bug Register v2.25 DELTA — paste-ready, append-only
# (interim sync, ZC173/ZC174 sessions, July 2026 — Part S queue open)

### v2.25 update: **The ZC173/ZC174 flow — interim sync (July 2026).**
Defects/scars only (arc content -> Index at Part S assembly). Two papers
produced and compiled 0/0/0/0/0/0: **ZC173 "The Last Mile Has No Road" v1**
(GAP-ZC170-01 road (a) walked empirically; OBS-ZC173-01 per-cut endgame
invariant; OBS-ZC173-02 coupling-dependent drift; Q2 AMBIGUOUS-by-omission;
KILL-Q3; GAP-ZC172-01 stays open sharpened; GAP-ZC173-01 opened) and
**ZC174 "The Toll Comes From the Flow" v1** (DER-ZC174-01: c(r_cut) derived
causes-first from the canonical phase law with omega_i = 0 via the
mean-field/OA flow dr/dt = (K/2) r (1-r^2); confirmed on four never-measured
cuts, ratio spread 0.5%, trajectory R^2 = 0.9988; GAP-ZC173-01
CLOSED-BY-DERIVATION (prop.); GAP-ZC174-01 opened for the calibration
residue rho = 1.058 +- 0.005; HYP-ZC174-01 candidate reframe of
GAP-ZC172-01, NOT promoted). Pre-commits on disk before any probe output:
CRF_ZC173_PreCommit_v1.md, CRF_ZC174_PreCommit_v1.md. Instrument ground
truth: the author-supplied arc wrapper (zc170_tau.py, from
CRF_ZC171_ZC172_research_code_v1.zip) reproduced OBS-ZC172-03 per-seed to
within one sweep. **Three new scars, full entries below:** PM-ZC173-01,
PM-ZC173-02, PM-ZC174-01. **WORK-ITEM (carried to Part S assembly):**
the ZC168-ZC172 session scars (recorded in those papers' own PM registers)
have not yet been harvested into this book; harvest FROM THE .tex SOURCES
at assembly, per PWA-4 — not from memory. **OPEN bugs unchanged:**
BUG-BARAMI-COLLISION (MED) + BUG-ZC123-MECH-CLAUSE (LOW, proposed) +
BUG-GAP-VERDICT-UNDERIVABLE (MED, partially resolved) +
BUG-QR-SEAM-DEFERRALS (MED). Scars preserved; append-only.

---
## Full scar entries (body, append at the PM section)

**PM-ZC173-01** (Type: instrument mis-sampling; species PWA-24; ZC173
session). The first ZC173 calibration sampled K and lambda_2 at sweep 0,
where the D_KL graph is still forming: both came out 2-3x off their ZC170
anchors and the product pattern was destroyed (4.26/1.65/0.74 vs
2.68/2.05/1.87). Caught by the PRE-COMMITTED anchor gate before any Q
verdict was read — the probe was audited before the result. No damage;
recorded because "sample the instrument at t=0" is a default hands reach
for, and in this corpus the instruments live in the steady era.

**PM-ZC173-02** (Type: anchor-passing wrong instrument; species PWA-4,
NEW sub-species; ZC173 session). With the original arc wrapper believed
lost, the measurement protocol was reconstructed from the papers alone.
The reconstruction PASSED every declared anchor — lambda_2 to 0.1-4%, K to
3-11%, the tau*K*lambda_2 product to <=15% per point — and was still the
WRONG instrument: it inherited the full V21.3 engine's spatially-biased
initial condition, whose transient era produced drift slopes near -0.37
where the canonical wrapper gives -0.31..-0.16, and inverted the N-trend
of tau. All verdicts read on it were voided (preserved as the ZC173
RunLog v1 dataset) when the author supplied the original code, which
matched per-seed to one sweep. **Lesson, minted as proposed PWA-27: an
anchor-passing reconstruction is not the instrument; the wrapper file is
source.** Anchors constrain a few moments of a distribution; a protocol
is a full trajectory.

**PM-ZC174-01** (Type: expectation embedded in design; NEW species,
proposed PWA-28; ZC174 session). The ZC174 pre-commit chose gain 32 as
T4's verdict gain on the physical reasoning "least graph-affected,
therefore closest to pure mean-field b=1." The data inverted it: b is
closest to 1 at gain 8 (0.889) and farthest at gain 32 (1.446). The
numeric gates held and no verdict was contaminated (T4 returned
AMBIGUOUS exactly as committed), but the same expectation embedded one
layer deeper — in an N-grid or cut choice — would have no gate under it.
**Procedural correction: when a pre-commit must choose a "cleanest"
cell, the choice's physical assumption must itself be listed as a
quantity the probe reports on.**
