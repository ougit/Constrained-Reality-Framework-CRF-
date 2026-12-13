# GAP-ZC187-01 Result — the wrapped-Cauchy residual is a sub-OA harmonic deficit
(July 2026, session 2 continuation; staging for ZC188)

**Status: OBS-tier staging. Gap narrowed, not closed. All gates pre-committed
in `zc188_wc_residual.py`; the frame decision was made by data, not by story —
which is the whole point of this one. Fresh seeds 36001+ (PWA-30). Canonical arm
= V21.5 (audited). DEF-RN06, E4 OBS cap.**

---

## 1. The trap, sprung and avoided (the session's methodological core)

The Q4 grid (2 seeds/cell) showed the wc-residual at r=0.95 "flat at −0.045
across all N and g" — a clean-looking intensive signal that would have licensed
Frame B (dynamical off-family). **It was 2-seed noise.** At 8 seeds the r=0.95
residual is −0.006/−0.011/+0.000/+0.005/−0.005 — consistent with zero, no trend.

Worse, the 8-seed run then showed N=400 sitting almost perfectly on wc
(RMS 0.005) while N=100/200/1600 had RMS ~0.045 — a non-monotonic "N effect"
that fit no frame. **Also an artifact:** each N had used a different seed family.
Re-running N=400 with three *different* seed families gave RMS 0.005 / 0.018 /
0.022; running N=100 and N=1600 with N=400's lucky family flattened them too.
The apparent structure was the ZC175 shared-seed fingerprint again, one level up.

Both false frames were built on seed coincidences that survived at low seed
count. The lesson the author named at the outset — right-or-wrong is the frame,
and the frame can be manufactured by which seeds you drew — is exactly what
happened, twice, in one probe. Only the seed-family swap separated signal from
coincidence.

## 2. The frame-invariant signal (survives every seed family)

A negative, bowed residual, present in every cell once seeds are pooled:

| r | 0.50 | 0.575 | 0.65 | 0.725 | 0.80 | 0.875 | 0.95 |
|---|---|---|---|---|---|---|---|
| f_eng − f_wc (stable pool) | −0.031 | −0.039 | −0.046 | −0.049 | −0.048 | −0.029 | −0.004 |

The engine sits **inside wrapped Cauchy in the mid-range**, converging to wc at
both r extremes. Reframed as an effective concentration lag δ(r) = r − r_shape:
δ ≈ 0.044 constant for r ≤ 0.65, decaying to 0 as r → 1.

**Gate verdicts (read once):** G-N returned **NOT-A borderline** (max−min 0.0156
vs 0.015 threshold; Spearman +0.60) — but the full-level table plus the
seed-family test decisively rules out Frame A (finite-N bias): the residual does
not shrink with N, and its apparent N-structure was a seed artifact. Frame B
(intensive dynamical) is not supported either — G-fire shows the residual
*grows* with firing off (r=0.875: R_can −0.004 → R_off −0.057), the opposite of
a firing-generated effect. The residual is not made by firing and does not decay
with N. Both pre-registered frames fail; the mechanism is the third thing the
data forced.

## 3. What it is: sub-OA harmonic content (mechanism identified, OBS)

Measuring the engine's Fourier modes directly (a_n = |⟨e^{inθ}⟩|, 8 seeds,
N=400) against the Ott–Antonsen manifold condition a_n = ρ^n:

| r | a₁ (=r) | a₂ | a₂ − a₁² | a₃ − a₁³ |
|---|---|---|---|---|
| 0.50 | 0.500 | 0.223 | **−0.027** | −0.005 |
| 0.65 | 0.650 | 0.393 | **−0.030** | −0.042 |
| 0.80 | 0.801 | 0.620 | **−0.022** | −0.045 |
| 0.95 | 0.959 | 0.907 | **−0.013** | −0.023 |

The second harmonic is **weaker** than pure wrapped Cauchy requires (a₂ < ρ²
everywhere). The engine's distribution is **sub-OA**: flatter-topped than wrapped
Cauchy at the same order parameter — which is exactly why f_eng < f_wc inside a
fixed window (negative residual). Pure wc is the OA manifold (all a_n = ρ^n); the
driven, finite engine sits just *below* it in harmonic content, and that deficit
IS the residual.

**Quantitative check (OBS, partial):** reconstructing the residual from the
measured mode deficits via f(w) = w/π + (2/π)Σ_n (a_n/n) sin(nw), truncated at
n=3, predicts the residual with **corr 0.843, correct sign at every level**, but
under-predicts magnitude ~3× — the n≤3 truncation misses the higher-harmonic
contribution at this window. The mechanism is confirmed in kind; the closed-form
magnitude needs the full harmonic tower.

## 4. GAP-ZC187-01 status: narrowed to a named, derivation-ready object

Restated: *derive the OA-manifold harmonic deficit a_n − ρ^n of the driven
resolution dynamics.* This is a departure-from-manifold calculation (the
standard OA reduction assumes a_n = ρ^n; the engine's driving breaks it at
O(deficit)), and the residual is its window projection. The near-constant δ(r)
for r ≤ 0.65 and its decay to 0 at r → 1 are the target profile. This is the
correctly-normalised engine-specific object promised at the end of ZC187 — now
localised to a specific, standard, derivable quantity. It remains the candidate
home for a(N,g)'s bulk term (both are driven-dynamics departures; association
kept, not welded — DEF-RN06).

## 5. Scars

- **PM-ZC188-01 (seed-manufactured frame, twice).** Two candidate frames
  (intensive-flat at r=0.95; N=400-on-manifold) were each artifacts of a seed
  family surviving at low seed count — the ZC175 shared-seed fingerprint
  recurring one meta-level up (per-cell rather than per-probe). Caught by the
  seed-family swap (same N, different offsets). Discriminator: before reading any
  N- or g-trend as structure, hold N fixed and vary the seed family; a trend that
  moves with the seeds is a fingerprint, not physics. 8 seeds/cell is a floor,
  not a ceiling, when the signal is O(0.01).
- The two pre-registered frames (A finite-N, B intensive-dynamical) both KILLED
  cleanly, and their joint failure is what forced the harmonic-deficit reading —
  a failed-frame-is-data instance (PM-ZC186-01 species), the arc's signature move
  a third time.

## Files
`zc188_wc_residual.py` (3-frame N-scan + gates), `zc188_wc_residual_raw.json`,
mode-measurement + reconstruction inline (reproducible from seeds 36901–36908).
