# CRF PWA Scattered-Knowledge Note — v3.6 append block

**Instruction:** append the block below to
`CRF_PWA_Scattered_Knowledge_Note_v3_5.md`, then change the version line to
v3.6. No existing entry is modified (No-Loss). PWA-1 through PWA-42 and
scars #1–#23 stand unaltered.

---

## PWA-43 — Convergence taxonomy: classify before you judge

**Status:** standing rule. Ratified this arc (ZC194).
**Supersedes nothing.** Extends E4 and DEF-RN07 by supplying the category
that was missing between them.

### The defect this rule repairs

Until now a convergence of values had two available dispositions:
**promote** (treat as independent confirmation) or **deflate** (record a
common root, note "fewer witnesses", and move on). Everything that was not
promotable was therefore deflated, and deflation discards the finding
entirely.

This is wrong because it collapses **two different axes** into one:

| axis | question | what a convergence can do |
|---|---|---|
| **evidential** | how many independent domains confirm the claim? | correlated paths add nothing (E4 is correct) |
| **derivational** | does the quantity trace back to the axioms, and how far does the chain reach? | every traced path is an audit record |

CRF's zero-free-parameter property is a **derivational** property. It is
not a claim requiring evidential support; it is a checkable feature of the
derivation graph, and checking it is the Phase-2 audit. A convergence that
is proved to share a root is therefore *not* a weakness on the axis that
matters — it is the expected shape, and each path is one completed audit
entry. Deflating it destroys audit output.

### The rule

When several values converge, **classify before disposing**. Attempt to
exhibit a shared derivation path.

**Type 1 — independent domains, separate objects.**
No shared derivation path; the claims are distinct. Confidence composes.
E4 applies normally; promotion is available.

**Type 2 — independent domains, one object.**
Two or more formalisms that do not share machinery reach the same object.
Record as **cross-formalism robustness**: the object is not an artefact of
any single notation. Do **not** promote the claim the object supports.
This classification is **always provisional** — failure to find a shared
path is not proof that none exists, and the asymmetry must be stated
wherever the type is assigned.

**Type 3 — multiple paths, one root.**
A shared derivation path is exhibited (common factor, shared lemma, or a
traced chain). Do **not** count as independent witnesses (E4 stands). Do
**not** delete. Record as **reach of the root**: the list of structures the
root bears weight in. Reach is a derivational measurement — it says what
would break if the root were altered — and it is audit output, not
evidence.

### Discriminator

Before writing *"one object, fewer witnesses"*, write the second half:
**how many fewer, and how far does the reach extend?** A disposition that
supplies only the first half has classified nothing. If the reach cannot be
stated, the classification is incomplete, not the convergence.

### Reporting requirements for Type 3

A reach record must state, for each path: the terminal object, the chain to
the axioms, whether any joint in that chain is R-layer rather than $R_0$,
and the audit tag (PARAMETER-FREE / MEASURED-MARKED / NEEDS-NULL /
NEEDS-LEVER / NEEDS-RESEED). A reach record that omits the R-layer joints
overstates the chain.

### Relation to existing rules

- **E4** is untouched. Type 3 explicitly forbids counting as independent
  confirmation.
- **DEF-RN07** (over-weld ban) is untouched. Reach records describe traced
  paths; they never assert a link on numerical proximity.
- **PWA-36** is the parallel case one level down: a killed hypothesis may
  have died in a frame rather than as a phenomenon. Here: a deflated
  convergence may have been deflated only *as evidence*, while remaining
  intact as reach.

### Retroactive scope

Convergences deflated under the previous binary disposition may be
reclassified under this rule. Reclassification produces reach records and
**promotes nothing**; it is a bookkeeping recovery, not a strengthening.
Recommended to run jointly with the Phase-2 zero-free-parameter audit,
since both passes read the same derivation chains.

---

## Scar added at v3.6

- **#24 — the binary-disposition scar.** For several dozen papers, every
  convergence that failed E4 was deflated, because deflation was the only
  alternative to promotion. The finding each time was real and the
  disposition was lossy: what was discarded was derivational reach, on an
  axis E4 does not measure. The tell is a paper that proves a common root
  and then records only the subtraction (PWA-43; recognised ZC194).

---

*PWA Note v3.6 — July 2026. +PWA-43, scar #24. One-line summary: the corpus
had a rule for what a convergence is not, and no rule for what it is.*
