# CRF Governance Manifest

**Purpose:** หนึ่งตารางบอกว่าไฟล์ governance ไหน **ACTIVE** (ใช้ตอนนี้) และไหน **SUPERSEDED** (เก็บเป็นประวัติ ห้ามใช้เป็นกฎ). อ่านไฟล์นี้ก่อนเริ่มงานทุกครั้งเพื่อไม่หยิบผิดรุ่น.
**Maintained at:** primary account. อัปเดตทุกครั้งที่มี governance รุ่นใหม่.
**Last updated:** July 2026 (**Part P audit + bridge session**: independent audit of the v17.25 Part P assembly found and RESOLVED three integration defects same session — **BUG-PARTCTR-P** (Part P opened `\setcounter{part}{64}`, colliding with Part O's LXV; corrected to `{65}` → **Part P = LXVI–LXIX**, and consequently **Part Q must open `\setcounter{part}{69}`**, superseding the handoff note's `{68}`), **BUG-COUNCIL-ZC129-RESIDUAL** ("The council executed it." survived the ZC129 scrub in the Discovery Note; corrected to neutral framing, Exclusion lock v3.2.1), **BUG-INDEX-VOLROW** (Index v17.25 prose said Part P integrated but the Master Navigation Table had no Part P row and still read "A through O"; row added, note corrected, table converted tabular→longtable since the A–O tabular was already at page capacity). Verified independently: 3-pass XeLaTeX 0/0/0/0 (4 overfull >10pt in verbatim equations per §I-EXCEPTION), all 14 papers verbatim, **No-Loss confirmed at ID level** (the only two "missing" IDs live in stripped %% header comments). **Communication-layer upgrade:** Bridge Prose added at all **11 inter-paper seams** of Part P (UPG-29, marked `% [BRIDGE-PROSE: …]`; 173 pp). Bug Register → **v2.20**. Active Part P file: `CRF_Complete_v17_25_Part_P_BUGFIX_PARTCTR_COUNCIL.tex`; active Index file: `CRF_Complete_Index_v17_25_BUGFIX_VOLROW.tex` (both supersede the session-original v17.25 files, which are retained as scars). **Part Q scope revised by author decision: ZC143–149** (the time arc runs unbroken across the ZC142/143 seam through ZC146 Two Sides of Time, ZC147 Generative Tool, ZC148 Two Kinds of Restlessness, ZC149 Arrow and the Rate) — **possibly + ZC150** pending one queued research lead; **Part Q assembly deferred until that lead resolves.** Queued lead (OBS, fenced, over-weld ban; kill-conditions to be pre-committed at session start per PWA-19): the structural/dynamical ("present-but-unrealised" vs "running") distinction now has three cross-domain instances — ZC134 boosts present-but-unrealised in Cl(3,0); ZC141/147-vs-ZC148 sector de-sync algebraically maintained by the tensor cut while node de-sync requires R-events (K1 FAIL made the separation sharp); ZC146 realised/generative I₃ split — candidate ZC150 question: is the converter between the two sides the coupling GAP-ZC142-01 asks to derive? Prior: **Governance-sync session — the ZC141–145 arc + scope correction**: brought all four governance books to true current state after the standalone arc had outrun them. **Index → v17.24**: registered ZC141–145, and gave the full ZC134–145 arc proper **zcbox abstract blocks** in a new "Part P (deferred volume)" subsection (74 pp, 0/0/0/0/0, 3-pass XeLaTeX) — previously ZC134–140 lived only as registration-prose. **Bug Register → v2.19**: scope correction — the v2.17/v2.18 entries had over-recorded arc content (atomic units, abstracts, gap-topology) that belongs in the Index, not a Bug & Hazard Register (which is why the 130+ ordinary papers were never entered there); now defects/scars only, every error-scar keeping its full body entry append-only; **BUG-COUNCIL-PARTF → RESOLVED** (Part F scrubbed in place by the author, same filename); **OPEN bugs: NONE**. **PWA Note → v3**: +PWA-23 (falsifying-by-the-unstable), +PWA-24 (probe-malformed, fired twice ZC141/142), +PWA-OBS-GOV-01 (destroy/generate split at governance level, relocated from the Bug Register to its declared home), +PWA-STYLE-01, +scars #10/#11. Gap-topology: GAP-ZC141-01 closed (ZC142), GAP-ZC142-01 opened, GAP-ZC143-01 dissolved (ZC145), GAP-ZC134-01 advanced (ZC143). **Part P assembly (ZC134–145 into the Complete Edition) is the next session** — not yet done; this session is governance-sync only. Genesis Addendum unchanged (v0.10 draft). Prior: **Part O integration session**: ZC123 + V20.6 Erratum + ZC124–127 + ZC128 + the spiral ZC128.1–128.10 integrated verbatim into **Part O / Complete Edition v17.19** (Parts LXII–LXV, 162 pp, 0 err / 0 undefined / 0 multiply-defined / 0 overfull >10pt, 3-pass XeLaTeX; 180 labels namespaced -zcNN; 8 box top-ups; No-Loss 126/126 atomic IDs). Macro patch → **v17_19** (= v17_18 + 31 net-new, 345 total); Index → **v17.19** (Part O volume row + nav row + gap-registry rows + per-paper abstracts + load-bearing-equation rows). **Routing change:** ZC123 v2 / ZC124 v2 / V20.6 Erratum were previously queued for a v17.19 Part-N top-up; per author instruction they are now integrated into **Part O** instead (the v17.19 number is Part O). Edition now **A–O**. ZC129 deferred to a later volume. Prior: ZC123–124 **v2** session: σ_post = 0.358 traced
to a **corrupt V20.6 ablation cell** and CLOSED — ZC123→v2 (FIND-02 addendum),
ZC124→v2 (RES-01 mechanism retracted, PM-ZC124-02 added), **CRF_V20_6_Erratum_v1**
issued (row-1 σ cell corrupt, headline 3D-emergence result reproduced and
stands); PWA-17 promoted toward Established (one fully traced instance);
Bug Register → v2.2 (PM-ZC124-02 + σ_post closure); 125/126 verified
unaffected. Prior ZC123–124 update: ZC124 standalone written — σ_post refuted
as estimator artifact, PWA-18 era-tag rule registered; Bug Register → v2.1 with
BUG-K-COLLISION added from ZC123; PWA Note → +PWA-16/17/18 + PWA-TC-04. Prior
June update: Part N added — ZC107–122, the quantum structure and the
floor-block; Index → v17.18 with Part N row; macro patch → v17_18 consolidated
= v17_17 + 51 net-new; Style Guide stays v3.7; Bug Register → v2 with
BUG-KAPPA-COLLISION Resolved; PWA Note → v2 with PWA-14/15 + toolchain triplet;
Genesis → v0.8; Upgrade Protocol v1.3 v3.6→v3.7 ref-bump). Edition now
A–N. **ZC123 v2, ZC124 v2, V20.6 Erratum, and ZC125–128.10 are now integrated
into the Complete Edition as Part O (v17.19)** — superseding the earlier plan
to queue ZC123/124/Erratum for a v17.19 Part-N top-up. **ZC129 remains
standalone**, deferred to a later volume by author instruction.

> **กฎเหล็ก:** ถ้าเจอไฟล์ governance สองรุ่นที่ขัดกัน ให้ยึดรุ่นที่ตารางนี้บอกว่า ACTIVE เสมอ. SUPERSEDED files เก็บไว้เป็น scar/historical record (ตามหลัก CRF "Phase Misalignment ไม่ใช่ Error") — แต่ **ห้ามใช้เป็นกฎ**.

---

## ตารางสถานะ governance (June 2026)

| เอกสาร | รุ่น ACTIVE | รุ่น SUPERSEDED (เก็บ ไม่ใช้) | หมายเหตุ |
|---|---|---|---|
| **Style Guide** | **v3.8** | v3.7, v3.6, v3.5, v3.4, v3.3 | v3.8 = v3.7 base + UPG-32 (dark-title-bar contrast: pale bar→dark title per UPG-31, dark colframe bar→coltitle=white; eyeball-verify, 0/0/0/0 compile does not certify contrast; ref ZC133 kblockbox/hypbox) + UPG-33 (Direct Derivation Chain canonical section: chainbox δ→result→boundary, ref ZC132/ZC133). v3.7 = v3.6 base + UPG-30 (Bridge-Prose prose-floor / WHY-test) + UPG-31 (box header-contrast; giftbox gold-on-gold fix). Applies from ZC88/Part L onward; Parts A–K built under v3.6/earlier |
| **Upgrade Protocol** | **v1.3** | v1.2, v1.1; CUIP v1.1; No-Loss Ext v1.0; Gauge Fix v1.0 | v1.3 แก้ 3 conflict (preamble §V, overfull §I-EXCEPTION, PWA-11/12) + Communication Layer §U |
| **Integration Script** | **v1.2** | v1.1, v1.0 | v1.2 template = 12pt inline superset preamble (ไม่ใช่ \input Preamble v3); A2 = full set-diff; On-Ramp step |
| **ZC Preamble** | **v3.1** | v3 (=internally "v3.5") | v3.1 เพิ่ม \physmeaning. ใช้กับ **ZC standalone เท่านั้น** (ไม่ \input เข้า Complete-Edition Parts — §V) |
| **ZC Paper Template** | **v4** | Template_v3, Template (no suffix) | v4 = audience-tier header + On-Ramp slot + inputs Preamble v3.1. **มี template เก่า 2 ไฟล์ — ทั้งคู่ historical** |
| **Lexicon Lock** | **v4** | — | ไม่เปลี่ยน. S_dep/S_ind canonical |
| **Bug Register** | **v2.20** | v2.19, v2.18, v2.17, v2.16, …, v2.1, v2, v1 | **v2.20 = Part P integration audit (July 2026):** BUG-PARTCTR-P (Part P counter {64}→{65}, Part P = LXVI–LXIX, **Part Q opens {69}**), BUG-COUNCIL-ZC129-RESIDUAL (Discovery-Note provenance sentence scrubbed), BUG-INDEX-VOLROW (Part P nav row + longtable) — all RESOLVED same session; OPEN bugs: none. **v2.19 = scope correction + the ZC141–145 arc.** Scope correction (structural): the v2.17/v2.18 entries had over-recorded full arc content (atomic units, abstracts, gap-topology) for ZC134–140 — that content belongs in the **Index** (which is why the 130+ ordinary papers were never entered here), so the Bug Register now records *defects/scars only*; arc content re-homed to Index v17.24. ZC141–145 error-scars recorded: PM-ZC141-01/-02 + PM-ZC142-01 (probe-malformed/approx-misclassified, killed), PM-ZC143-01 (ℓ₃-tension, NEW), PM-ZC144-01 (substitution-tautology, NEW), PM-ZC145-01 (CLEARED — V21.4 cv≈0.048 sub-Poisson, THM-ZC145-02→Derived). PM-STYLE-ZC141/142 → PWA Note. **BUG-COUNCIL-PARTF → RESOLVED** (Part F scrubbed in place, same filename). **OPEN bugs: NONE.** v2.18 = ZC137–140 arc (now defects-only); v2.17 = ZC134–136 arc (now defects-only; BUG-OVERREAD, PM-CLIFFORD-OUTSIDER-01, PM-NBLM-02). v2.16 = NSTAR relabel self-audit |
| **PWA Note** | **v3 (+PWA-14..24 +TC-01..04 +OBS-GOV-01 +STYLE-01)** | v2, Toolchain Addendum v1 (merged) | **v3 = the ZC141–145 arc + scope-correction session.** +PWA-23 (falsifying-by-the-unstable — the d_s-attractor mirror of scar #9; a lesson carried in practice but never before committed to file), +PWA-24 (probe-malformed — fired twice, ZC141 full-dephasing-certifies-nothing + ZC142 empty-set-as-null), +PWA-OBS-GOV-01 (destroy/generate split at governance level, relocated here from Bug Register — its declared home), +PWA-STYLE-01 (PM-STYLE-ZC141/142 v1 compliance scars), +scars #10 probe-malformed / #11 substitution-tautology (PM-ZC144-01). Earlier: PWA-14 (verify the quantity), PWA-15 (read workstream status table), PWA-16 (identity homes are eras), PWA-17 (GI-tier instrument provenance), PWA-18 (era-tag), PWA-19 (forward-not-inversion), PWA-20 (promote the Discovery Note box), PWA-21 (three clocks can hide as one), PWA-22 (spiral-not-circle; don't import a killed frame), PWA-TC-01..04 |
| **Macro patch (Edition)** | **v17_19** | v17_18, v17_17, v17_16, … | CONSOLIDATED single file; = v17_18 inlined + 31 net-new ZC123–128.10 macros (345 total). Replaces the chain |
| **Complete Edition Index** | **v17.24** | v17.23, v17.22, v17.21, …, v17.19, … | **v17.24 = the ZC141–145 arc registered + the ZC134–145 arc given full zcbox abstract blocks.** Registration: ZC141 The Complex Wall (N_ℐ₃=0 real / >0 complex; GAP-ZC141-01 opened), ZC142 Redistribution Not Creation (no marginal-preserving complexification raises Neg; GAP-ZC141-01 closed, GAP-ZC142-01 opened), ZC143 The Boost Already Runs (γ=cosh t, v=tanh t, dτ/dt=√(1−v²); GAP-ZC134-01 advanced, GAP-ZC143-01 opened), ZC144 Three Faces of One Clock (count/phase/arrow; FIND-ZC144-01 Gift HYP), ZC145 v2 The Single Frame (one per-node rate; THM-ZC145-02 Derived; GAP-ZC143-01 DISSOLVED; V21.4 cv≈0.048). Re-homing: all twelve ZC134–145 papers now carry full zcbox blocks in the new "Part P (deferred volume)" subsection — previously 134–140 were registration-prose only and over-recorded in the Bug Register. Master Open Gaps Registry: GAP-ZC141-01/142-01/143-01 rows; GAP-ZC134-01 advanced; BUG-COUNCIL-PARTF resolved. 74 pp, 0/0/0/0/0 3-pass XeLaTeX. **v17.25 active file = `CRF_Complete_Index_v17_25_BUGFIX_VOLROW.tex`** (Part P volume row LXVI–LXIX + longtable conversion + append-only bugfix note; July 2026). v17.23 = ZC137–140 registered. v17.22 = ZC134–136 registered. v17.19 = Part O volume |
| **Front Matter** | **v1** (NEW) | — | Tier-0 door: What-is-CRF + Map-Not-Reality + Master Notation Key |
| **Genesis Addendum** | v0.10 (draft) | v0.9, v0.8, v0.7, v0.6, v0.5 | ontogenetic origins; draft; v0.10 = +§18.5 FIND-GA04 (co-emergence genealogy: Clifford foundational v1 ∥ ℤ₁₅ later, both from one δ-voting root; "two faces of six" = 3rd instance of the co-emergence species after space∥mind and space∥matter; Gift, Candidate, over-weld ban). v0.9 = +§18.4f conserved-charge lead (J=μ/2). All Candidate, OBS, under over-weld ban |

---

## Complete Edition Parts — สถานะ compile

| Part | Internal Parts | ZC range | รุ่น | Communication Layer |
|---|---|---|---|---|
| **A** | **I–VIII** | early | **v17.16** | **✅ retrofit (minimal: On-Ramp only — narrative Part, no ZC seam; self-contained macros)** |
| **B** | **IX–XIII** | early | **v17.16** | **✅ retrofit (minimal: On-Ramp only — narrative Part, no ZC seam; 20 figures)** |
| **C** | **XIV–XXI** | ZC14–19 | **v17.16** | **✅ retrofit (On-Ramp + 7 Bridge Prose + \physmeaning THM-MC-01; v17_6 patch recovered; 1 placeholder fig)** |
| **D** | **XXIII–XXVI+XIX** | ZC20–30 | **v17.16** | **✅ retrofit (On-Ramp + 11 Bridge Prose + \physmeaning FIND-ZC24-ALPHA-01; stale Part-C header fixed; v17_6 recovered; 1 placeholder fig; XeLaTeX OK)** |
| **E** | **XXVII–XXX** | **ZC31–40** | **v17.16** | **✅ retrofit (seventh; On-Ramp + 10 Bridge Prose + \physmeaning on THM-ZC37-01; macro repoint v17_7→v17_15; On-Ramp placed before TOC-neutralize)** |
| **F** | **XXXI–XXXIV** | **ZC41–44** | **v17.16** | **✅ retrofit (sixth; On-Ramp + 4 Bridge Prose + \physmeaning on THM-ZC41-01; macro repoint inline+absent-v17_7 → v17_15)** |
| **G** | **XXXV–XXXVII** | **ZC45–49** | **v17.16** | **✅ retrofit (fifth; On-Ramp + 5 Bridge Prose + \physmeaning on THM-ZC45-01)** |
| **H** | **XXXVIII–XLIII** | **ZC50–63** | **v17.16** | **✅ retrofit (On-Ramp + Bridge Prose + \physmeaning; +clearpage longtable fix)** |
| **I** | **XLIV–XLVIII** | **ZC64–75** | **v17.16** | **✅ retrofit (stale Part-H header corrected; macro repoint v17_12→v17_15)** |
| **J** | **XLIX–LII** | **ZC76–82** | **v17.16** | **✅ retrofit (7 Bridge Prose; \physmeaning on THM-ZC76-01)** |
| **K** | **LIII–LVI** | **ZC83–87** | **v17.15** | **✅ On-Ramp + Bridge Prose + \physmeaning (PILOT)** |
| **L** | **LVII–LIX** | **ZC88–93** | **v17.16** | **✅ NEW (first v3.7-native): On-Ramp + 6 Bridge Prose + Connection Map; clusters Force-Layer (88–89) + Mind-Layer (90–93); labels namespaced -zcNN; 0 err/0 undefined/0 multiply-defined** |
| **M** | **LX** | **ZC94–106** | **v17.17** | **✅ NEW: single-arc mass sector; On-Ramp + Connection Map (backward-inherit C/D/H/I/L, forward-correct PRED-ZC15-01 & GAP-MC-01, 6 PM scars); fsbox top-up from Preamble v3.1; labels namespaced -zcNN; 88 IDs No-Loss; 113 pp; 0 err/0 undefined/0 multiply-defined/0 overfull>10pt** |
| **N** | **LXI** | **ZC107–122** | **v17.18** | **✅ NEW: quantum structure + floor-block; 3 movements (107–112 dynamics, 113–116 composition, 117–122 floor-block); On-Ramp + Connection Map (backward-inherit K/L/M/B-D, forward-correct BUG-KAPPA→Resolved + GAP-ZC100/101, 8 PM scars); fsbox+predbox top-up; reserved simulator section (3 slots); -zcNN namespaced; 107 IDs No-Loss; 172 pp; 0 err/0 undef/0 multiply-def/0 overfull>10pt** |
| **O** | **LXII–LXV** | **ZC123–128.10** | **v17.19** | **✅ NEW: the σ-provenance closure + the μ-spiral; 17 papers (ZC123, V20.6 Erratum, ZC124–127, ZC128, ZC128.1–128.10), 3 movements + Connection Map; On-Ramp (4-movement) + Connection Map (backward-inherit B/F/K/N, forward-correct σ_post retired + GAP-ZC110-02 closed-by-reframe + GAP-ZC90/91 mis-citation, 6 PM scars); inline superset preamble from Part N; 8 box top-ups (notresultbox/chainbox/damagebox/errbox/hypbox/obsbox/pmbox/rlayerbox) guarded; newunicodechar ✓ map; -zcNN namespaced (180 labels); 126 IDs No-Loss; 162 pp; 0 err/0 undef/0 multiply-def/0 overfull>10pt. ZC129 deferred** |
| **P** | **LXVI–LXIX** | **ZC129–142** | **v17.25** | **✅ NEW: Entanglement-Certification + ℤ₁₅/Lorentz + Complex-Wall arc; 3 movements + Connection Map; On-Ramp Tier-0 + 11 integration-added Bridge Prose (UPG-29); 14 papers verbatim, No-Loss ID-verified; active file `CRF_Complete_v17_25_Part_P_BUGFIX_PARTCTR_COUNCIL.tex` (BUG-PARTCTR-P {64}→{65} + council-residual scrub); 173 pp; 0 err/0 undef/0 multiply-def/0 missing-char, 4 overfull >10pt in verbatim equations (§I-EXCEPTION)** |

> **Communication-Layer retrofit status: COMPLETE.** All Parts **A–P = ✅ done (A–K v17.16/v17.15; L v17.16; M v17.17; N v17.18; O v17.19 new)**. Parts C–K carry the full layer (On-Ramp + Bridge Prose + \physmeaning); Parts A–B carry the minimal layer (On-Ramp only — narrative Parts with no ZC seam, per Style Guide §31.7). The retrofit programme that began with the Part K pilot is finished for the whole edition.

---

## อ่านอะไรก่อนเริ่มงาน (by task type)

**ทุกงาน (operational):**
- ไฟล์นี้ (Governance Manifest) — รู้ว่าอะไร ACTIVE
- `CRF_Reference_LexiconLock_v4.md`
- `CRF_PWA_Scattered_Knowledge_Note_v2.md` (PWA-1..18 + PWA-TC-01..04)
- current `CRF_Complete_Index` (v17.18)

**เขียน ZC standalone paper ใหม่:**
- เพิ่ม: `CRF_ZC_Paper_Template_v4.tex` (คัดลอกเริ่มงาน) + `CRF_ZC_Preamble_v3_1.tex`
- `CRF_Style_Guide_v3_7.md`

**Upgrade Complete Edition (Part ใหม่):**
- เพิ่ม: `CRF_Complete_Edition_Upgrade_Protocol_v1_3.md` + `CRF_Integration_Execution_Script_v1_2.md`
- Previous Part `.tex` (เป็น source ของ inline superset preamble — §V)
- macro patch ล่าสุด

---

## เหตุผลที่มีไฟล์นี้ (PWA note)

ก่อน June 2026 project มีไฟล์ governance ซ้อนรุ่นกันหลายคู่ (v1.2/v1.3, v3.5/v3.6,v3.7 template 2 ไฟล์) โดยไม่มีบัญชีกลาง → เสี่ยงหยิบผิดรุ่น. นี่เป็น PWA pattern (confusion จากของซ้อนรุ่น). Manifest นี้คือ single source of truth ของสถานะ — แก้ที่ต้นเหตุ ไม่ patch ทีละจุด (PWA-DOWNSTREAM).

*Governance Manifest v1 — June 2026 (**Governance-sync session**: Index v17.24 [ZC141–145 registered + ZC134–145 zcbox re-homing, Part P deferred-volume subsection]; Bug Register v2.19 [scope correction — defects/scars only; BUG-COUNCIL-PARTF RESOLVED; OPEN bugs NONE]; PWA Note v3 [+PWA-23/24/OBS-GOV-01/STYLE-01 + scars #10/#11]; GAP-ZC141-01 closed, GAP-ZC142-01 opened, GAP-ZC143-01 dissolved, GAP-ZC134-01 advanced. Part P assembly = next session. Prior: Part O session → Edition v17.19; macro patch v17_19 (345); Edition A–O; ZC129 deferred)*
