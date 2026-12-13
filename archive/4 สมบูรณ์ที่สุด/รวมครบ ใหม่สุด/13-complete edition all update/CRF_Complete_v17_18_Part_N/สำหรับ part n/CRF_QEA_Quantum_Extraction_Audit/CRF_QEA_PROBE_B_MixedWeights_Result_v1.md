# PROBE-B — Result: Are the mixed-state weights δ-forced?

**Council probe under QEA Rule 0** (no new axioms/equations/interpretation; extract & test only).
**Auditor:** Shadow Council (Dirac formal track + Ougit parallel track + Turing halting/decidability guard).
**Status:** Audit finding. **Outside the ZC series.** Pure derivation + numerical verification on existing CRF objects.
**Follows:** PROBE-A (which left R2 — "are the mixture weights δ-forced?" — as the open route to upgrading the improper mixture).

---

## The question (decisive form)

PROBE-A found the `𝒞 > 𝒞_min` regime is an **improper mixed state** `ρ_eff = diag(P̄_nb)`, but its weights `P̄_nb` entered as an environmental input (R2 = FAIL). PROBE-B tests whether that failure is removable:

> Does the δ-counting measure of Axiom 0 extend to **count configurations** in the CLM-RN04 equivalence class, so that the weights `P̄_nb` become δ-forced (Zero-Free-Parameter compliant) rather than environmental?

If yes → R2 flips to PASS and the improper mixture is fully δ-derived. If no → the weights are irreducibly environmental, which is itself a finding about where CRF's quantum structure ends.

## What δ-counting is actually defined over (verbatim from source)

- **Axiom 0 (Part A, line 1587):** "δ-operations constitute a counting measure **on P**" — and `P = {s | s distinguished, unresolved}` is the space of **states (outcomes)**, not configurations.
- **Part G (line 2753):** "the δ-chain generates distinguishable **charge configurations**" — but these are counted by the **ℤ₁₅ / φ(15) group structure** (finite, δ-derived: `|Ẑ₁₅| = 15`, `φ(15) = 8`).
- **`P̄_nb` (Part A, lines 2746–2753):** the neighbour-averaged prior is built from **domain geometry**: locking fraction `ρ = 1 − ½(n_d/N)^{1/d_s}`, with the boundary fraction `f_b = (n_d/N)^{1/d_s}`, evaluated at `n_d = 8, N = 500, d_s = 3`.
- **Critical gauge fact (Part A, lines 157, 196, 1743):** `N` is a **finite-N simulation parameter**; `(n_d/N)^{1/d_s}` is tagged **[E-gauge]** (finite-N correction), explicitly **not** T-canonical. The T-canonical / δ-clean object is the `N → ∞` thermodynamic limit (TLS v2).

## What PROBE-B found (verified numerically)

**Three candidate δ-measures, three weight vectors — none matches the generic `P̄_nb`:**

| δ-measure | Forces weights | Mixed state it gives |
|---|---|---|
| δ-counting over **states** (uniform on P) | `(1/n,…,1/n)` | **Maximally mixed** `ρ = I/n`, `S = ln n = 2.079` |
| δ-counting over **ℤ₁₅/U(15) configs** (Part G) | rational, denominators 15 or 8 | group-indexed, **but** carries no lattice factor |
| **`P̄_nb`** (the actual mixture) | carries `f_b = (n_d/N)^{1/d_s} = 0.252` at N=500 | **irrational, environment-size-dependent** |

The generic `P̄_nb` carries the **finite-N boundary factor `f_b`**, which the two δ-derived measures cannot produce without importing `N` (the environment size).

**But the two *endpoints* are δ-clean** (this is the informative part):

- **`N → ∞` (thermodynamic limit):** `f_b → 0`, locking `ρ → 1` ⟹ neighbours all peak on one category ⟹ `P̄_nb → δ_k` (**pure**, `S → 0`).
- **No domains (pre-lock / disordered):** neighbours equidistributed ⟹ `P̄_nb → uniform = I/n` (**maximally mixed**, `S → ln n`).

Everything strictly between (`0 < S < ln n`) is indexed by `f_b` — an E-gauge, environment-dependent quantity.

```
 pure  ●━━━━━━━━━━━━━━━━━━━━━━━━━━━●  maximally mixed (I/n)
 S=0   │←——— indexed by f_b ———→│  S=ln n
 (N→∞) │   (E-gauge, NOT δ)     │  (no locking)
   δ-clean endpoint        δ-clean endpoint
```

## Verdict

**No — the mixture weights are NOT δ-forced in the generic case. They are δ-forced only at the two extremes (pure, and maximally-mixed `I/n`); every intermediate mixed state's weights are set by the finite-N boundary fraction `f_b = (n_d/N)^{1/d_s}`, an E-gauge (environment-size) quantity outside the T-canonical δ-chain.**

This **confirms PROBE-A's R2 = FAIL and explains it structurally**: the weights are environmental precisely because they live in the finite-N [E-gauge] sector, not the T-canonical δ-sector. The improper mixed state's *existence* and *ignorance ensemble* are δ-grounded (PROBE-A), but its *specific weights* are not — they encode the environment (lattice occupancy), exactly as a reduced density matrix inherits its weights from the system it was traced out of.

This is a clean, honest result and **fully consistent with standard QM intuition**: a reduced/improper mixed state's weights *should* depend on the environment. CRF reproduces that dependence rather than spuriously deriving it from δ. Reporting otherwise would have been a Zero-Free-Parameter violation dressed as a success.

## Proposed registrations (for Council ratification — not yet written into any paper)

- **FIND (endpoint δ-rigidity):** The mixed-state weight `P̄_nb` is δ-forced exactly at the two endpoints — pure (`N → ∞` lock limit) and maximally mixed (`I/n`, no locking) — with the interior indexed by the finite-N boundary fraction `f_b = (n_d/N)^{1/d_s}`. *Status: candidate DER (both limits are clean); the interior dependence on `f_b` is exact.*
- **GAP (interior weights are E-gauge):** Intermediate mixture weights (`0 < S < ln n`) are not reachable by T-canonical δ-counting; they require the environment size `N`. This is the **precise residue** of PROBE-A's R2. *Not closable without making `N` δ-derived — which the corpus does not do (N is a finite-N simulation parameter).*
- **OBS (environmental-weight correspondence):** The `N`-dependence of the interior weights is the CRF analogue of a reduced density matrix inheriting weights from its environment — i.e. CRF's improper mixture behaves *correctly* as an open-system object. *Single-domain; E4 requires cross-domain confirmation before lifting past OBS.*

## Net effect on the mixed-state question (PROBE-A + PROBE-B together)

| Ingredient | Status after both probes |
|---|---|
| Density-matrix object (rank > 1) | ✅ δ-grounded (Gleason, open at object level) |
| Ignorance ensemble | ✅ δ-grounded (CLM-RN04 many-to-one) |
| Improper vs proper | ⚠️ **improper only** (Dirichlet spread is diagonal, not coherence) |
| Mixture weights | ⚠️ **δ-forced only at endpoints**; interior is E-gauge (environment) |
| Pure → mixed channel | ❌ re-description, not δ-derived (no ρ-dynamics in corpus) |

**The improper mixed state is as δ-grounded as it can be** — object and ensemble are forced, endpoint weights are forced — **and the two residues are now precisely named**: (i) interior weights need the environment (PROBE-B), and (ii) the proper density matrix needs δ-derived coherence dynamics (PROBE-A). Neither is a vague gap; both are well-posed.

## What remains (the single real target, unchanged and now better-supported)

PROBE-B did not open a new front. It **confirmed that the only path to a *proper*, fully-δ-derived density matrix runs through the same target PROBE-A identified**: **δ-derived dynamics on the off-diagonal coherences of ρ.** Such dynamics would (a) convert the re-description channel into a real CPTP map, (b) make "Decoherence as Constraint Formation (Law 2)" literal, and (c) — for the *weights* — would let the environment dependence enter through a *derived* partial-trace rather than an imported `f_b`. That is the prerequisite for any honest Bell/CHSH attempt thereafter.

→ The natural next probe (when the Council chooses) is **the ZC107 target**: attempt to derive ρ-coherence dynamics from δ. That is a full paper (Template v4), not an audit probe.

---

*PROBE-B v1 — June 2026. Audit only; Rule 0 honoured. Numerical verification reproducible (n_d=8, d_s=3, ε₀=0.00755; N-sweep 125→10⁹). Ougit Jarittum (ORCID 0009-0009-4451-6811).*
