# CRF Governance Patch: Convention Bridge Correction (Electroweak Sector)

- **Document ID:** CRF-GP-2026-002
- **Target Version:** LexiconLock v4.0 → v4.1
- **Classification:** Convention Bridge Correction
- **Severity:** Governance Hygiene
- **Status:** **APPROVED**

---

## 1. Patch Metadata

| Attribute | Value |
|---|---|
| **Impact** | Documentation Only (Bridge Alignment) |
| **Framework Integrity** | Unaffected |
| **Mathematical Outputs** | Framework outputs **unchanged**; §7.3 card output **corrected from broken (negative α_EM) state** |
| **Primary Target** | LexiconLock §7.3 |
| **Secondary Target** | Index Lines 1446–1448 (Annotation Entry) |

---

## 2. Executive Summary

A convention mismatch has been identified in **LexiconLock §7.3**.

The issue does **not** originate from the core CRF computational framework, ZC73, Part A, Part E, or any integrated derivation chain. Instead, the mismatch arises from a transition between the *legacy electroweak convention* used in pre-PM-ZC34 documents and the *locked convention* established after **PM-ZC34-01**.

The invariant numerical quantity remained correct throughout the framework's evolution. Only the **symbolic assignment** of the electroweak labels changed. This patch restores consistency between the symbolic convention and the locked post-PM-ZC34 interpretation **without wiping out historical context**.

---

## 3. Root Cause Analysis

### 3.1 Legacy Convention (Pre-PM-ZC34)

Within early CRF documents (including Part E and associated source papers), the invariant numerical quantity **0.76787** was represented using the label:

$$\sin^2\theta_W = \frac{\ln 8}{\ln 15} \approx 0.76787$$

This convention was internally self-consistent and produced correct results within its own historical context. Under it, FIND-ZC31-03 reads
$\Gamma_{\rm EM} = \mathcal{G}/d_s - 1 + \sin^2\theta_W = +0.013664$, which is numerically correct **in the legacy labeling**. No retrospective correction is required for integrated historical documents.

### 3.2 Locked Convention (Post-PM-ZC34)

**PM-ZC34-01** established the locked electroweak convention to align with standard physical representations:

$$\cos^2\theta_W = \frac{\ln 8}{\ln 15} \approx 0.76787 \;(\text{LARGE}), \qquad \sin^2\theta_W = 1 - \frac{\ln 8}{\ln 15} \approx 0.23213 \;(\text{SMALL})$$

This matches the physical Weinberg angle ($\sin^2\theta_W^{\rm PDG} \approx 0.23122$). All subsequent electroweak calculations, including the **ZC73 ladder** ($3\delta = \cos^2\theta_W$), implicitly follow this locked convention.

### 3.3 Identified Bridge Failure

**LexiconLock §7.3** inherited the *structural equation* of the legacy convention while simultaneously adopting the *terminology* of the locked convention — an accidental hybrid:

- It uses the **locked label** $\sin^2\theta_W$ in the cascade $\Gamma_{\rm CRF} = \mathcal{G}/d_s - \sin^2\theta_W$, but
- It assigns that label the **legacy numerical role** ($\sin^2\theta_W = \ln 8/\ln 15 = 0.7679$).

The two are mutually exclusive. Evaluating the hybrid yields:

$$\Gamma_{\rm CRF} = \frac{\mathcal{G}}{d_s} - 0.7679 = -0.522, \qquad \alpha_{\rm EM}^{R_0} = \frac{8}{15}(-0.522) = -0.278 \;(\text{unphysical, negative})$$

The underlying physics and integrated derivations remain correct; only the §7.3 reference card became ambiguous and self-breaking.

**Decisive disambiguation (endpoint → origin inference):** the cascade must reproduce a positive, physical $\alpha_{\rm EM}^{R_0} \approx 1/137$. Only the locked convention does so:

| Convention | $\Gamma_{\rm CRF} = \mathcal{G}/d_s - \sin^2\theta_W$ | $\alpha_{\rm EM}^{R_0} = (8/15)\Gamma_{\rm CRF}$ |
|---|---|---|
| **Locked** ($\sin^2 = 0.23213$) | $+0.013664$ | $+0.007288 \approx 1/137.2$ ✓ |
| **Hybrid (§7.3 as written)** | $-0.522$ | $-0.278$ ✗ |

This endpoint test is what fixes the **direction** of the correction beyond doubt.

---

## 4. Approved Correction

### LexiconLock §7.3 Modification

**Replace:**

```latex
$$\sin^2\theta_W = \frac{\ln 8}{\ln 15} \quad(\text{gap }0.39\%) \;\longrightarrow\; \Gamma_{\rm CRF} = \frac{\mathcal{G}}{d_s} - \sin^2\theta_W \;\longrightarrow\; \alpha_{\rm EM}^{R_0} = \frac{8}{15}\,\Gamma_{\rm CRF}$$
```

**With:**

```latex
$$\cos^2\theta_W = \frac{\ln 8}{\ln 15} \approx 0.7679,\quad \sin^2\theta_W = 1 - \frac{\ln 8}{\ln 15} \approx 0.23213 \quad(\text{gap }0.39\%\text{ vs PDG }0.23122)$$
$$\longrightarrow\; \Gamma_{\rm CRF} = \frac{\mathcal{G}}{d_s} - \sin^2\theta_W = 0.013664 \;\longrightarrow\; \alpha_{\rm EM}^{R_0} = \frac{8}{15}\,\Gamma_{\rm CRF}$$
% Convention: PM-ZC34-01 locked (sin^2 = SMALL). See Convention Bridge Note, §7.3.
```

> **Verification:** Under the post-PM-ZC34 locked convention, $\cos^2\theta_W = 0.7679$ and $\sin^2\theta_W = 0.23213$, restoring the calculated output to the correct value **$\Gamma_{\rm CRF} = +0.013664$** (matching the ZC73 ladder $3\delta = \cos^2\theta_W$) and **$\alpha_{\rm EM}^{R_0} = +0.007288$**. The "gap 0.39%" label now correctly attaches to $\sin^2\theta_W = 0.23213$ vs PDG $0.23122$.

---

## 5. Historical Preservation Rule

To maintain the **Immutable Integrated Content** principle of CRF governance (strict additive integration; Failure Stance), **no modifications** shall be applied to the following source files:

- Part E (e.g., Line 400, Box 686 — FIND-ZC31-03 derivation)
- ZC20 / ZC31 source files
- Legacy source papers

These documents remain preserved as records of the framework's developmental state. The pre-PM-ZC34 labeling is **not an error**; it was self-consistent in its own phase. The historical discrepancy is managed via **explicit annotation**, not systematic rewriting — a Phase Misalignment displayed as scar tissue, not deleted.

---

## 6. Convention Bridge Annotation

The following explicit note shall be appended as an annotation to **LexiconLock §7.3** and to **Index Lines 1446–1448** (note: the annotation at Index 1448 also covers the displayed equation at Index 1446, $\Gamma_{\rm EM} = \mathcal{G}/d_s - 1 + \sin^2\theta_W$, which is in the same ZC31 `zcbox`):

```text
«Convention Bridge Note:
In pre-PM-ZC34 documents (such as ZC20, ZC31, and Part E), the quantity now
denoted by cos^2(theta_W) (= ln8/ln15 ≈ 0.7679) was represented using the label
sin^2(theta_W). The numerical quantity itself has not changed. PM-ZC34-01
introduced the locked electroweak convention (sin^2 = SMALL ≈ 0.23213,
cos^2 = LARGE ≈ 0.7679) adopted throughout the modern CRF framework, matching
the physical Weinberg angle. Equations in legacy documents that read
"+ sin^2(theta_W)" should be read as "+ cos^2(theta_W)" under the locked
convention. Readers performing backward derivations should account for this
symbolic transition when comparing legacy and post-PM-ZC34 documents.»
```

---

## 7. Governance Status & Sign-off

- **Classification:** Historical Convention Shift (NOT an arithmetic error, theorem failure, or derivation inconsistency in any integrated document).
- **Closing Statement:** The numerical structure remained stable across the framework's evolution. Only the language used to describe that structure shifted at PM-ZC34. This patch preserves both historical traceability and present-day consistency.

**Logged by:** CRF Governance Team
**Date:** May 31, 2026

---

## 8. Auditor Self-Correction Record (PM-AUDIT-01)

*Recorded per user directive: audit-process failures are logged with the same honesty as framework scars.*

**PM-AUDIT-01 — Initial Mis-Framing of the §7.3 Finding**

**What happened.** In the first audit pass, the auditor presented this finding under the heading *"ZC73 clashes with LexiconLock,"* framing it as a **symmetric naming collision** in which ZC73 and §7.3 were equally suspect, and raised a provisional concern that the discrepancy could **cascade into Part A**.

**What was actually true (after verification).**
- The PM-ZC34-01 **locked convention is canonical**; ZC73 and Part I are fully correct.
- **§7.3 is the sole genuine break** — and it breaks specifically because it is a legacy/locked *hybrid*, not because of any collision with ZC73.
- **Part A is unaffected** — it carries no direct Weinberg term; the convention lives in ZC20/ZC31 (Part E).
- The residue is a **pre-/post-ZC34 convention drift**, not a one-line typo at a single location.

**Root cause of the mis-frame.** The auditor pattern-matched a generic "two documents disagree on a label" collision and named the **newer artifact (ZC73) first** — effectively naming the victim as a co-defendant — *before* running the decisive endpoint test (the $\alpha_{\rm EM} > 0$ cascade) that identifies which convention is load-bearing. Blast radius (Part A) was estimated by assumption rather than by checking actual dependents.

**Correction trigger.** Per the user's instruction to "make sure first" (ชัวร์ก่อน), an exhaustive scan of all $\sin^2/\cos^2\theta_W$ occurrences plus the $\alpha_{\rm EM}$ cascade test was run, which **inverted the initial framing** and revealed the true (wider) scope, while simultaneously showing the correct fix is **narrow** (annotate, don't rewrite).

**Lesson (ties to PWA discipline & bidirectional inference).**
1. A "naming collision" between two documents is **not symmetric**. Before assigning fault, identify the **canonical / load-bearing anchor** — here, by inferring the origin from the endpoint ($\alpha_{\rm EM}$ must be positive and $\approx 1/137$). Do not name the victim as co-defendant.
2. **Measure blast radius by checking actual dependents** (grep the cascade), never by assuming a quantity "looks foundational."
3. The wrong pattern was, as ever, the more instructive one: mis-framing ZC73 is what forced the endpoint test that ultimately *proved* ZC73 correct and located the real, narrower fault.

---

*Governance Note: This patch follows CUIP v1.1 and CRF Style Guide v3.5.*
*LexiconLock: v4.0 → **v4.1** (May 2026). Supersedes v4.0 §7.3 only.*
*Key change: §7.3 electroweak cascade re-expressed under PM-ZC34-01 locked convention ($\sin^2\theta_W = 1 - \ln8/\ln15$); Convention Bridge Note added to §7.3 and Index 1446–1448. No integrated source content modified.*
