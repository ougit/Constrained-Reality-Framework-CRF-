# CRF Governance Manifest

**Purpose:** หนึ่งตารางบอกว่าไฟล์ governance ไหน **ACTIVE** (ใช้ตอนนี้) และไหน **SUPERSEDED** (เก็บเป็นประวัติ ห้ามใช้เป็นกฎ). อ่านไฟล์นี้ก่อนเริ่มงานทุกครั้งเพื่อไม่หยิบผิดรุ่น.
**Maintained at:** primary account. อัปเดตทุกครั้งที่มี governance รุ่นใหม่.
**Last updated:** June 2026 (after Part K integration + Communication Layer).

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
| **Complete Edition Index** | **v17.15** | v17.14, … | ครอบ Parts A–K + ZC ถึง ZC87 + Front Matter pointer |
| **Front Matter** | **v1** (NEW) | — | Tier-0 door: What-is-CRF + Map-Not-Reality + Master Notation Key |
| **Genesis Addendum** | v0.4 (draft) | — | ontogenetic origins; ยังเป็น draft |

---

## Complete Edition Parts — สถานะ compile

| Part | Internal Parts | ZC range | รุ่น | Communication Layer |
|---|---|---|---|---|
| A–G | I–XXXVIII | early | v17.5–v17.9 | ยังไม่ retrofit (v3.2/3.3 era) |
| H | (Part H) | — | v17.12 | ยังไม่ retrofit |
| I | XXXIX–XLIII | — | v17.12 | ยังไม่ retrofit |
| J | XLIX–LII | ZC76–82 | v17.13 | ยังไม่ retrofit |
| **K** | **LIII–LVI** | **ZC83–87** | **v17.15** | **✅ On-Ramp + Bridge Prose + \physmeaning (PILOT)** |

> **On-Ramp/Bridge-Prose retrofit ของ Parts A–J = งานใหญ่ที่เลื่อนไว้** ใช้ Part K เป็นแม่แบบ. Retrofit เป็น incremental + optional ไม่ใช่ retroactively mandatory.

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
