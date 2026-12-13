# The First-Passage Law — a(N,g)'s null derived to a mechanism and a scaling
(July 2026, session 2 close; staging for ZC189)

**Status: DER (mechanism + scaling law, zero free parameters) + OBS (one
measured constant, deliberately not welded). Gates pre-committed and read once.
Engine-free throughout: every number below comes from pure mean-field Kuramoto
(ω≡0, all-to-all), no CRF dynamics. E4 cap respected; closure author-ratified.**

---

## 1. What was derived

The a(N,g) null measured last session (+1.26/+1.63/+1.89/+2.11 at N=400–3200)
is now extended to N=25600 and identified as a **first-passage escape law**:

| N | 400 | 800 | 1600 | 3200 | 6400 | 12800 | 25600 |
|---|---|---|---|---|---|---|---|
| a_null | +1.260 | +1.628 | +1.886 | +2.108 | +2.533 | +2.764 | +2.998 |
| sem | 0.111 | 0.120 | 0.109 | 0.095 | 0.140 | 0.119 | 0.171 |

Full-range form selection (pre-committed candidates F1–F4, 7 points):

| form | R² | χ²/dof |
|---|---|---|
| A + B/N | 0.769 | 6.39 |
| **A + B·ln N** | **0.9939** | **0.19** |
| A + B/√N | 0.922 | 2.34 |
| A + B·ln N/√N | 0.965 | 1.15 |

**a_null(N) = −1.241 + 0.4219·ln N** — an unbounded logarithm, no ceiling.

## 2. The mechanism (causes-first)

The escape time is set by **exponential growth of the order parameter off the
incoherent floor**. For the mean-field map with small r, dr/ds = (g/2)·r(1−r²),
so the time from a seed r₀ to threshold is s = (2/g)[L(0.9) − L(r₀)] with
L(r) = ln(r/√(1−r²)). Since the uniform start gives r₀ ~ N^(−1/2), L(r₀)
contributes −(1/2)ln N, and the escape time acquires a **logarithm in N** whose
coefficient is fixed by the coupling alone:

  **slope of τ_raw in ln N = (2/g)·α, with α the effective start exponent.**

## 3. The zero-parameter test: CONFIRM at 2.4%

The picture predicts τ_raw's ln-N slope scales exactly as 1/g. Measured across
a 4× coupling range (12 seeds × 4 N each):

| g_eff | τ_raw(N=400…25600) | slope | **slope × g** |
|---|---|---|---|
| 0.04 | 229 → 304 | 17.68 | **0.707** |
| 0.08 | 116 → 154 | 8.92 | **0.714** |
| 0.16 | 59 → 78 | 4.53 | **0.724** |

The invariant holds to **2.4% spread** with no fitted parameter. τ ∝ 1/g and
τ ∝ ln N are both confirmed; the mechanism is settled.

## 4. The one constant, measured and deliberately unwelded

slope × g = **0.715 ± 0.009**, implying an effective start exponent
α = 0.357 ± 0.004 — the climb behaves as if it began at r_eff ~ N^(−0.357),
**above** the incoherent floor N^(−0.5). This is physically sensible: the early
phase is noise-dominated and the fluctuating r is lifted out of the floor before
deterministic drift takes over, so the deterministic climb effectively starts
higher and later.

The naive derivation (climb from exactly 1/√N to O(1)) predicts α = 0.5, i.e.
slope×g = 1.000. Measured 0.715 is a **clean, reproducible discrepancy**, not
noise. Nearby simple values exist (2/e = 0.736; 3/4 = 0.750; 2/3 = 0.667) —
**none is adopted.** Per DEF-RN06 the constant is recorded as measured; a
matching value at one coupling family is exactly the over-weld species the
corpus fences. Deriving α requires the noise-dominated pre-climb (a genuine
first-passage-with-multiplicative-noise calculation), which is the named next
target.

## 5. Two frames tried and killed on the way (both recorded)

- **Saturation frame (KILLED by extrapolation).** A 4-point fit (N ≤ 3200)
  preferred A + B/√N with a ceiling at 2.56, suggesting a(N,g) saturates. The
  pre-committed extrapolation test at N = 6400/12800/25600 predicted 2.23/2.33/
  2.39 for that form; measured 2.53/2.76/3.00 — off by 4–6σ, while the log form's
  2.41/2.69/2.96 matched within ~1σ. **Scar PM-ZC189-01:** a saturating form fit
  to a narrow N-range is indistinguishable from a logarithm; never accept
  saturation without an extrapolation test at ≥4× the fitted range.
- **Definitional-artifact frame (KILLED by the definition swap).** The arithmetic
  (seed-term slope exactly 1.000 vs measured 0.422) suggested a(N,g)'s null was
  the a-definition using `2 ln r₀` where the y-law wants `2y(r₀) ≈ 2r₀`. The
  pre-committed test — redefine a with the y-law seed term and check for
  flatness — returned slope **+1.53**, worse, not flat. The two slopes were a
  coincidence of two effects, not one mechanism. **Scar PM-ZC189-02:** an exact
  arithmetic near-match between a definition's term and a measured slope is not
  evidence of causation; the test is to change the definition and re-measure.

## 6. Consequence for GAP-ZC172-01

a(N,g) now decomposes as:

  **a(N,g) = [first-passage escape null: (2α/g)·ln N, mechanism DERIVED,
  coupling law CONFIRMED zero-parameter, one constant α measured]
  + [engine excess: slope 0.74/ln N at g=32, ~2σ, still open]**

The null is no longer a numerical curve fitted from simulation — it is a law
with a derived form, a confirmed coupling dependence, and a single measured
constant. The registered ZC175 super-logarithmic growth (slope 1.57) is now
understood as: a genuine escape logarithm (≈0.42 at g=32 in a-units) + engine
excess (≈0.74) + seed-family inflation (≈0.4).

## 7. Next target (named, not attempted)

Derive α from the noise-dominated pre-climb: r random-walks with step ~N^(−1/2)
while drift ~ (g/2)r; the crossover sets r_eff and hence α. A first-passage
calculation with multiplicative noise. If α comes out closed-form, the entire
a(N,g) null becomes parameter-free and GAP-ZC172-01 reduces to the engine excess
alone.

## Files
`zc189_firstpassage_derivation.py` (form gate), `zc189_extrap.json`
(the extrapolation kill), `zc189_null_law.json` (7-point law),
`zc189_definition_test.json` (the definition-swap kill),
`zc189_coupling_gate.json` (zero-parameter coupling confirm).
