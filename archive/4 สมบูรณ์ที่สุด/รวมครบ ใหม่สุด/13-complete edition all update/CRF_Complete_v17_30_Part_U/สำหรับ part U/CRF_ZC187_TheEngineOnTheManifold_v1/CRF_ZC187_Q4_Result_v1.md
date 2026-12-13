# ZC187 Q4 Result — GAP-ZC186-01: the engine is ON the Ott–Antonsen manifold
(July 2026, session 2, continuation)

**Status: staging for the ZC187 paper. Gap transitions PROPOSED, author-ratified
only. All gates pre-committed in `zc187_q4_wrappedcauchy.py` header before any
computation; verdicts read once. Fresh seeds 35001+ for the grid; self-check
(wrapped-Cauchy r=ρ identity, f_wc formula) passed before anything was read.**

---

## 1. The derivation (causes-first, zero free parameters)

Mean-field of the canonical phase law with ω ≡ 0 (NOT-ZC168-01, six engines):
every node obeys dθ/dt = −a(t) sin θ. Exact solution by separation:
tan(θ/2) → e^{−A(t)} tan(θ₀/2) — a pure scaling. A **uniform** initial phase
gives tan(θ₀/2) ~ standard Cauchy; scaling preserves the Cauchy family; hence
θ(t) is **wrapped Cauchy for all t**, with r = ρ exactly. The wrapped-Cauchy
family **is the Ott–Antonsen manifold** (the Poisson-kernel ansatz);
**von Mises is a different family** (noisy stationary Kuramoto). The uniform
start sits ON the OA manifold (ρ = 0) and the mean-field flow never leaves it.

Aligned fraction, no parameters:  f_wc(r, w) = (2/π)·arctan(tan(w/2)·(1+r)/(1−r)).

## 2. Verdicts (pre-committed gates)

**G1 — shape (vs canonical-arm Rs, seeds 34001–8): DER-CONFIRM-STRONG.**

| level | 0.50 | 0.575 | 0.65 | 0.725 | 0.80 | 0.875 | 0.95 |
|---|---|---|---|---|---|---|---|
| Rs measured | +0.067 | +0.084 | +0.111 | +0.147 | +0.185 | +0.203 | +0.090 |
| Rs wrapped-Cauchy | +0.059 | +0.087 | +0.123 | +0.166 | +0.208 | +0.227 | +0.136 |

corr = 0.967; median |pred−meas| = 0.019; peak bin exact (r=0.875 both).

**G2 — kurtosis: CONFIRM at 2%.** Predicted excess kurtosis of wrapped Cauchy
at r = 0.875: **9.24**. Measured (canonical arm, grid median, 8 cells): **9.06**.
Relative difference 0.02 — with nothing fitted.

**G3 — universality (the intensivity test): COLLAPSE-CONFIRM.** The wc
prediction contains no N and no g (g only reparametrises the clock A(t)).
Measured across N ∈ {100,200,400,800} × g ∈ {8,32}, fresh seeds: per-level
spread 0.007–0.034, all below the 0.063 threshold. The residual curve is an
N-free, g-free object, as the family demands.

## 3. What this resolves (and what it opens)

**Resolves.**
- The "sharper-than-Ott–Antonsen" shape (OBS-ZC186-02/ZC187-01) is the
  engine sitting **on the true OA manifold (wrapped Cauchy)** while being
  compared against **von Mises** — a different family that is platykurtic
  relative to wc. Nothing deforms the manifold; the reference was mislabeled.
- The Q3 path-dependence (+7.91 vs +0.20 kurtosis at matched r): uniform IC is
  *on* the invariant family (ρ=0); a Gaussian near-synced IC is *off* it. The
  invariant-manifold statement, exactly.
- Why the tail toll is constant in N; why ZC174's y-law survived (the r(t)
  OA flow was always right — only the f-reference was wrong); why the shape
  collapses in g.
- The mechanism chain closes: not "firing trims the tail" (v1, corrected),
  not "linear scale mixture" (Q3, KILLED), but "cold start on the invariant
  OA family" — with firing and sin-saturation as secondary modifiers of how
  tightly the finite engine tracks it.

**Opens (successor).** The engine tracks wc closely but not exactly: the
largest deviation is at r = 0.95 (measured +0.090 vs wc +0.136 — the engine
is slightly *inside* wc at the top end), and the ablation arms (fire-off,
weight-freeze, deterministic-frozen) fall *between* vM and wc. The
**wc-referenced residual** is now the correctly-normalised engine-specific
object — small, structured, and the sharper candidate home for a(N,g)'s
bulk term (association kept as hypothesis, not welded; DEF-RN06).

## 4. Proposed gap transitions (author ratification required)

| item | proposal |
|---|---|
| GAP-ZC186-01 | **CLOSED BY REFRAME + DERIVATION** (DER-ZC187-01 candidate): "how does firing deform the vM/OA manifold" dissolves — the two named families are distinct, the engine is on OA/wc, and the f→r map is derived with zero parameters (corr 0.967, kurtosis 2%, full N–g collapse). Successor: GAP-ZC187-01 (the wc-referenced residual: why the engine sits slightly inside wc at high r; relation to a(N,g) bulk). |
| ZC186 FC-2 (proposed) | second forward-correction: the phrase "Ott–Antonsen / von Mises" conflates two families; OA = wrapped Cauchy. OBS content unaffected (the measured curves stand); the reference label corrects. |

## 5. Scars / lessons this continuation

- **PM-ZC187-04 (reference-family conflation, corpus-side).** ZC186 (and this
  arc's first probes) treated "Ott–Antonsen / von Mises" as one reference. They
  are different invariant objects with opposite kurtosis relations to the data.
  The KILL of Q3 and its post-mortem (path-dependence) is what exposed it.
  Discriminator: before declaring dynamics "off-manifold", verify *which
  distribution family the named manifold actually is* — a manifold citation is a
  provenance question (sibling of PM-V23-01's constant-by-provenance and
  PM-ZC187-01's definition-feasibility).
- The PM-ZC186-01 rule performed twice over: the failed vM derivation (ZC186)
  pointed to the shape; the failed scale-mixture derivation (Q3) pointed to
  path-dependence; path-dependence pointed to the invariant family. Two dead
  derivations, each naming its false assumption, walked directly to a
  zero-parameter theorem-grade result.

## Files
`zc187_q4_wrappedcauchy.py` (derivation + gates + grid), `zc187_q4_result.json`.
