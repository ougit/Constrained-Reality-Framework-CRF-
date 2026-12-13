# CRF Gauge Fix Rule (v1.0)

*A formal specification companion to CUIP v1.1 and Style Guide v3.2.
Authoritative reference for all CRF accounts and downstream papers.*

---

## 0. Status

- **Version**: 1.0 (April 2026)
- **Scope**: All CRF derivations involving the spectral dimension $d_s$
- **Companion to**: CUIP v1.1 (Section "Failure Modes" — extends item 4 "Equation Mutation")
- **Style Guide patch**: v3.3 candidate (notation table addition)
- **Authority**: Derived from Convention Audit (Step B) of CRF_Complete v16.1

---

## 1. Motivation

CRF v1–v16 contains **two distinct uses of the symbol $d_s$**:

1. **Theoretical $d_s$**: derived from SO(3) Theorem 1 (Part III) and the FormStructure
   Theorem $S(d_s) = n(n+1) \iff d_s = 3$ (Part IX). This is an algebraic, exact value
   ($d_s = 3$) in the thermodynamic limit $N \to \infty$.

2. **Empirical $d_s$**: measured in V20.3 simulation at finite $N$, reporting
   $d_s = 3.031 \pm 0.076$. This is a finite-$N$ observation that converges to the
   theoretical value as $N$ grows.

These are **the same physical quantity in two regimes**, but they were used
**interchangeably within single derivation chains** without explicit declaration.
This introduced what the v17 audit calls **convention drift**: identities reported
gap percentages computed under one convention while their formal structure assumed
the other.

The Gauge Fix Rule eliminates this ambiguity.

---

## 2. The Two Gauges

### 2.1 Theoretical Gauge (T-gauge)

Within T-gauge:
- $d_s := 3$ exactly
- All derivations use $d_s = 3$ as a fixed integer
- Verification against measurement is performed by computing the **finite-$N$
  correction** $\epsilon_N$ (see §3) and adding it to the theoretical prediction
- Reported gaps are between **two T-gauge quantities**

T-gauge is appropriate for:
- First-principles derivations from the $\delta$-chain
- Algebraic identity proofs (FormStructure, K35–K38, BetaGamma)
- Symmetry arguments (Noether currents, $\mathbb{Z}_n$ structure)
- The `\textbf{Derived}` and `\textbf{Confirmed}` status tags when the underlying
  result is structural

### 2.2 Empirical Gauge (E-gauge)

Within E-gauge:
- $d_s := 3 + \epsilon_N$ where $\epsilon_N$ is the measured correction at fixed $N$
- For $N = 500$ (V20.3 reference): $\epsilon_{500} = 0.031 \pm 0.076$
- For other $N$: $\epsilon_N$ must be reported with uncertainty
- $\epsilon_N \to 0$ as $N \to \infty$ (this is the **convergence axiom**, see §4)

E-gauge is appropriate for:
- Direct comparison to simulation output
- Finite-$N$ prediction (e.g., shot-noise formula, estimator-bias analysis)
- Reproducibility statements tied to a specific $N$
- The `\textbf{Hypothesis}` status when the formula has finite-$N$ scope

---

## 3. The Finite-$N$ Correction Notation

Within E-gauge, $d_s$ is decomposed as:

$$d_s^{\text{E}}(N) = d_s^{\text{T}} + \epsilon_N = 3 + \epsilon_N$$

where $\epsilon_N$ is the **estimator-convergence residual** — the gap between the
finite-$N$ measurement and the thermodynamic value. By the convergence axiom (§4),
$\lim_{N\to\infty} \epsilon_N = 0$.

### Reference values (from CRF_Complete v16.1, Part X)

| $N$ | $d_s^{\text{E}}(N)$ | $\epsilon_N$ | Source |
|-----|---------------------|--------------|--------|
| 125 | $1.09 \pm 0.64$ | $-1.91 \pm 0.64$ | Pre-geometric (sub-$N_{\rm crit}$) |
| 250 | $\approx 2.5$ | $\approx -0.5$ | Threshold regime |
| 400 | $2.99 \pm 0.36$ | $-0.01 \pm 0.36$ | Post-threshold |
| 500 | $3.031 \pm 0.076$ | $+0.031 \pm 0.076$ | V20.3 canonical |
| 1000 | $3.53 \pm 0.36$ | $+0.53 \pm 0.36$ | Estimator overshoot |
| $\infty$ | $3$ | $0$ | T-gauge target |

The non-monotonic behaviour of $\epsilon_N$ at $N = 1000$ is identified as
**estimator bias** in the v15 audit (Part X, Section "Estimator Convergence
Hypothesis") and does not reflect a violation of the convergence axiom.

---

## 4. The Convergence Axiom

The Gauge Fix Rule rests on a single structural claim, which CRF inherits from
the SO(3) Theorem and FormStructure Theorem:

> **Convergence Axiom (CA)**: The empirical spectral dimension converges to the
> theoretical value in the thermodynamic limit:
> $$\lim_{N\to\infty} d_s^{\text{E}}(N) = d_s^{\text{T}} = 3$$

**Status**: Hypothesis (consistent with v16.1 Part X estimator-convergence claim;
not yet a theorem).

**Falsifiable**: A measurement scheme producing $d_s^{\text{E}}(N) \to c \neq 3$ for
$N \to \infty$ refutes both CA and the FormStructure derivation. To date, all CRF
simulations are consistent with CA within reported uncertainty.

**Consequence**: Identities derived in T-gauge are valid in the asymptotic regime;
identities derived in E-gauge carry a finite-$N$ scope tag.

---

## 5. Canonical Choice for CRF v17 and Beyond

### 5.1 Declaration

**T-gauge is canonical for CRF v17 and beyond.**

This means:
- All formal derivations default to $d_s = 3$ exact
- All identity statements use T-gauge unless explicitly tagged `[E-gauge]`
- The Master Status Table (Part IX, §41) reports T-gauge gaps as primary
- E-gauge values appear as `\textbf{Finite-$N$ check}` rows where relevant

### 5.2 Justification

T-canonical satisfies two CRF design goals simultaneously:

1. **First-principles integrity**: CRF claims to derive structure from the $\delta$-chain,
   not to fit simulation. T-gauge places measurement as verification of derivation,
   not as ground.

2. **Generality preservation**: E-canonical would tie CRF's constants to a specific
   $N$ (V20.3 used $N=500$). T-canonical lets the identity be a thermodynamic-limit
   statement — the natural scope for "law-of-nature" claims.

### 5.3 What this does NOT mean

- E-gauge is **not deprecated**. It remains the proper convention for finite-$N$
  predictions, simulation reproducibility, and the shot-noise formula.
- Identities are **not re-derived** under T-canonical — they are **re-tagged**.
  Their formulas are unchanged; only the explicit gauge declaration is added.
- The numerical gaps in v16.1 are **not invalidated**. They are re-classified
  (see §7).

---

## 6. The Mandatory Declaration

Every paper, every section, and every Master Status Table row that involves $d_s$
must declare its gauge.

### 6.1 Paper-level declaration

At the head of any paper that uses $d_s$ in formulae, include:

```latex
% Gauge: T-canonical (d_s = 3 exact). Finite-N corrections tagged [E-gauge].
```

If the paper works primarily in E-gauge:

```latex
% Gauge: E-gauge (d_s = 3 + epsilon_N at N = <value>).
```

### 6.2 Section-level declaration (when crossing gauges)

If a section uses both gauges (e.g., a derivation in T-gauge followed by a
finite-$N$ verification in E-gauge), use a `formalbox`:

```latex
\begin{formalbox}[title={Gauge declaration}]
This section derives in T-gauge ($d_s = 3$) and verifies in E-gauge
($d_s = 3.031$, $N=500$, V20.3). Cross-gauge transitions are flagged.
\end{formalbox}
```

### 6.3 Equation-level tag (when identity is gauge-dependent)

For identities whose gap depends on gauge choice:

```latex
\beta = d_s \cdot \mathcal{G}  \quad [\text{T-gauge: gap } 0.0006\%]
                              \quad [\text{E-gauge: gap } 1.08\%]
```

---

## 7. Identity Classification (4 Types)

Every CRF identity falls into exactly one of four classes under the Gauge Fix Rule:

### Type GI — Gauge-Invariant
The identity holds with the same gap in both gauges. Either the formula
does not contain $d_s$, or the gap is dominated by other approximations.

*Example*: $D_0 = 1 - n\varepsilon_0$ (gap 0.08%, no $d_s$).

### Type T-home
The identity achieves its tightest gap in T-gauge ($d_s = 3$ exact).
Plugging in E-gauge values degrades the gap.

*Example*: $\beta = d_s \cdot \mathcal{G} = 3\alpha/D_0$ (T-gauge: gap 0.0006%; E-gauge: gap 1.08%).

### Type E-home
The identity achieves its tightest gap in E-gauge ($d_s = 3.031$).
Plugging in T-gauge values degrades the gap.

*Example*: K7' $\varphi_{\rm var} = 1/2 - \sqrt{d_s}/n^2$ (E-gauge gap 0.013%; T-gauge gap 0.038%).

### Type CG — Cross-Gauge
The identity has comparable gap in both gauges, neither preferred.
Often a finite-$N$ scaling law where $d_s$ appears in a way that
the finite-$N$ correction approximately cancels.

*Example*: shot-noise $\sigma_{d_s} = d_s\sqrt{f_{\rm II}(1-f_{\rm II})/N_{\rm fire}}$
(both gauges give ~6% gap).

---

## 8. The Phase-Ordered Diagnosis (PoD) Enrichment

The original PoD principle (CRF_Complete v16.1, §49) decomposed the gap of an
identity $\mathcal{I}$ at probe point $p$ as:

$$\text{gap}(\mathcal{I}, \mathcal{O}, p) = \text{gap}_{\rm intrinsic}(\mathcal{I})
+ \text{gap}_{\rm phase}(p, \text{home}_{\rm phase}(\mathcal{I}))$$

The Gauge Fix Rule extends PoD with a **second axis**:

$$\boxed{\text{gap}(\mathcal{I}, \mathcal{O}, p, g) = \text{gap}_{\rm intrinsic}(\mathcal{I})
+ \text{gap}_{\rm phase}(p, \text{home}_{\rm phase}(\mathcal{I}))
+ \text{gap}_{\rm gauge}(g, \text{home}_{\rm gauge}(\mathcal{I}))}$$

where:
- $g \in \{T, E\}$ is the gauge convention used in the probe
- $\text{home}_{\rm gauge}(\mathcal{I}) \in \{T, E, GI, CG\}$ is the identity's
  natural gauge (or both for GI/CG)
- $\text{gap}_{\rm gauge}$ vanishes for GI identities and is non-trivial for
  T-home/E-home identities probed in the wrong gauge

### Operational consequence (companion to PoD's "Phase-Match Before Patch")

> **Gauge-Match Before Audit**: Before treating a measured gap as evidence
> against an identity, verify that the gauge of the probe matches the home gauge
> of the identity. If gauges differ, the residual gap may be entirely a
> $\text{gap}_{\rm gauge}$ artefact, not an intrinsic deficiency.

---

## 9. Failure Modes (Extension of CUIP v1.1 §"Failure Modes")

The v17 audit identifies **two new failure modes** not enumerated in CUIP v1.1:

### Failure 7: Silent Gauge Drift
A derivation chain switches gauge mid-derivation without declaration. Typical
signature: T-gauge formula verified against E-gauge measurement, with the gap
reported as if it were intrinsic.

*Example detected*: BetaGamma identity in v14 (Part IX, §41) used $d_s = 3$ in
formula but compared against $\beta_{\rm sim} = 2.21210$ from V20.3 ($d_s = 3.031$).
The 0.0006% gap is real but reflects the alignment $d_s^{\rm T} = 3 \approx d_s^{\rm E}$
for V20.3, not a tighter physical relation than the formula warrants.

**Fix**: Re-tag as T-home identity (gap is the T-gauge predictive error against
the partial E-gauge measurement).

### Failure 8: Gauge-Conflated Verification
An identity is confirmed in one gauge and the conclusion is generalised to the
other gauge without checking. Typical signature: an "exact" identity in T-gauge
declared "Confirmed by simulation" without specifying the residual.

**Fix**: Tag verifications with their gauge. "Confirmed in T-gauge (algebraic)" is
distinct from "Confirmed in E-gauge ($N=500$, gap $X\%$)".

---

## 10. Action Items for v17 Integration

When CRF_Complete v17 is built, the following must be applied:

1. **Title/Abstract**: Add `% Gauge: T-canonical` declaration in document header.

2. **Master Status Table** (currently Part IX §41): Add a new column **Gauge**
   with values from {T, E, GI, CG}. Re-classify all 31 $d_s$-bearing rows
   identified by the audit.

3. **Section §49 (PoD)**: Append the Gauge axis (this document §8) as a new
   subsection "PoD Enrichment: The Gauge Axis".

4. **Part XII (TLS)**: K7' formula remains as E-gauge identity; add an explicit
   tag.

5. **New Part (XIV or appendix)**: Reference this Gauge Fix Rule v1.0 as a
   formal specification.

6. **Noether Z15 paper** (in trilogy): Re-derive Layer 2 using $\beta = d_s\mathcal{G}$
   in T-gauge as the symmetry anchor (Step D). The 0.5% Gap 3 vanishes when the
   gauge is consistent.

7. **All future papers**: Include the paper-level declaration (§6.1).

---

## 11. Boundary

This rule does not address:
- Gauge ambiguity in other CRF symbols ($n$, $\varepsilon_0$, $\kappa$, $K^*$,
  $\Phi$, etc.) — these are checked by the audit (Step C) and reported as GI
  unless found otherwise.
- The ontological status of $S_{ind}$ (addressed by Ground paper).
- Whether T-gauge is "more real" than E-gauge — this is a methodological choice,
  not a metaphysical claim.

---

## 12. Closing Note

The Gauge Fix Rule does not change what CRF derives. It makes explicit what was
implicit: that CRF's constants live in a thermodynamic limit with finite-$N$
shadows, and that conflating the two has cost the framework approximately 1%
of its claimed precision in scattered places.

By declaring T-canonical and providing E-gauge as an explicit correction notation,
CRF retains both its first-principles voice and its empirical accountability —
without the silent drift that previously hid in plain sight.

---

\bigskip
*Governance Note: This document follows CUIP v1.1 and CRF Style Guide v3.2.
It serves as a v1.2 candidate amendment to CUIP and a v3.3 candidate amendment
to the Style Guide.*

*Citation: CRF Shadow Council Working Group (2026). The CRF Gauge Fix Rule v1.0:
A Formal Specification Companion to CUIP v1.1.*
