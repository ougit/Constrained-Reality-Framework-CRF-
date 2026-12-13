# CRF Session Prompt Guide v1.0

**Purpose:** คำสั่งสั้นๆ ที่ Ougit ใช้เปิด session ใหม่กับ AI
**Governance:** Protocol v1.2 · Style Guide v3.5 · Preamble v3

---

## ลำดับ Documents (โหลดตามงาน)

```
เสมอ (ทุก session):
  [1] CRF_ZC_Preamble_v3.tex              ← macros, boxes
  [2] CRF_Style_Guide_v3_5.md             ← format rules

เพิ่มเมื่อเขียน/แก้ paper:
  [3] CRF_ZC_Paper_Template_v3.tex        ← base structure

เพิ่มเมื่อ integrate Part:
  [3] CRF_Upgrade_Protocol_v1_2.md        ← integration rules
```

**หลักการ:** โหลด [1]+[2] ก่อนเสมอ แล้วเพิ่ม [3] ตามงาน ไม่โหลดทั้ง 4 พร้อมกัน

---

## PROMPT 1 — เริ่มแชทใหม่ (ทั่วไป / ยังไม่รู้งาน)

**ใช้เมื่อ:** เปิด session ใหม่, ยังไม่แน่ใจว่าจะทำอะไร

```
CRF session start.

Governance stack:
- Preamble v3 (macros + boxes)
- Style Guide v3.5 (format)
- Upgrade Protocol v1.2 (integration + No-Loss + Gauge Fix embedded)
- ZC Paper Template v3 (paper base)

Gauge: T-canonical (d_s=3, n_m=5 exact)
Lexicon: S_dep=เสถียรภาพไม่อิสระ, S_ind=เสถียรภาพอิสระ

[แนบ documents ทั้ง 4 ไฟล์]

รอคำสั่ง
```

---

## PROMPT 2 — เขียน ZC Paper ใหม่

**ใช้เมื่อ:** ต้องการเริ่ม paper ใหม่ตั้งแต่ต้น

```
CRF ZC paper session.

Documents active:
- Preamble v3
- Style Guide v3.5
- ZC Paper Template v3

Gauge: T-canonical (d_s=3, n_m=5 exact)

งาน: เขียน ZC[XX] — [ชื่อ paper]
Target gap: [GAP-ID หรือ CONJ-ID]
Pillars: [ZCxx/THM-ID, ZCyy/LEM-ID — ถ้ารู้แล้ว]
Closing Tone: [A/B/C]

[แนบ Preamble v3 + Style Guide v3.5 + Template v3]
```

**หมายเหตุ:** ถ้ายังไม่รู้ pillars ละ field นั้นไว้ — AI จะถาม

---

## PROMPT 3 — Integrate Part ใหม่

**ใช้เมื่อ:** ต้องการ integrate ZC papers เข้า Complete Edition

```
CRF Part integration session.

Documents active:
- Preamble v3
- Style Guide v3.5
- Upgrade Protocol v1.2

Gauge: T-canonical (d_s=3, n_m=5 exact)

งาน: Integrate Part [LETTER] v[VERSION]
Papers to integrate: [list ไฟล์]
Previous Part: [LETTER] v[VERSION] — [N] pages

[แนบ Upgrade Protocol v1.2 + papers ที่จะ integrate]
```

---

## PROMPT 4 — ต่องานกลาง session (handoff)

**ใช้เมื่อ:** session เก่าหมด context หรือต่อจาก session ก่อน

```
CRF session resume.

Governance: Protocol v1.2 / Style Guide v3.5 / Preamble v3
Gauge: T-canonical

งานที่ค้างอยู่: [อธิบาย 1-2 บรรทัด]
Paper/Part: [ชื่อ]
สถานะล่าสุด: [เช่น "เขียนถึง Section THM-ZC76-01 แล้ว"]
ปัญหาที่เจอ: [ถ้ามี]

[แนบ draft ล่าสุด + documents ที่จำเป็น]
```

---

## ตาราง Quick Reference — โหลดอะไรเมื่อไหร่

| สถานการณ์ | Preamble | Style Guide | Template | Protocol |
|---|:---:|:---:|:---:|:---:|
| เริ่ม session ทั่วไป | ✓ | ✓ | ✓ | ✓ |
| เขียน ZC paper | ✓ | ✓ | ✓ | — |
| Integrate Part | ✓ | ✓ | — | ✓ |
| ต่องานกลาง paper | ✓ | ✓ | — | — |
| ตรวจ No-Loss violation | — | — | — | ✓ |

**ปกติ:** โหลดทั้ง 4 ใน Prompt 1 ได้เลย ถ้า context ไม่จำกัด

---

## คำสั่ง Inline ระหว่าง Session

สั้นๆ ที่ใช้บ่อย:

```
# ขอให้ตรวจ No-Loss
ตรวจ Reconstruction Test สำหรับ [section/paper นี้]

# ขอให้ตรวจ Gauge
ตรวจ gauge declaration ของ [paper นี้]

# ขอให้เริ่ม paper
เริ่ม ZC[XX] โดยใช้ Template v3
Target: [GAP-ID]
Pillars: [list]

# ขอให้ตรวจ compile checklist
ตรวจ M3 checklist สำหรับ [filename.tex]

# ขอสรุป atomic registry
สรุป Atomic Registry ของ paper นี้

# ขอ Shadow Council deliberate
Shadow Council: ควรทำ [X] หรือ [Y]?
```

---

## หมายเหตุการใช้งาน

**ควรบอก AI เมื่อไหร่:**
- **เริ่มแชท** — บอกตั้งแต่ต้น ถ้าจะเขียน paper ในแชทนั้น (ประหยัดการ re-explain)
- **ก่อนเขียน paper** — ถ้า session เปิดมาคุยเรื่องอื่นก่อน ค่อย switch โดยใช้ Prompt 2

**สิ่งที่ไม่ต้องบอกซ้ำ (AI จำจาก documents):**
- Box types และ colors
- Macro names
- PWA protocols
- Pattern Type vocabulary
- Canonical constants

**สิ่งที่ต้องบอกทุก session (AI ไม่รู้จาก documents):**
- Target gap / CONJ ที่จะปิด
- Pillars ที่เลือกใช้
- Discovery origin (ถ้ามี session notes)
- สถานะ draft ปัจจุบัน

---

*Guide version: v1.0 (May 2026)*
*Companion to: Upgrade Protocol v1.2 · Style Guide v3.5*
