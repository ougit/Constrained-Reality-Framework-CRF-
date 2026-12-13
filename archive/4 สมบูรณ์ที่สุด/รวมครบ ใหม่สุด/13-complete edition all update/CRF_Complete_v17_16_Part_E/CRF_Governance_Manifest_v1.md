# CRF Governance Manifest

**Purpose:** หนึ่งตารางบอกว่าไฟล์ governance ไหน **ACTIVE** (ใช้ตอนนี้) และไหน **SUPERSEDED** (เก็บเป็นประวัติ ห้ามใช้เป็นกฎ). อ่านไฟล์นี้ก่อนเริ่มงานทุกครั้งเพื่อไม่หยิบผิดรุ่น.
**Maintained at:** primary account. อัปเดตทุกครั้งที่มี governance รุ่นใหม่.
**Last updated:** June 2026 (after Communication-Layer retrofit arc: Parts J, I, H, G, F, then E → all v17.16; Index → v17.16).

> **กฎเหล็ก:** ถ้าเจอไฟล์ governance สองรุ่นที่ขัดกัน ให้ยึดรุ่นที่ตารางนี้บอกว่า ACTIVE เสมอ. SUPERSEDED files เก็บไว้เป็น scar/historical record (ตามหลัก CRF "Phase Misalignment ไม่ใช่ Error") — แต่ **ห้ามใช้เป็นกฎ**.

---

## ตารางสถานะ governance (June 2026)

| เอกสาร | รุ่น ACTIVE | รุ่น SUPERSEDED (เก็บ ไม่ใช้) | หมายเหตุ |
|---|---|---|---|
| **Style Guide** | **v3.6** | v3.5, v3.4, v3.3 | v3.6 = format (1–30) + Communication Layer (§31): Audience tiers, On-Ramp, Bridge Prose, \physmeaning, Map-Not-Reality |
| **Upgrade Protocol** | **v1.3** | v1.2, v1.1; CUIP v1.1; No-Loss Ext v1.0; Gauge Fix v1.0 | v1.3 แก้ 3 conflict (preamble §V, overfull §I-EXCEPTION, PWA-11/12) + Communication Layer §U |
| **Integration Script** | **v1.2** | v1.1, v1.0 | v1.2 template = 12pt inline superset preamble (ไม่ใช่ \input Preamble v3); A2 = full set-diff; On-Ramp step |
| **ZC Preamble** | **v3.1** | v3 (=internally "v3.5") | v3.1 เพิ่ม \physmeaning. ใช้กับ **ZC standalone เท่านั้น** (ไม่ \input เข้า Complete-Edition Parts — §V) |
| **ZC Paper Template** | **v4** | Template_v3, Template (no suffix) | v4 = audience-tier header + On-Ramp slot + inputs Preamble v3.1. **มี template เก่า 2 ไฟล์ — ทั้งคู่ historical** |
| **Lexicon Lock** | **v4** | — | ไม่เปลี่ยน. S_dep/S_ind canonical |
| **Macro patch (Edition)** | **v17_15** | v17_14, v17_13, … | chain แต่ละรุ่น \input รุ่นก่อนหน้า; v17_15 เพิ่ม 8 ZC83-87 macros + \physmeaning |
| **Complete Edition Index** | **v17.16** | v17.15, v17.14, … | ครอบ Parts A–K + ZC ถึง ZC87 + Front Matter pointer; v17.16 = Comm-Layer retrofit ของ Parts E,F,G,H,I,J |
| **Front Matter** | **v1** (NEW) | — | Tier-0 door: What-is-CRF + Map-Not-Reality + Master Notation Key |
| **Genesis Addendum** | v0.4 (draft) | — | ontogenetic origins; ยังเป็น draft |

---

## Complete Edition Parts — สถานะ compile

| Part | Internal Parts | ZC range | รุ่น | Communication Layer |
|---|---|---|---|---|
| A–D | I–XXVI | early | v17.5–v17.6 | ยังไม่ retrofit (v3.2/3.3 era) |
| **E** | **XXVII–XXX** | **ZC31–40** | **v17.16** | **✅ retrofit (seventh; On-Ramp + 10 Bridge Prose + \physmeaning on THM-ZC37-01; macro repoint v17_7→v17_15; On-Ramp placed before TOC-neutralize)** |
| **F** | **XXXI–XXXIV** | **ZC41–44** | **v17.16** | **✅ retrofit (sixth; On-Ramp + 4 Bridge Prose + \physmeaning on THM-ZC41-01; macro repoint inline+absent-v17_7 → v17_15)** |
| **G** | **XXXV–XXXVII** | **ZC45–49** | **v17.16** | **✅ retrofit (fifth; On-Ramp + 5 Bridge Prose + \physmeaning on THM-ZC45-01)** |
| **H** | **XXXVIII–XLIII** | **ZC50–63** | **v17.16** | **✅ retrofit (On-Ramp + Bridge Prose + \physmeaning; +clearpage longtable fix)** |
| **I** | **XLIV–XLVIII** | **ZC64–75** | **v17.16** | **✅ retrofit (stale Part-H header corrected; macro repoint v17_12→v17_15)** |
| **J** | **XLIX–LII** | **ZC76–82** | **v17.16** | **✅ retrofit (7 Bridge Prose; \physmeaning on THM-ZC76-01)** |
| **K** | **LIII–LVI** | **ZC83–87** | **v17.15** | **✅ On-Ramp + Bridge Prose + \physmeaning (PILOT)** |

> **Communication-Layer retrofit status:** Parts **E, F, G, H, I, J, K = ✅ done (v17.16/v17.15)**; Parts **A–D = ยังไม่ retrofit** (v3.2/3.3 era, oldest, lowest priority). ใช้ Part K (หรือ E/F/G/H/I/J) เป็นแม่แบบ. Retrofit เป็น incremental + optional ไม่ใช่ retroactively mandatory.

---

## อ่านอะไรก่อนเริ่มงาน (by task type)

**ทุกงาน (operational):**
- ไฟล์นี้ (Governance Manifest) — รู้ว่าอะไร ACTIVE
- `CRF_Reference_LexiconLock_v4.md`
- `CRF_PWA_Scattered_Knowledge_Note.md` (PWA-1..12)
- current `CRF_Complete_Index` (v17.15)

**เขียน ZC standalone paper ใหม่:**
- เพิ่ม: `CRF_ZC_Paper_Template_v4.tex` (คัดลอกเริ่มงาน) + `CRF_ZC_Preamble_v3_1.tex`
- `CRF_Style_Guide_v3_6.md`

**Upgrade Complete Edition (Part ใหม่):**
- เพิ่ม: `CRF_Complete_Edition_Upgrade_Protocol_v1_3.md` + `CRF_Integration_Execution_Script_v1_2.md`
- Previous Part `.tex` (เป็น source ของ inline superset preamble — §V)
- macro patch ล่าสุด

---

## เหตุผลที่มีไฟล์นี้ (PWA note)

ก่อน June 2026 project มีไฟล์ governance ซ้อนรุ่นกันหลายคู่ (v1.2/v1.3, v3.5/v3.6, template 2 ไฟล์) โดยไม่มีบัญชีกลาง → เสี่ยงหยิบผิดรุ่น. นี่เป็น PWA pattern (confusion จากของซ้อนรุ่น). Manifest นี้คือ single source of truth ของสถานะ — แก้ที่ต้นเหตุ ไม่ patch ทีละจุด (PWA-DOWNSTREAM).

*Governance Manifest v1 — June 2026*
