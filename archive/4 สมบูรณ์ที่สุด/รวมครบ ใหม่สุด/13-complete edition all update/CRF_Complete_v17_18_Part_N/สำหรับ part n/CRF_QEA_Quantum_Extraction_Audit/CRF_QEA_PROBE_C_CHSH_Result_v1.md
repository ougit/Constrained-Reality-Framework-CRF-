# PROBE-C — Result: Does CRF's entanglement machinery yield a CHSH bound, and where does it land relative to Tsirelson 2√2?

**Council probe under QEA Rule 0** (no new axioms/equations/interpretation; extract & test only).
**Auditor:** Shadow Council (Dirac formal track + Ougit parallel track; Hawking phase-structure guard).
**Status:** Audit finding. **Outside the ZC series.** Pure derivation + numerical verification on existing CRF objects.
**Target:** QEA Phase-4 Recommendation 2 — "D_KL → correlation bound: attempt a Bell/CHSH analogue from the entanglement definition; report honestly whether CRF reproduces, violates, or under-shoots Tsirelson."

**Pre-committed kill conditions (set before any number was computed):**
- **K1** structural primitives only — Born/Gleason (Part A), Cl(3,0)/I₃ (Part B), the entanglement definition verbatim (Part A line 1821); no fitted parameters.
- **K2** acceptable outcomes: 2 (classical), 2√2 (Tsirelson), 4 (algebraic), or "no bound derivable." Any other value → audit the probe formula before reading (PWA-14 / PM-PROBE-A-CONTAM-01 guard).
- **K3** every claim names the corpus object it runs on; tensor-product composition, where used, is tagged **ASSUMED** (it is nowhere derived in the corpus).
- **K4** E4 — no promotion past OBS/HYP from any single-domain coincidence.

**Kill-condition audit (post-run):** K1 ✅ · K2 ✅ (only 2 and 2√2 appeared) · K3 ✅ · K4 ✅.

---

## Verdict

**CRF lands AT Tsirelson 2√2 — conditionally — and the condition is precise: the composite-system (tensor-product) postulate, which the corpus does not derive. The D_KL adjacency definition alone is phase-blind and cannot certify anything beyond the classical bound 2. The Bell-violating resource lives entirely in the I₃-phase sector that CRF *does* derive (Cl(3,0)) but that the entanglement *definition* does not see.**

Answer to QEA's three-way question (reproduce / violate / under-shoot):
- **Reproduce (= 2√2), conditional on composition** — not above, not below.
- The corpus contains **both halves** of the quantum correlation structure — the Hilbert/Born layer (which saturates 2√2) and the phase sector I₃ (where the violation lives) — but the **bridge between two systems** (how possibility spaces compose) is the unbuilt piece.

---

## What was verified (machine, 3 branches; sources read first per PWA)

**Sources read verbatim before any computation:** Part A §Born Rule as Theorem (Gleason, dim ≥ 3; qubit closure via Busch); Part A line 1821 (Entanglement = D_KL(𝒞₁‖𝒞₂) → 0 in P; adjacency; SO(3)-projection separation; no signal); Part B (I₃² = −1 pseudoscalar); corpus-wide grep confirming **zero** tensor-product composite structure for paired systems and **zero** CHSH/Bell/Tsirelson occurrences (the two ⊗ families found are the mind-layer ledger formula and metric outer products — unrelated).

### Branch 1 — Born/Gleason layer + ASSUMED tensor composition → inherits and saturates 2√2

If two CRF systems compose as P₁⊗P₂ (**ASSUMED**, per K3) and measurement statistics follow the Born rule (which Part A holds as a *theorem* at 𝒞_min), then CHSH correlations are standard Hilbert-space correlations:

- singlet + optimal settings: **|S| = 2.828427 = 2√2 exactly** (saturation);
- 20,000 random measurement settings: max |S| = 2.8245 ≤ 2√2 (no excess — Tsirelson's bound is inherited as a theorem, with **zero free parameters**).

So the bound is T-canonical-grade *if* the composition postulate holds. The postulate is the gap (below).

### Branch 2 — The D_KL adjacency criterion, as written, is phase-blind

The criterion D_KL(𝒞₁‖𝒞₂) → 0 compares **distributions**. Tested on two states with maximally different Bell behaviour:

| State | D_KL(𝒞₁‖𝒞₂) | joint computational distribution | max \|S\| |
|---|---|---|---|
| quantum singlet | 0.000000 → "entangled" | (0, ½, ½, 0) | **2.828427** |
| classical correlated mixture | 0.000000 → "entangled" | (0, ½, ½, 0) — **identical** | **1.9995 ≤ 2** |

The two states have **identical** marginal and joint distributions (D_KL between them = 0 at every distribution level the criterion can access); they differ **only** in the off-diagonal I₃-phase structure. Hence:

> **FIND-PROBE-C-01.** The entanglement criterion "low D_KL in P," as written, is **necessary but not sufficient** for Bell violation. It certifies adjacency, not nonclassicality: it assigns "entangled" equally to a Tsirelson-saturating singlet and to a CHSH ≤ 2 classical mixture. A correlation bound built from the D_KL criterion alone can never exceed — or even certify — 2.

> **FIND-PROBE-C-02 (the layer reading).** The Bell-violating resource and the D_KL-visible structure are **one object in two states**: the distribution level (R_max-flavoured data, phase-blind) and the phase level (R₀/P, carried by I₃ = e₁e₂e₃). This is the same one-object-two-layers pattern as ZC112's lift — and it matches the session reflection that กระแส–คลื่น–ความเป็นจริง / จิต–บารมี are "รูปแบบของระบบปรากฏการณ์ บางสิ่งบางอย่าง ในสถานะที่ต่างกัน." Registered as a structural echo only (no weld; OBS-level per K4/E4).

### Branch 3 — Classical cap verified

Exhaustive deterministic strategies: max |S| = **2** exactly. (Guard rail confirming the probe formulas run on the right quantities — PWA-14.)

---

## Gap registered

> **GAP-PROBE-C-01 (the composition gap).** Derive from δ how two possibility spaces compose. The corpus derives P's Hilbert structure, dim ≥ 3, the Born measure, and the complex phase — for **one** system. It nowhere derives that two systems' joint possibility space is P₁⊗P₂ (zero occurrences). Until composition is derived (or an alternative composition rule is derived and the bound recomputed), the 2√2 result of Branch 1 remains **Conditional**. This is the precise sense in which CRF "has" Tsirelson: inherited through Gleason, pending one postulate.

**Sharpening note (corpus-internal route candidate, not executed — Rule 0):** the phase-sensitive object the entanglement criterion lacks already exists in the corpus: the Kuramoto order parameter r_jk (LEM-ZC107-01) **is** the off-diagonal scale. A future ZC paper could upgrade the criterion from "D_KL(𝒞₁‖𝒞₂) → 0" (necessary) to a (D_KL, r)-pair (candidate for sufficient), reusing ZC107 machinery without new axioms. Whether the composition gap itself yields to the ℤ₁₅/CRT machinery (THM-Z201's sector factorisation is the corpus's only derived "two independent subsystems" statement) is a second route candidate.

---

## Status summary

| Item | Status |
|---|---|
| QEA Rec 2 (CHSH from D_KL) | **Executed.** Answer: AT 2√2, conditional on composition; D_KL-only route capped at 2 |
| FIND-PROBE-C-01 (criterion necessary-not-sufficient) | Audit finding, machine-verified |
| FIND-PROBE-C-02 (one object, two layers; I₃ holds the resource) | Audit finding (OBS-level echo) |
| GAP-PROBE-C-01 (composition from δ) | **Open — the next load-bearing target in the quantum line** |
| Kill conditions K1–K4 | All honoured |

**Remaining QEA quantum line after this probe:** Rec 4 (uncertainty inequality) + GAP-PROBE-C-01 (composition) + the PROBE-A residue (proper/ontic ρ, currently E-gauge-blocked).

---

*PROBE-C v1 — June 2026. Audit only. Ougit Jarittum (ORCID 0009-0009-4451-6811, Zenodo 10.5281/zenodo.18977059).*
*Machine verification: probe_c_chsh.py — Branch 1: 2√2 saturated, no excess over 20k settings; Branch 2: phase-blindness demonstrated (identical distributions, CHSH 2.83 vs 2.00); Branch 3: LHV cap = 2 exact.*
