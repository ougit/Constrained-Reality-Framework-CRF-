# LexiconLock v4 — Audit Report (author item 4.5)

**Read in full this session (195 lines). Three findings require the author's
decision before Part U assembly proceeds. Nothing amended without ratification.**

---

## Finding 1 — **ID COLLISION: DEF-RN06 means two different things** ⚠️ URGENT

| source | DEF-RN06 means |
|---|---|
| **LexiconLock v4 §6** | **Receiver-Independence Test** — "is this quantity well-defined if no R-event occurs?" Yes → R₀, use "Resolution/Constraint". No → R_max, "Information" permitted. |
| **Governance Manifest / this arc** | **the over-weld ban** — no matching a measured value to corpus constants on numerical proximity |

Both are live, both are cited in papers, and they are **unrelated rules sharing
one identifier**. Every ZC187–190 paper cites "DEF-RN06" meaning the over-weld
ban; LexiconLock's checklist cites it meaning the receiver test.

**This is a governance defect of the same species as the σ_Ω pedigree issue:
one label, two contents.** Proposed fix (author's pen):

- Keep **DEF-RN06 = Receiver-Independence Test** (it is the older, and it is
  locked in a published reference document).
- Rename the over-weld ban to a free identifier — proposed **DEF-RN07
  (Over-Weld Ban)** — and register a Convention Bridge Note exactly like
  PM-ZC34-01's: *"in ZC168–190 documents, 'DEF-RN06' in the context of value
  matching means the over-weld ban, now DEF-RN07; the numerical content is
  unchanged."*
- No .tex is rewritten (No-Loss); the bridge note carries the mapping.

## Finding 2 — **β value discrepancy: 2.2571 vs 2.21211** ⚠️

| source | β | basis |
|---|---|---|
| LexiconLock v4 §7.4 | **2.2571** | listed as T(R_max), Resolution cost |
| Part T L1729 (K11) | **2.21211** | ln 8 / D₀ |

Gap **2.03%** — too large to be rounding. Both are canonical-looking tables.
LexiconLock also lists D₀ ≈ 0.9400 = n(1−e^{−1/n}) = 0.940025, and
ln8/0.940025 = 2.21211 — so LexiconLock's **own** D₀ contradicts its **own** β.

This is exactly a Phase-2 item arriving early. **NEEDS-PEDIGREE: β.** Proposed
tag until a witness line is found for 2.2571's derivation. Note the engine does
not use β directly, so no result in this arc is affected.

## Finding 3 — LexiconLock is **stale but structurally sound** (v4.1, May 2026)

What is missing after eight papers (ZC183–190) and two new governance layers:

- **§2 Resolution Layer Framework lists R₀ / R₁ / R_max only.** ZC188 added a
  third axis — the **instrument layer** (what the measuring procedure forces,
  distinct from both the law and the engine). The lexicon has no word for it,
  and this is precisely the vocabulary gap that let a third of a(N,g) be
  mis-attributed for seven papers.
- **§8 หลัก 3 (Failure Stance)** says register falsified conjectures as scars.
  The author's item 3 this session sharpens it: *a killed hypothesis may not be
  dead — question the frame before accepting the verdict.* Proposed as a
  standing-rule amendment (see below).
- **§8 หลัก 1 (Zero Free Parameters)** says every quantity must trace to δ.
  This session verified that for ε₀, D₀, κ — but the verification took four
  searches and is not recorded anywhere. The lexicon asserts the standard; no
  document *demonstrates* it. Phase 2's constants ledger is what closes this.
- **§7.4 canonical constants table** omits κ (= √3·ln2/8), which the engines
  use verbatim.

**Proposed LexiconLock v5 (after Part U, not before):** add the instrument
layer to §2; add κ to §7.4; amend §8 หลัก 3 with the frame-doubt rule; resolve
Findings 1 and 2; add a §10 pointing to the constants ledger.

---

## Proposed standing rule (author item 3, this session)

**PWA-36 — the verdict is on the frame, not the phenomenon.**

> A killed hypothesis or prediction has been killed *within a frame*. Before
> recording it as dead, ask whether the frame itself was the error. Distinguish
> three outcomes explicitly: (a) the *observation* is wrong; (b) the
> *mechanism* is wrong but the observation stands; (c) the *frame* is wrong and
> both survive re-reading. Record which of the three, with the discriminator.

**Demonstrated four times in the ZC186–190 arc:**

| killed thing | what actually died | what survived |
|---|---|---|
| "firing trims the tail" (ZC186) | the mechanism | the observation — real, and leptokurtic |
| linear scale-mixture (ZC187 Q3) | the frame (near-sync linearisation) | the phenomenon → led to wrapped Cauchy |
| saturation form (ZC189) | the frame (short lever) | the growth — genuinely logarithmic |
| "engine is off-manifold" (ZC186→187) | the *reference*, not the engine | every measured value |

In none of the four did the *observation* die. That is the pattern the rule
names.

---

## Answer to author item 2 — is 0.715 related to ε₀ / I_eff?

**Numerically: alarmingly close.** 0.715 vs I_eff = 0.7007 is a 2.04% gap
(1.59σ on the quoted error). Without the over-weld ban this would have been
written up as "slope × g = I_eff."

**Structurally: no, and the discriminator is stability under range, not
proximity.** 0.715 *moved to 1.000* when the fitting lever was extended 16×.
I_eff does not move — it is 0.7007 however far you look. **A physical constant
does not change when you widen the window; a fitting artifact does.** That test
is stronger evidence than any numerical closeness, in either direction.

**But per PWA-36 (and the author's own instruction to doubt the frame), this is
recorded OPEN, not CLOSED:** what remains unexplained is *why* the artifact
landed within 2% of I_eff. Most likely coincidence — the interval 0.6–0.8 is
dense with meaningful CRF quantities, which is itself a reason such matches
will keep occurring and must keep being refused. Registered as
**OPEN-ZC189-01** (curiosity, no weight, no claim).

---

## Requested decisions

1. **Finding 1 (DEF-RN06 collision)** — approve the rename to DEF-RN07 for the
   over-weld ban + Convention Bridge Note? *(blocks nothing, but should be
   settled before Part U cites either.)*
2. **Finding 2 (β 2.2571 vs 2.21211)** — approve NEEDS-PEDIGREE tag and defer
   to Phase 2?
3. **PWA-36** — approve as standing rule?
4. **LexiconLock v5** — approve scope above, scheduled after Part U?
