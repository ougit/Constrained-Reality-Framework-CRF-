# CRF Session Handoff — end of ZC183–190 arc + Part T/U governance close

**Paste this at the top of the new section to resume.**
Read order at start: Complete_Index (what exists) → this note → Governance
Manifest v2.4 → PWA Note v3.5 → Bug Register v2.29. Iron rules unchanged
(form-before-value, E4, scar discipline, PWA source-first, No-Loss,
DEF-RN07 over-weld ban [renamed from DEF-RN06 this arc — see Convention
Bridge Note], gap-verdicts-not-machine-ratifiable).

---

## Where the corpus stands

**Papers this arc (ZC183–190, all delivered, FORM-2LAYER compliant,
0-error compiles):** ZC183 (Sector Bridge), ZC184 (Register's Only
Reader), ZC185 (Angles of Three) — pre-existing, in /mnt/project.
ZC186 v2 (Three Closures, +FC-1 leptokurtic +FC-2 wrapped-Cauchy family),
ZC187 (Engine on the Manifold — DER-ZC187-01, engine on wrapped-Cauchy/OA,
zero free parameters), ZC188 (Null of the Instrument — estimator nulls,
opposite verdicts), ZC189 (Stopwatch Law — DER-ZC189-01, escape law,
parameter-free), ZC190 (Time to Cross the Graph — DER-ZC190-01, relay
across kNN graph, parameter-free) — all new this arc, in outputs.

**Assembled:**
- **Part U** (`CRF_Complete_v17_30_Part_U.tex/.pdf`, 109 pp, 0/0/0/0/0):
  Parts LXXXII–LXXXIV (ZC183–185 / ZC186–187 / ZC188–190) + Synthesis +
  Cross-Part Connection Map + Gap Ratification Pass (12 rows, real anchors,
  terminal position per Part-S convention). Uses canonical Part-T inline
  preamble (16 boxes, verified byte-identical) + `\input{macro_patch_v17_30}`.
  Labels namespaced `-zc183`..`-zc190`.
- **Part T retrofit** (`CRF_Complete_v17_29_Part_T_r1.tex/.pdf`, 65 pp,
  0/0/0/0/0): additive-only Gap Ratification Pass added (7 rows, real
  anchors), terminal position. No prior text touched (No-Loss).
- **Macro patch v17_30**: v17_29 + 7 net-new (`\fwc \fvm \Rs \anull \tesc
  \Dgr \rr`), 0 net-new boxes, 427 `\providecommand` total.
- **Index Instrument Layer regenerated**: `index_registry_blocks_v17_30.tex`
  (178 papers · 1210 atomic units · 118 gaps · 46 author-ratified rows,
  Parts A–U). **NOT YET pasted into the actual Complete_Index .tex file —
  this is the very next action.**

**Governance ratified this arc:**
- Manifest **v2.4**: registry row 8 (Null Generator, non-dynamic
  instrument category), DEF-RN07 split (over-weld ban; DEF-RN06 keeps
  LexiconLock's Receiver-Independence Test meaning), standing rules
  PWA-37/38/39 promoted, closing checklist for future Parts added.
- Bug Register **v2.29**: 5 new bugs (4 resolved in-session), 1
  recurrence (BUG-PART-ABSTRACT-MISSING — 2nd occurrence), PM-PARTU-01.
  BUG-VONMISES-ASSUMPTION proposed **CLOSED-BY-DERIVATION** (via
  DER-ZC187-01). OPEN: BARAMI-COLLISION, ZC123-MECH-CLAUSE (partially
  resolved by ZC186 FC-1), GAP-VERDICT-UNDERIVABLE (Parts S/T/U shares
  now resolved, earlier Parts remain), QR-SEAM-DEFERRALS, BG-RUN-UNCHECKED.
- PWA Note **v3.5**: +PWA-36 through PWA-42, scars #19–#23.
- LexiconLock **v5 scheduled, not yet written**: must fix β (2.2571 is an
  error; canonical 2.2121135 = 3ln2/D₀, β is a d_s-spectrum), add
  instrument-layer vocabulary, add κ to constants table, carry DEF-RN06/07
  split, add PWA-36 to Failure Stance.

## The science this arc closed

Four residuals, each attributed to the engine, each returned to a
different owner: **ZC187** — reference family (von Mises → wrapped
Cauchy; GAP-ZC186-01 closed). **ZC188** — the estimator (a(N,g) is ~1/3
instrument, ~1/4 seed-inflation, rest engine excess; shape residual
confirmed real). **ZC189** — the release condition (disordered start =
N^-1/2 floor, not zero; escape law τ·g = ln N + const, DER-CONFIRM at
three couplings, thousandfold N-range). **ZC190** — connectivity (relay
across k-NN graph; slope×ln k invariant, confirmed independently by
engine-free hop-counting to N=6400).

**GAP-ZC172-01 status:** both halves have derived form. Instrument half
CLOSED (DER-ZC189-01, parameter-free). Engine half FORM DERIVED
(DER-ZC190-01) but coefficient (27.5 ± 2.3 sweeps/hop, c_D = 76.1 ± 6.3)
**refused adoption** — only an 8-fold N-lever tested; needs N≥6400+ with
8+ seeds, which exceeded this session's synchronous compute window
(single CPU, O(N²) divergence matrix). **This is the cleanest next
target if compute becomes available.**

**GAP-ZC187-01 status:** NARROWED. Wrapped-Cauchy-referenced residual is
real (confirmed by null, not an estimator artifact) but marginal
(~0.025, ~2.6σ, mid-range). Needs a variance-reduction campaign before
any mechanism derivation — do NOT attempt to derive it from a single
seed family again (that mistake already happened once this arc,
PM-ZC188-02).

**OPEN-ZC189-01** (no weight, curiosity only): the killed short-lever
invariant (0.715±0.009) sat suspiciously close to I_eff=0.7007 (1.59σ).
Ruled not-related via the stability-under-range-extension test, not via
proximity. Recorded so the coincidence doesn't get rediscovered and
mis-treated as a lead.

## Open threads / prepared next work (pick up here, roughly in order)

1. **Paste `index_registry_blocks_v17_30.tex` into the actual
   `CRF_Complete_Index` .tex file**, over the old Instrument Layer,
   producing Index v17.30 proper (currently only the registry-blocks
   fragment exists, not the assembled Index document itself).
2. **LexiconLock v5** — write it (scope fully specified in
   `CRF_LexiconLock_Audit_v1.md`, all four decisions already ratified).
3. **The zero-free-parameter audit (Phase 2, previously agreed)** —
   start with Part T (simulator-heavy, predates every ZC186–190 scar).
   Five tags: PARAMETER-FREE / MEASURED-MARKED / NEEDS-NULL / NEEDS-LEVER
   / NEEDS-RESEED. Do NOT re-derive during this pass — classify only,
   produce a work queue.
4. **GAP-ZC172-01 engine-excess coefficient** — needs N≥6400 8-seed runs
   at k=5 (cheapest — ~75s/seed at N=3200, worse at N=6400). Consider
   whether persistent/background compute is available before attempting;
   synchronous single-call attempts already failed twice this session.
5. **GAP-ZC187-01 variance campaign** — 64+ seeds, paired-difference
   estimator against analytic wrapped-Cauchy control, before any
   mechanism proposal.
6. **Book I (ปฐมบท δ)** — author wants this written; thesis line already
   given by author: "ทั้งหมดอยู่บนกระแสของเสถียรภาพไม่อิสระ (S_dep) ที่
   ไหลไปในทิศทางของเสถียรภาพอิสระ (S_ind)". Per the author's own
   ordering preference (this session): can start anytime since it's
   foundational and doesn't depend on the audit, but full Books II–V
   depend on Phase 2 (item 3) completing first. See
   `CRF_Strategic_Plans_v1.md` for the full six-book structure proposal.
7. **Correspondence Ledger** (bridge-to-standard-physics groundwork,
   item 2 from strategic plans) — build incrementally, do NOT write the
   full bridge paper yet (three results this arc moved toward standard
   physics; wait until the audit stabilizes which CRF-specific content
   survives).

## Watch-fors (this session's lessons, now in PWA v3.5)

- **PWA-36**: a killed hypothesis died in a *frame*, not necessarily as a
  *phenomenon*. Check which of (observation/mechanism/frame) actually
  failed before recording a death.
- **PWA-37**: build an engine-free null (same finite-N, same pipeline)
  before attributing any residual to the engine. Test per residual —
  outcomes differ (ZC188 found opposite verdicts for two residuals in
  one paper).
- **PWA-38**: no exponent/scaling coefficient is a measurement below ~2
  decades of lever arm, however tight the error bar (this arc's own
  worst near-miss: 0.715±0.009, reproducible, wrong).
- **PWA-39**: swap seed families before reading any N/g trend as
  structure. 8 seeds/cell is a floor.
- **PWA-42**: when a task names an executor document (Integration
  Script, Upgrade Protocol, Template), open it — do not imitate a prior
  finished output as a substitute for reading the procedure. This
  session's own Part-U assembly failed this twice before being corrected.
- **DEF-RN06 vs DEF-RN07**: watch citations. Over-weld ban is DEF-RN07
  now. DEF-RN06 = LexiconLock's Receiver-Independence Test.

## Files to carry (in /mnt/user-data/outputs from this session)
Papers: ZC186 v2, ZC187, ZC188, ZC189, ZC190 (.tex + .pdf) + all probe
scripts/JSON. Parts: `CRF_Complete_v17_30_Part_U.tex/.pdf`,
`CRF_Complete_v17_29_Part_T_r1.tex/.pdf`. Governance:
`CRF_Governance_Manifest_v2_4.md`, `CRF_Bug_Register_v2_29.md`,
`CRF_PWA_Scattered_Knowledge_Note_v3_5.md`,
`CRF_v17_30_macro_patch.tex`, `index_registry_blocks_v17_30.tex`.
Supporting: `CRF_LexiconLock_Audit_v1.md`, `CRF_Strategic_Plans_v1.md`,
`CRF_PartU_Integration_Record_v1.md`, `CRF_Closure_Order_Assessment_v1.md`,
`CRF_EngineExcess_Result_v1.md`, `CRF_HarmonicDeficit_aNg_Session_Result_v1.md`,
`CRF_EstimatorNull_Frame_Result_v1.md`, `CRF_FirstPassage_Law_Result_v1.md`,
`CRF_Alpha_Closure_Result_v1.md`, `CRF_Simulator_Status_Report_v1.md`.
