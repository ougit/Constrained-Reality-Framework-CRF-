# CRF PWA Scattered Knowledge Note — v3.2 (paste-ready delta, append-only)
# Supersedes CRF_PWA_Note_v3_2_DELTA.md (interim, written mid-arc — kept as
# scar; its two rules PWA-27/28 are carried here unchanged plus two more).
# Insert the four PWA blocks after PWA-26; append scar-index items after #14.
# Author ratifies the numbering.

---

### PWA-27 — Wrapper-is-source: an anchor-passing reconstruction is not the instrument

**Born:** PM-ZC173-02 (ZC173 session, July 2026).

A measurement protocol reconstructed from published papers alone **passed
every declared anchor** — spectral gap λ₂ to 0.1–4%, coupling K to 3–11%, the
invariant product τ·K·λ₂ to ≤15% per point — and still produced a different
dynamical regime: drift slope −0.37 against the canonical −0.31…−0.16, and an
*inverted* N-trend of τ_sync. Root cause: anchors pin a handful of moments; a
protocol is a whole trajectory. The papers' phrase "canonical V21.3 dynamics"
meant the canonical **laws** running inside a reduced wrapper (no spatial-bias
init, no Ψ/metric layer) — a distinction no anchor could see.

**กฎ:** เมื่อจะต่อ arc การวัด ให้ถือว่า **ไฟล์ probe/wrapper ตัวจริงคือ
instrument of record** — กู้มาก่อนอ่าน verdict ใด ๆ (PWA-4 บังคับกับ *code*
ไม่ใช่แค่ .tex). ถ้ากู้ไม่ได้จริง ๆ verdict ที่ได้จาก reconstruction ต้องติดป้าย
**conditional** และต้องรันซ้ำเมื่อ source โผล่ — ซึ่งเป็นสิ่งที่ช่วยเซสชัน ZC173
ไว้ได้จริง.

**Cross-ref:** Bug Register PM-ZC173-02; ZC173 §Pre-Work Audit Record.

---

### PWA-28 — Expectation-embedded-in-design: pre-commit the assumption behind the "cleanest cell", not just the test

**Born:** PM-ZC174-01 (ZC174 session, July 2026). Sibling of PWA-26.

PWA-26 จับ expectation ที่รั่วเข้าฝั่ง **คำตอบ** ของ pre-commit; ตัวนี้จับที่รั่วเข้า
ฝั่ง **การออกแบบ** — เลือก cell/gain/grid ไหนว่า "สะอาดที่สุด" สำหรับตัดสิน.
ZC174's T4 เลือก gain 32 เพราะเชื่อว่า "กราฟรบกวนน้อยสุด → ใกล้ mean-field
b = 1 ที่สุด". ข้อมูลกลับด้าน: b ใกล้ 1 ที่สุดที่ gain 8 (0.889) และไกลที่สุดที่
gain 32 (1.446). Gate ที่เป็นตัวเลขยังทำงานถูกต้อง verdict จึงไม่ปนเปื้อน — แต่
รอดเพราะบังเอิญวัด gain ladder ทั้งชุดอยู่แล้ว.

**กฎ:** pre-commit ใดที่ต้องเลือก configuration "สะอาดที่สุด" ต้อง (i) เขียน
สมมติฐานทางฟิสิกส์ที่อยู่เบื้องหลังการเลือกออกมาเป็นข้อความ และ (ii) บังคับให้
probe รายงานปริมาณที่ **ทดสอบสมมติฐานนั้นเอง** ข้ามทั้ง grid — เพื่อให้
expectation ที่กลับด้านกลายเป็น *ข้อมูล* แทนที่จะเป็น bias เงียบ ๆ.

**Cross-ref:** Bug Register PM-ZC174-01; PWA-26 (guard-bias).

---

### PWA-29 — Absence-of-evidence verdicts are claims about the search, not about the corpus

**Born:** PM-SIGMA-HUNT-01 (σ_Ω pedigree session, July 2026).

ระหว่างล่าที่มาของ σ_Ω ผ่านเอกสาร 15 ฉบับ มีการออก verdict สามครั้ง **ผิดสอง**:
(i) "orphan — ไม่มีเอกสารต้นทาง" ล้มเมื่อ CRF_21_Final_v2 โผล่มาพร้อมคู่ตัวเลข;
(ii) "citation เพี้ยนชื่อแต่ชี้ตระกูลถูก" ล้มเมื่อ **CRF_21_Gaps_ab** ตัวจริงโผล่มา
พร้อมชื่อไฟล์ตรงเป๊ะและสมการ K_c = (2/π)σ_Ω ใน §3.1; (iii) บัญชีที่รอด —
category transplant — เห็นได้หลังการอ่าน IDV เต็มฉบับที่ถูกบังคับโดย PM-ZC176-01.

**กฎ:** คำตัดสินรูปแบบ "สิ่งนี้ไม่มีต้นทาง / ไม่มีอยู่ / ไม่เคยถูกเขียน" ต้อง
ติดป้าย **ขอบเขตการค้นหา** เสมอ (ค้นอะไรไปแล้วบ้าง กี่ฉบับ ด้วยคำค้นอะไร) และ
ตั้ง tier เป็น **OBS-with-scope** ไม่ใช่คำตัดสินเปล่า. ยิ่ง corpus ใหญ่ ยิ่งต้อง
ระบุขอบเขต — เพราะ absence เป็นคุณสมบัติของการค้น ไม่ใช่ของ corpus.

**หมายเหตุเชิงบวก:** spiral discipline ทำงานถูกต้อง — การกลับมาที่วัตถุเดิมจาก
กำแพงใหม่ทุกครั้งล้ม verdict เดิมได้ทุกครั้ง. ที่ต้องแก้คือ *การตั้ง tier ของ
verdict ระหว่างทาง* ไม่ใช่กระบวนการ.

**Cross-ref:** Bug Register PM-SIGMA-HUNT-01, BUG-SIGMA-OMEGA-PEDIGREE.

---

### PWA-30 — Seed-family contamination: condition on the draw, or scale the seeds

**Born:** PM-ZC175-01 (ZC175 session, July 2026).

Seed ชุดเดิม {12345, 999, 777} ถูกใช้ซ้ำในทุก probe และทุกเปเปอร์ตั้งแต่ ZC168
ทำให้ค่า initial draw r₀ เป็น **ตัวเดียวกัน** ข้ามทุกระบบและทุกเปเปอร์ และเพราะ
var(ln r₀) **ไม่หดตาม N** ทุก N-trend ที่ใช้ seed น้อยจึงพก fingerprint ขนาด
O(1) ร่วมกัน — reproduce ทั้ง dip ที่ N = 1600 และ jump ที่ N = 3200 และ b-fit
ที่เด้งไปมาของ ZC174 ได้ตรงเครื่องหมาย. Audit (ประกาศเกณฑ์ก่อนคำนวณ):
corr(t₀.₂·K, −2 ln r₀) = 0.967 / 0.938 / 0.936 ในสามระบบอิสระ.

**กฎ:** เมื่อเป้าหมายการวัดขึ้นกับ initial-condition draw ที่ **ความแปรปรวนไม่หด
ตามตัวแปรที่สแกน** ต้องเลือกอย่างใดอย่างหนึ่ง: (i) **condition** บน draw นั้นตรง ๆ
(บันทึกค่าต่อ run แล้ว regress), หรือ (ii) **scale จำนวน seed** ให้พอกับ resolution
ที่ต้องการ. และ **ห้ามใช้ seed ชุดเล็กชุดเดิมซ้ำข้าม N-scan ทั้ง arc** — ไม่มี probe
ไหนผิดเดี่ยว ๆ แต่ทั้งตระกูลผิดพร้อมกัน.

**สถานะ:** รับเป็น protocol ในเปเปอร์แล้ว (DEF-ZC175-01, ZC175) สำหรับ
phase-face timing probe ทุกตัว.

**Cross-ref:** Bug Register PM-ZC175-01; ZC175 §Pre-Work Audit Record.

---

## Scar index — additions (append after #14)

15. **Anchor-passing wrong instrument (PM-ZC173-02, ZC173):** reconstruction
    ผ่าน anchor ครบทุกตัวแต่เป็นคนละ regime; wrapper file คือ source. (= PWA-27.)
16. **Expectation-embedded-in-design (PM-ZC174-01, ZC174):** การเลือก "cell
    สะอาดที่สุด" พก physical assumption ที่ข้อมูลกลับด้าน; ให้รายงาน assumption
    เป็นปริมาณ. (= PWA-28.)
17. **Absence-verdict without scope (PM-SIGMA-HUNT-01, σ_Ω hunt):** verdict
    "ไม่มีต้นทาง" ถูกล้มสองครั้งด้วยเอกสารที่โผล่มาทีหลัง; absence เป็นคุณสมบัติ
    ของการค้น ต้องติดป้ายขอบเขต. (= PWA-29.)
18. **Seed-family fingerprint (PM-ZC175-01, ZC175):** seed ชุดเดิมทั้ง arc ทำให้
    ln r₀ เป็น draw ร่วม; var ไม่หดตาม N; N-trend ทุกอันพก O(1) fingerprint.
    (= PWA-30, DEF-ZC175-01.)
19. **Reader's shortcut = writer's tilde (PM-ZC176-01, ZC176):** สรุปเนื้อหา
    เอกสารจากประโยคเดียวโดยไม่อ่านครบ เป็น species เดียวกับการเขียน tilde แล้ว
    ปิดด้วยประโยคที่ฟังดูเหมือนใบเสร็จ; PWA-4 ผูกกับ *ผู้อ่าน* ด้วย.
20. **Template drift across siblings (PM-FORM-ZC173176-01, assembly):**
    FORM-2LAYER ที่เทียบกับเปเปอร์ล่าสุดแทนที่จะเทียบกับ model มาตรฐานสูงสุด
    ทำให้สืบทอด template ที่ตัดทอน (ไม่มี Pre-Work Audit Record / Numerical
    Recap) ข้ามสี่ฉบับ. **เทียบกับตัวที่ดีที่สุด ไม่ใช่ตัวที่ใหม่ที่สุด.**
