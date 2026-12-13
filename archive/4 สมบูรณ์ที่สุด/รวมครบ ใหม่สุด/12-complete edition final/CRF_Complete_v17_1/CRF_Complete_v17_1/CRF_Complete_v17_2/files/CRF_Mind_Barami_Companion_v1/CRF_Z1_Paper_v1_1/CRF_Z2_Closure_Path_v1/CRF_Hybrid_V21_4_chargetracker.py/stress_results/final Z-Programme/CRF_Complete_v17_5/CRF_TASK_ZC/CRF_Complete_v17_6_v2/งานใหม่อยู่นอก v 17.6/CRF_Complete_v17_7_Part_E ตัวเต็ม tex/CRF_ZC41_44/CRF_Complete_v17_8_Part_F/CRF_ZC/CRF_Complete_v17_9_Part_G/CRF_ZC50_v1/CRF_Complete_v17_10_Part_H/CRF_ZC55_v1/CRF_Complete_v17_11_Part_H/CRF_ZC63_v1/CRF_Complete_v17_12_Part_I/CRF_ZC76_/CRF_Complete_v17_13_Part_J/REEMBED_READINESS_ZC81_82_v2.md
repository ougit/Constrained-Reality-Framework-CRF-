# RE-EMBED READINESS — ZC81 v2 / ZC82 v2 → Part J + Index

**Session date:** June 2026 (continuation of ZC81/82 provenance audit)
**Status:** ZC81 v2 + ZC82 v2 PRODUCED & compiled clean. Re-embed **NOT started** (deliberate stop to prepare).
**Decision (Ougit):** หยุดเตรียมความพร้อมก่อน re-embed.

---

## 0. What is ready (delivered, compiled, verified)

| File | pages | compile |
|---|---|---|
| CRF_ZC81_The_Strong_Floor_Theorem_v2.tex/.pdf | 11 | 0 undef, 0 missing-char, 0 err |
| CRF_ZC82_The_Cosmological_Ladder_Identity_v2.tex/.pdf | 11 | 0 undef, 0 missing-char, 0 err |

- ZC81 v2: retracted COR-ZC81-02 → scar **PM-ZC81-RETRACT-01**. Core THM/FIND/COR-ZC81-01 intact.
- ZC82 v2: retracted COR-ZC82-02 → scar **PM-ZC82-RETRACT-02** (scope expanded from planned v1.1; Ougit approved). Core THM-ZC82-01, COR-ZC82-01, FIND-ZC82-01/02 intact. PM-ZC82-TAUTOLOGY-01 + PM-ZC82-SCOPE-01 preserved (different units).
- Both use `\input{CRF_ZC_Preamble_v3}` (the only preamble in project; v1 referenced non-existent `CRF_ZC_Preamble`).
- No dangling \ref/\eqref; literal em-dashes fixed (the missing-char source).

---

## 1. RE-EMBED SURFACE (mapped — scope is CONTAINED)

**Retraction touches ONLY Part J + Index. Parts A–H, E, G clean (0 refs). Part I is coherent (see §3).**

### Part J (CRF_Complete_v17_13_Part_J.tex) — embedded v1 blocks to replace:
- ZC81 embedded block: COR-ZC81-02 at L4342 (contents map), L4396, L4422, **L4835 subsubsection**, L4931, L4966, L5011, L5079, L5130
- ZC82 embedded block: COR-ZC82-02 at L4353 (contents map), L5218, L5249, L5286, L5341, L5353, **L5490 subsubsection**, L5732, L5785
- **Section-demotion note:** in Part J, standalone `\subsection` → `\subsubsection` (see L4835/L5490). Apply the SAME retraction edits used on the standalones, but at one heading level deeper.
- **Contents Map (L4341–4353):** update the bullet lists —
  - remove "COR-ZC81-02 (Consistency)" → note "(COR-ZC81-02 retracted, PM-ZC81-RETRACT-01)"
  - remove "COR-ZC82-02 (Triple Floor Geometric Mean)" → note "(COR-ZC82-02 retracted, PM-ZC82-RETRACT-02)"
- **Connection Map (Part LII / cross-Part):** register PM-ZC81-RETRACT-01 + PM-ZC82-RETRACT-02 as cross-Part Phase Misalignments.
- Re-compile Part J 3 passes (xelatex, sandbox), confirm 0 error + page count.

### Index (CRF_Complete_Index_v17_13.tex) → bump to v17.14:
- **GAP found:** Index currently has per-paper abstracts only for **ZC64–ZC75** (L2311). **ZC76–ZC82 (all of Part J) abstracts are MISSING.** Adding them is a pre-existing TODO, not created by us.
- When abstracts for ZC81/ZC82 are added, use the v2 (retracted) versions.
- Reflect retractions in any status/navigation tables that will list ZC81/82 corollaries.

---

## 2. SESSION-2 CHECKLIST (re-embed)

1. [ ] Read governance: LexiconLock_v4 + PWA_Note + Upgrade_Protocol_v1_2 + Integration_Script_v1_1 + Index (current).
2. [ ] Replace ZC81 embedded block in Part J with ZC81 v2 content (section-demoted).
3. [ ] Replace ZC82 embedded block in Part J with ZC82 v2 content (section-demoted).
4. [ ] Update Part J Contents Map (L4341–4353).
5. [ ] Add/scan macro: `\Hzero`, `\epsSC` present in Part J chain (epsSC now used in scars).
6. [ ] Register PM-ZC81-RETRACT-01 + PM-ZC82-RETRACT-02 in Connection Map (Part LII).
7. [ ] Re-compile Part J (3 passes) → 0 error; verify scar boxes render.
8. [ ] Update Index → v17.14 (add ZC76–82 abstracts; reflect retractions).
9. [ ] Update macro patch / version artifacts if version bumps (v17.13 → v17.14).
10. [ ] Verify no cross-Part `??` after merge; pdfunite check if rebuilding full volume.

---

## 3. CONFIRMED CLEAN (do NOT touch)

- **Parts A–H, E, G:** 0 references to retracted corollaries.
- **Part I (ZC64–75):** COHERENT and self-documenting. It maintains the full layered ε structure that ZC81/82 v1 flattened:
  - ε_can = 0.007550 (ZC67/LEM-ZC67-01 spectral base; C-weights cancel → ε_can)
  - ε_univ = 0.007599 (Wald–Jaynes bridge; +0.09% TLS gap, FIND-ZC66-01)
  - ε_SC = 0.007605 (observed bracket √(ε_EM^obs·ε_W^obs))
  - ordering (Part I L3933): ε_EM^obs < ε_can < ε_univ < ε_SC < ε_W^obs
  - PMs already registered: PM-ZC68-SQRT-01 (sqrt slip 0.007600→0.007605), PM-ZC68-01 (TLS vs bridge).
  - **The retraction of COR-ZC81-02/02 is exactly correct: it removes the flattened claim from Part J and defers to Part I's layered treatment.**

---

## 4. FLAGGED FOR FUTURE AUDIT (own session, provenance-first — do NOT patch now)

**COR-ZC67-01 canonical denotation is multi-valued across papers:**
- ZC67/Part I (L2836): COR-ZC67-01 ⇒ √(ε_EM·ε_W) = **ε_can = 0.007550** (LEM-ZC67-01 level)
- ZC68 v2 (L184/L449): COR-ZC67-01 ⇒ √(ε_EM·ε_W) = **ε_SC = 0.007605** (observed bracket)

These are the same identity at different layers (predicted/ε_can vs observed/ε_SC), with gaps documented — but the *label* COR-ZC67-01 is attached to two different numbers. This is the SAME class of issue as ZC81/82, one layer deeper (origin = ZC66/67).

- ZC81/82 v2 scars say "ZC68/69 v2 fix COR-ZC67-01 as observed bracket ε_SC=0.007605" — true to ZC68 v2, but if a future audit makes ZC67's ε_can the canonical COR-ZC67-01, the scar wording wants a one-line touch-up. **Not wrong now; flag only.**
- **Recommended:** dedicated provenance audit starting at ZC66/67 origin to fix COR-ZC67-01's canonical value across the corpus. Per PWA-DOWNSTREAM: do not start at the symptom; go to ZC66/67 first. This does NOT block the ZC81/82 re-embed.

**Open GAP (unchanged):** GAP-ZC83-01 — ontology of ε_SC + closed form of +0.08% separation. Both v2 papers point here.

---

## 5. Companion drafts from this session (merge at primary)

- HANDOFF_NOTE_v17_13_ZC81_audit.md (full provenance trail + action plan)
- PWA_DRAFT_downstream_failure_pattern.md (scar #6 + PWA-DOWNSTREAM protocol)

---

*Generated: June 2026 | Re-embed deferred by decision. Governance files read-only — draft for merge at primary.*
