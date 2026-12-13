# Simulator Status Report — end of ZC187–189 arc (July 2026)

**Requested by the author (item 5). Assessment: NO upgrade required to the
canonical engine. One new instrument class was added and is proposed for
registry entry as a NON-dynamic tool.**

## 1. Canonical engine: no change needed

`CRF_Hybrid_V23_0_SectorBridge.py` — **level A (ratified this session,
Manifest v2.3 registry row 7)**. Status through the whole ZC187–189 arc:

- BRIDGE-1 (flat mode bit-identical to V21.5) re-verified after every use and
  after the one output-only addition (`record='omega_nodes'`); PASS on both
  mass laws, max |ΔΩ| = 0.0.
- The mini-bridge in the ZC187 probe harness caught a harness defect
  (early-stop shortening the audit run) and correctly refused to read results
  until fixed — PWA-24 working as designed (PM-ZC187-02).
- No dynamics change was needed for any result in ZC187, ZC188, or ZC189.
  V23 is frozen; evolution by branching only.

**Recommendation: no upgrade.** The engine did everything the arc required.

## 2. What was added: engine-free NULL GENERATORS (new instrument class)

ZC188/189 introduced tools that deliberately contain **none** of the engine's
machinery — no distinction, no KL divergence matrix, no probability simplex,
no resolution events. They exist to compute what the *instrument* forces:

| tool | purpose | cost | used by |
|---|---|---|---|
| wrapped-Cauchy pipeline null (`zc188_estimator_nulls.py`, `null1`) | samples the theoretical family and pushes it through the identical measuring pipeline (sample r, sample ψ, window fraction, r-binning) | O(N) per snapshot | ZC188 OBS-01 |
| mean-field Kuramoto null (`zc188_estimator_nulls.py`, `kuramoto_tau`) | first-passage synchronisation time of a pure crowd; O(N)/sweep so N up to 4×10⁵ is affordable | O(N)/sweep | ZC188 OBS-02/03, ZC189 DER-01 |
| τ_sync-only engine runner (`zc172_fast.py`) | verbatim count-law dynamics, stops at sync instead of running the full budget (~5× faster); used for engine-arm a(N,g) | O(N²)/sweep | ZC188 engine arm |

**Governance proposal (author's pen).** These are not dynamic engines and must
not be registered as such. Suggested Manifest treatment: a new registry
category **"Null Generator (non-dynamic instrument)"**, with the standing
obligation that any null generator's output may only ever be *subtracted from*
or *compared to* engine output, never promoted as engine content, and that
each null must state in its header exactly which parts of the canonical
dynamics it omits. `zc172_fast.py` is different in kind — it *is* canonical
dynamics with a stopping rule — and should carry a bridge check against V21.5
if it is ever used for anything but τ_sync.

## 3. Instrument-layer finding worth registering

ZC189 shows the instrument layer obeys derivable laws of its own
(DER-ZC189-01: τ_esc·g = ln N + const, parameter-free). Consequence for future
work: **any finite-size residual should be assumed to have an instrument
component until a null shows otherwise.** This is a methodological standing
rule candidate, not a code change.

## 4. Compute-environment note (not a simulator defect)

Background processes do not persist reliably in the current session
environment, and single synchronous calls are time-capped. Large-N engine runs
(N ≥ 1600 at 8+ seeds; N = 3200) had to be split across calls or reduced.
The nulls are unaffected (linear cost). If the a(N,g) engine excess is to be
pinned down at N = 3200+ with adequate seeds, it needs either persistent
compute or a deliberately chunked run with results appended to disk.

## 5. Summary

- Canonical engine V23.0: **level A, frozen, no upgrade required.**
- New: three instrument-layer tools, proposed as a separate non-dynamic
  registry category with explicit omission declarations.
- Standing-rule candidate: assume an instrument component in every
  finite-size residual until a null rules it out.
