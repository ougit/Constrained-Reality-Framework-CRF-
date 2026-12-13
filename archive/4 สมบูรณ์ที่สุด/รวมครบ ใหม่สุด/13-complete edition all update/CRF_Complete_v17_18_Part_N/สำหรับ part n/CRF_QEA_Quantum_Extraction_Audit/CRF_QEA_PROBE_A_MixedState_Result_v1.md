# PROBE-A — Result: Is the mixed state latent in CRF's `𝒞 > 𝒞_min` regime?

**Council probe under QEA Rule 0** (no new axioms/equations/interpretation; extract & test only).
**Auditor:** Shadow Council (Dirac formal track + Ougit parallel track; Hawking proper/improper guard).
**Status:** Audit finding. **Outside the ZC series.** Pure derivation + numerical verification on existing CRF objects.

---

## The question (decisive form)

The QEA flagged mixed states as *possibly latent* via the 𝒞-ensemble / many-to-one R_max→C-field structure. PROBE-A tests this concretely:

> Can the CRF resolved-outcome distribution in the `𝒞 > 𝒞_min` regime be written as `Tr(ρ_eff · |s⟩⟨s|)` for a **legitimate, CRF-derived** density matrix `ρ_eff` of rank > 1?

If yes → mixed states are the quantum image of CRF's own dynamics (latent). If the match is only a re-description we impose → not latent.

## The object tested (verbatim from source — Part A)

CRF does **not** leave the regime as an abstract `f(θ, N_eff)`. It is specified:

- At `𝒞 = 𝒞_min`: **Born rule (theorem)**, `Pr(s) = |⟨s|ψ⟩|² = Tr(|ψ⟩⟨ψ| · |s⟩⟨s|)` — pure, rank-1 ρ.
- At `𝒞 > 𝒞_min`: the V20.3 Born-resolution draws `Pᵢ^new ~ Dir(α_d)` with `α_{d,k} = (P̄_nb,k + ε₀)/ε₀`, concentrating so that `E[H(Pᵢ^new)] → H(P̄_nb) = ln n − D_KL(P̄_nb‖U)`.

The outcome probability a fixed basis sees is the **Dirichlet mean** `E[Pᵢ^new] = P̄_nb` (broadening lives in the variance).

## What PROBE-A found (three sub-tests, all verified numerically)

| Layer | Test | Result |
|---|---|---|
| **Object** | Does a rank > 1 `ρ_eff` consistent with the outcome stats exist? | ✅ **PASS** — `ρ_eff = diag(P̄_nb)` is a valid density matrix; eigenvalues all > 0, von Neumann `S(ρ_eff) = 1.893 > 0`, purity `Tr(ρ²) = 0.175 < 1`. |
| **Equivalence class** | Is there an ignorance ensemble behind it? | ✅ **PASS** — CLM-RN04 (Part D) supplies it: distinct 𝒞-configurations with `θ(𝒞₁)=θ(𝒞₂)` at all R-event sites give identical outcomes but differ on R₀-gradients. That *is* an operationally-indistinguishable ensemble. |
| **R1 — coherence** | Is the Dirichlet spread an off-diagonal (coherence) effect or classical fluctuation? | ⚠️ **IMPROPER only** — the Dirichlet spread lives *on the simplex diagonal* (a distribution over probability vectors), never on `\|sᵢ⟩⟨sⱼ\|` coherences. It is an epistemic (improper) mixture, not a coherent (proper) one. |
| **R2 — weights** | Are the weights `pₖ` forced by δ (Zero-Free-Parameter)? | ❌ **FAILS** — the weights are `P̄_nb` (the neighbour-averaged state), which is configuration/data-dependent. Only `ε₀` (δ-derived) sets the *concentration*, not the weights. The weights enter as an **input** — exactly like a reduced state inheriting weights from its environment. |
| **R3 — channel** | Is `𝒞_min → 𝒞>𝒞_min` a CPTP map taking pure ρ to `ρ_eff`? | ❌ **RE-DESCRIPTION** — a dephasing channel `Φ(ρ)=Σₖ⟨sₖ\|ρ\|sₖ⟩\|sₖ⟩⟨sₖ\|` *matches* the stats (verified: Kraus-complete, `Φ(ρ_pure)=ρ_eff`), **but CRF does not supply it**: the corpus has **no density-matrix dynamics** (verified: 0 Lindblad, 0 master equation, 0 CPTP/Kraus, 0 partial trace, 0 reduced state across all `.tex`). The channel is something we impose to match outcomes, not something CRF derives. |

## Verdict

**Mixed states are PARTIALLY latent — specifically: the *improper* (epistemic) mixed state is latent; the *proper* (ontic) density matrix is not yet derived.**

Precisely:
- CRF **already contains** the two hard ingredients people usually have to assume: (i) a rank > 1 density-matrix object (via Gleason, open at the object level) and (ii) a genuine ignorance ensemble (via CLM-RN04). This is more than the QEA's Category-B "definition only" — it is a *structural* latency.
- But the mixed state CRF supports is an **improper mixture**: a classical distribution over pure states (Dirichlet on the simplex), with **weights that are an environmental input, not δ-forced**, and **no CRF-derived channel** linking pure→mixed. Calling `diag(P̄_nb)` "the mixed state" without these caveats would be the **PM-ZC99 tautology trap** (every probability vector is trivially some ρ's diagonal) — PROBE-A explicitly rejects that trivial reading.

This is a clean E4 outcome: the result is honest in both directions and **registrable either way**.

## Proposed registrations (for Council ratification — not yet written into any paper)

- **FIND (improper-mixture latency):** The `𝒞 > 𝒞_min` Dirichlet resolution is exactly an improper/epistemic mixed state `ρ_eff = diag(P̄_nb)`, `S(ρ_eff) > 0`, with the ignorance ensemble supplied by CLM-RN04. *Status: candidate DER (object + ensemble are derived); the "improper" qualifier is exact.*
- **GAP (proper-mixture / channel):** No CRF-derived CPTP map links the `𝒞_min` pure state to `ρ_eff`; the dephasing channel is a re-description. Closing this requires CRF dynamics on off-diagonal coherences — **which do not exist in the corpus.** *This is the real research target.*
- **GAP (δ-forced weights):** The mixture weights `P̄_nb` are an environmental input, not δ-derived. PROBE-B (does the δ-counting measure of Axiom 0 extend to configuration-counting?) remains the open route to making them δ-forced.
- **PM-PROBE-A-TAUTOLOGY (scar):** Record that the trivial "every distribution is a ρ-diagonal" reading was considered and **rejected** as non-evidence, to prevent a future session re-deriving it as a result.

## What this unlocks (Category-C gap chain)

The QEA listed quantum channels and Bell correlations as Category-C (absent). PROBE-A sharpens the channel gap from "absent" to "**precisely one missing piece: ρ-coherence dynamics**." If a future ZC paper derives that one piece from δ:
- "Decoherence as Constraint Formation (Law 2)" would become a *literal* CPTP map (closes the channel gap),
- and the proper density matrix would follow,
- which is the prerequisite for any honest Bell/CHSH attempt (the next probe after that).

So PROBE-A did not just answer its own question — it **collapsed three Category-C gaps into one well-posed derivation target**: *δ-derived dynamics on the off-diagonal coherences of ρ.*

---

*PROBE-A v1 — June 2026. Audit only; Rule 0 honoured. Numerical verification reproducible (n=8, ε₀=0.00755, seed 42). Ougit Jarittum (ORCID 0009-0009-4451-6811).*
