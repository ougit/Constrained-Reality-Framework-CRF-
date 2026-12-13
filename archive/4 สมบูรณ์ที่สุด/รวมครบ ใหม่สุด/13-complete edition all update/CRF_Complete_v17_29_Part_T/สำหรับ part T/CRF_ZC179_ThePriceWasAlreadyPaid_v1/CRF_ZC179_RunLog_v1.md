# CRF_ZC179_RunLog_v1.md — vs CRF_ZC179_BetaSpectrum_PhaseAxis_PreCommit_v1.md
Date 2026-07-19. Instrument: CRF_Hybrid_V20_5.py VERBATIM, dim 8, N=500,
550 sweeps, fresh seeds {5000,5001,5002} (PWA-30). Phase marker: engine's
own n_phase2_history; event->sweep map via cumulative r_history.
PWA-24 audit PASSED all seeds: sum(r_history) == len(tier_events)
exactly; f_II crosses 0.147 upward in every seed. Verdict read once.

## RAW (PRE = sweeps [0, s*-3], all tiers; POST = [s*+3, 550])
seed 5000: s*=43  PRE n=1049 |b|=2.3102  POST n=4530 |b|=2.1681
           POST_cryst n=2173 |b|=2.2919
seed 5001: s*=44  PRE n=1061 |b|=2.3054  POST n=4540 |b|=2.1443
           POST_cryst n=2170 |b|=2.2624
seed 5002: s*=43  PRE n=1061 |b|=2.1857  POST n=4585 |b|=2.1502
           POST_cryst n=2248 |b|=2.2838
Pooled: n_PRE=3171 (gate >=300 met). |beta|_PRE=2.3054,
|beta|_POST=2.1502, ratio POST/PRE = 0.933.

## VERDICT — KILL-SPECTRUM (on the pre-committed clause)
|PRE - POST|/POST = 0.072 < 0.15: the price is flat within 15% from
the FIRST events — in fact slightly HIGHER before percolation (2.31 vs
2.15), the opposite sign of the predicted x3 ladder (0.737 -> 2.212).
Before space exists (f_II < 0.147, node mass ~1.15), each R-event
already pays ~2.2-2.3. **The per-phase beta spectrum (Part B:
beta(d_s) = d_s*G per phase, status "Derived") has no event-level
support on this engine family.** Per pre-committed logic: Part B's
spectrum row is annotated (scar discipline, not erased); the geometric
face of beta now has no supported route on ANY tested axis (embedding
scan: ZC178; phase axis: this run); the selection-equation reading of
f12 = d_s/2 loses its necessity — a price that never varies selects
nothing by matching. E4 cap: single engine family; OBS only.

## What the KILL simultaneously supports (recorded)
The n-reading of K11 survives the same data: beta = ln(n)/D_0 with
n = 8 modes present from sweep 0 predicts a FLAT ~2.212 from the first
event — measured PRE/POST/POST_cryst = 2.31/2.15/2.28, all within ~5%.
The price is paid through the choice set (8 modes of P), which exists
BEFORE geometry crystallises; the "3" in the price is log2(8), a
property of the fork, not of space. "จ่ายผ่าน 8" is upheld from event
one; the phase ladder is not.

## Strange gift (recorded, own ID candidate for the paper)
The event-time lock's composition is PHASE-DEPENDENT:
  PRE : f12(fire)=1.55, phi_var=0.481, psi_grad=0.0404 (the FIELD value)
  POST: f12(fire)=1.50, phi_var=0.475, psi_grad=0.0176 (the halved value)
The psi_grad halving — the very signature ZC178 found — SWITCHES ON at
percolation. Before space, firing reads the field's speciation
gradient whole; after, it reads half. The lock (ZC177) is a
post-percolation structure. DEF-RN06: the "half" remains unmatched.

## Honest scope notes
- s* = 43-44 sweeps in all seeds, sharply crossed (e.g. 0.116 -> 0.158
  in one sweep) — far from ThetaTower's t_crit ~ 5.7 sweeps. Recorded
  as an era/engine discrepancy; not adjudicated here.
- POST_all (2.15) vs POST_cryst (2.28) differ by tier composition,
  consistent with V20.4's tier table; distances of POST_all from
  2.164 / 2.2013 / 2.2121 are -0.014 / -0.051 / -0.062 — recorded,
  not matched (DEF-RN06).
- PRE events are young-node events by construction (mass_med 1.15,
  Hb_med ~1.60); the bin is what the pre-commit declared it to be.
- No promotion past OBS; verdict tolerances as locked.
