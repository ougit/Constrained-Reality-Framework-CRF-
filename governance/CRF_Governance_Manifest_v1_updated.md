# CRF Governance Manifest

**Purpose:** หนึ่งตารางบอกว่าไฟล์ governance ไหน **ACTIVE** (ใช้ตอนนี้) และไหน **SUPERSEDED** (เก็บเป็นประวัติ ห้ามใช้เป็นกฎ). อ่านไฟล์นี้ก่อนเริ่มงานทุกครั้งเพื่อไม่หยิบผิดรุ่น.
**Maintained at:** primary account. อัปเดตทุกครั้งที่มี governance รุ่นใหม่.
**Last updated:** June 2026 (**Part O integration session**: ZC123 + V20.6 Erratum + ZC124–127 + ZC128 + the spiral ZC128.1–128.10 integrated verbatim into **Part O / Complete Edition v17.19** (Parts LXII–LXV, 162 pp, 0 err / 0 undefined / 0 multiply-defined / 0 overfull >10pt, 3-pass XeLaTeX; 180 labels namespaced -zcNN; 8 box top-ups; No-Loss 126/126 atomic IDs). Macro patch → **v17_19** (= v17_18 + 31 net-new, 345 total); Index → **v17.19** (Part O volume row + nav row + gap-registry rows + per-paper abstracts + load-bearing-equation rows). **Routing change:** ZC123 v2 / ZC124 v2 / V20.6 Erratum were previously queued for a v17.19 Part-N top-up; per author instruction they are now integrated into **Part O** instead (the v17.19 number is Part O). Edition now **A–O**. Pending governance deltas (Bug Register → v2.7; PWA-22; Genesis → v0.9) held at this arc seam. ZC129 deferred to a later volume. Prior: ZC123–124 **v2** session: σ_post = 0.358 traced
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
| **Bug Register** | **v2.17** | v2.16, v2.15, …, v2.1, v2, v1 | **v2.17 = the ZC134–136 arc.** BUG-OVERREAD registered (21=3×7 reading defect); NOT-GIFT03-01 central reason SUPERSEDED by ZC135 (21 has a ℤ₁₅ home — the 6 non-units; text preserved as scar); GIFT-03 stays HYP for the corrected stronger reason (15/21/36 are one ℤ₁₅-pairing object; Clifford∥ℤ₁₅ co-emerge from one crystallisation-voting root; a true 2nd domain must lie outside that root); PM-CLIFFORD-OUTSIDER-01 + PM-NBLM-02 scars added. ZC134/135/136 registered (deferred Part P). **OPEN bugs: NONE.** v2.16 = NSTAR relabel self-audit (GIFT-NSTAR-01 RETRACTED). v2.14 = BUG-K-COLLISION resolved by ZC133 |
| **PWA Note** | **+PWA-14..21 +TC-01..04** | Toolchain Addendum v1 (merged) | PWA-14 (verify the quantity), PWA-15 (read workstream status table), PWA-16 (identity homes are eras), PWA-17 (GI-tier values carry instrument provenance), PWA-18 (era-tag: finite-N estimator vs N→∞ exact), PWA-19 (forward-not-inversion, ZC128.4), **PWA-20 (promote the Discovery Note box deliberately — missed twice, ZC128.4/128.5)**, **PWA-21 (three clocks can hide as one; test at two regimes not one — ZC128.5)**, PWA-TC-01/02/03 + TC-04; PWA-17 closure recorded |
| **Macro patch (Edition)** | **v17_19** | v17_18, v17_17, v17_16, … | CONSOLIDATED single file; = v17_18 inlined + 31 net-new ZC123–128.10 macros (345 total). Replaces the chain |
| **Complete Edition Index** | **v17.22** | v17.21, v17.20, v17.19, … | v17.22 = the ZC134–136 arc registered (deferred to Part P): ZC134 Lorentz Without Lorentz (so(3,1) from Cl(3,0) grades 1⊕2), ZC135 partition 72 as ℤ₁₅-pairing (21 gets a home; BUG-OVERREAD), ZC136 the two faces of six ((p−1) law; 2+4 vs 3+3 as two projections). Master Open Gaps Registry: NOT-GIFT03-01 reason superseded; GIFT-03 HYP reason corrected; GAP-ZC134/135(advanced)/136 rows added. v17.21 = ZC133 registered. v17.20 = ZC130/131/132 registered. v17.19 = Part O volume |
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

> **Communication-Layer retrofit status: COMPLETE.** All Parts **A–O = ✅ done (A–K v17.16/v17.15; L v17.16; M v17.17; N v17.18; O v17.19 new)**. Parts C–K carry the full layer (On-Ramp + Bridge Prose + \physmeaning); Parts A–B carry the minimal layer (On-Ramp only — narrative Parts with no ZC seam, per Style Guide §31.7). The retrofit programme that began with the Part K pilot is finished for the whole edition.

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

*Governance Manifest v1 — June 2026 (**Part O session**: ZC123 + V20.6 Erratum + ZC124–127 + ZC128 + spiral ZC128.1–128.10 → Part O / Edition v17.19; macro patch v17_19 (345); Index v17.19; Edition A–O; GAP-ZC110-02 closed-by-reframe; pending Bug Register v2.7 / PWA-22 / Genesis v0.9; ZC129 deferred. Prior: ZC123–124 v2 + V20.6 Erratum standalone; Part N / v17.18)*
