# คู่มือมาตรฐานการสื่อสารทางวิชาการ
## แนวทางปฏิบัติการใช้โปรโตคอลการเชื่อมโยง (Interface Protocol) และคำศัพท์เทคนิคใน Constrained Reality Framework (CRF)

> **Governance:** CUIP v1.1 · CRF Style Guide v3.8 · **Lexicon Lock v5.1**
> **v5.1 (July 2026):** additive only — +§9.3 (two root species, from OBS-ZC195.0-02) and a patch-note row. v5 body carried verbatim (No-Loss).
> **Gauge:** T-canonical ($d_s = 3$ exact, $n_m = 5$ exact)
> **Supersedes:** Lexicon Lock v4 (v4.1, May 2026). v4 preserved unaltered (No-Loss).

---

## Patch note (v5) — what changed and why

v5 closes the three findings of `CRF_LexiconLock_Audit_v1.md` and adds the
vocabulary this arc required. **No entry of v4 is deleted; §3.1's core pair
is carried verbatim.**

| # | change | source |
|---|---|---|
| 1 | **DEF-RN06 / DEF-RN07 split ratified.** DEF-RN06 keeps its v4 meaning (Receiver-Independence Test). The over-weld ban is now **DEF-RN07**. Convention Bridge Note added (§6.1). | Audit Finding 1 |
| 2 | **β corrected.** Canonical β = **2.2121135** = $3\ln 2/D_0$. The v4 value 2.2571 is a **transcription error**, not a variant: v4's own $D_0$ contradicts it. §7.4 corrected, error recorded not erased. | Audit Finding 2 |
| 3 | **Instrument layer added** to the Resolution Layer Framework (§2). | Audit Finding 3 |
| 4 | **κ added** to the canonical constants table (§7.4). | Audit Finding 3 |
| 5 | **§8 หลัก 3 amended** with the frame-doubt rule (PWA-36). | Audit Finding 3 |
| 6 | **§8 หลัก 1 amended:** the zero-free-parameter standard is a **checkable property**, not a claim; §10 points to where it is demonstrated. | ZC194, PM-ZC194-02 |
| 7 | **§9 added** — convergence vocabulary (PWA-43): *reach of a root*, *cross-formalism robustness*. | ZC194, PWA-43 |
| 8 | **§10 added** — pointer to the audit records and the constants ledger. | Audit Finding 3 |
| 9 | **§9.3 added (v5.1)** — *rational-layer root* / *exponential-layer root*, so a Type-3 reach record can state which layer its chain passes through. | OBS-ZC195.0-02 |

---

## 1. บทนำและความสำคัญของการสื่อสารเชิงกลยุทธ์ในงานวิจัย CRF

*(carried from v4, unchanged)*

ในขอบเขตการวิจัยภายใต้ทฤษฎี Constrained Reality Framework (CRF) การใช้ภาษาที่ถูกต้องแม่นยำไม่ได้เป็นเพียงเรื่องของสุนทรียศาสตร์ทางวรรณกรรม แต่เป็นโครงสร้างพื้นฐานเชิงกลยุทธ์ (Strategic Infrastructure) ที่ทำหน้าที่ป้องกันการตีความผิดเชิงปรัชญา (Ontological misreading)

ตามหลักการ CLM-RN01 เอกสารฉบับนี้ยืนยันจุดยืนเชิงภววิทยาว่า **"CRF เป็นแบบจำลองที่บรรยายความจริง แต่ไม่ได้ประกอบสร้างความจริง"**

วัตถุประสงค์หลัก:

- มาตรฐาน **Lexicon Lock v5**: นิยามและศัพท์เทคนิคตายตัว ป้องกันการปนเปื้อนทางคำศัพท์
- ยืนยันว่าเอกภพไม่ได้ดำเนินอยู่บนทรัพยากรภายนอก แต่ดำรงอยู่ด้วยตนเองภายใต้ **เสถียรภาพไม่อิสระ ($S_{\rm dep}$)**
- โปรโตคอลการเชื่อมโยง (**DEF-RN05**): สะพานทางภาษาสำหรับนักวิจัยฟิสิกส์กระแสหลัก

---

## 2. การจำแนกโครงสร้างข้อมูลตามชั้นความละเอียด (Resolution Layer Framework — DEF-RN02)

**v5: สี่ชั้น** (v4 มีสามชั้น; ชั้นที่สี่เพิ่มตาม Audit Finding 3)

| ชั้น | นิยาม | ลักษณะเฉพาะ | ต้นทุน $T$ | ตัวอย่าง |
|---|---|---|---|---|
| $R_0$ (Current) | ชั้นข้อมูลพื้นฐาน | เป็นอิสระจากผู้สังเกต | $T(R_0) = 0$ | $\nabla\Pr$, $D_0$, สนามข้อจำกัด, จำนวนนับเชิงคอมบิเนทอริกส์ |
| $R_1$ (Wave) | ชั้นข้อมูลในรูปคลื่น | รูปแบบการแพร่ของ $D_{\rm KL}$ ก่อนยุบตัว | $T(R_1) = \varepsilon_0^2\,\Sigma_{\rm inv}\,dt$ | โครงสร้างคลื่น, $F$, $\Psi$, $\Phi$ |
| $R_{\max}$ (Node) | ชั้นข้อมูลที่ตัดสินแล้ว | ผลลัพธ์ตามกฎของ Born | $T(R_{\max}) = \beta = 2.2121135$ | R-event, สารสนเทศ Shannon |
| **Instrument** *(new v5)* | **ชั้นที่กระบวนการวัดบังคับขึ้นเอง** | **ไม่ใช่กฎ และไม่ใช่ engine — เป็นสิ่งที่ estimator/pipeline บังคับ** | **ไม่มี cost-T; ไม่ใช่ dynamical** | **estimator null, finite-$N$ floor, seed-inflation, การเลือก window** |

### 2.1 ทำไมต้องมีชั้น Instrument (DEF-RN08, new v5)

ก่อน v5 คำศัพท์มีเพียงกฎ ($R_0$) กับ engine ผลคือส่วนที่**เครื่องมือวัดบังคับขึ้น** ไม่มีชื่อเรียก และถูกโยนไปเป็นความผิดของ engine — ZC188 แสดงว่าราว 1/3 ของ $a(N,g)$ เป็นของ instrument และราว 1/4 เป็น seed-inflation ความคลาดเคลื่อนนี้ยืนอยู่เจ็ดเปเปอร์เพราะไม่มีคำสำหรับมัน

**กฎการใช้:** ก่อนจะบอกว่าสิ่งใดเป็นของ engine ต้องสร้าง **engine-free null** ที่มี finite-$N$ และ pipeline เดียวกันก่อน (PWA-37) สิ่งที่ null ก็ให้ค่าเดียวกัน = ชั้น Instrument ไม่ใช่ผลของกฎและไม่ใช่ผลของ engine

### 2.2 น้ำหนักแห่งความจริง vs สารสนเทศแชนนอน (DEF-RN03)

*(carried from v4, unchanged)*

1. **น้ำหนักแห่งความจริง ($W_R$)**: สมบัติของเอนทิตีในชั้น $R_0$ ดำรงอยู่และมีอิทธิพลเชิงสาเหตุโดยไม่ต้องมีผู้รับสาร
2. **สารสนเทศแชนนอน ($I_{\rm Shannon}$)**: สมบัติในชั้น $R_{\max}$ เกิดหลัง R-event เพื่อลดความไม่แน่นอนในทัศนะของผู้สังเกต

---

## 3. มาตรฐานคำศัพท์คงที่ (Lexicon Lock v5)

### 3.1 ตารางคำศัพท์หลัก *(carried verbatim from v4)*

| ภาษาไทย | ภาษาอังกฤษ | บาลี / สัญลักษณ์ |
|---|---|---|
| **เสถียรภาพไม่อิสระ** | Conditioned Stability | saṅkhāra / $S_{\rm dep}$ |
| **เสถียรภาพอิสระ** | Unconditioned Stability | asaṅkhāra / $S_{\rm ind}$ |

### 3.2 กฎการใช้งาน

- ห้ามใช้ "ความมั่นคงแบบมีเงื่อนไข / ไร้เงื่อนไข" (คำ pre-v4)
- ห้ามใช้ "Substrate" ในความหมายว่าเอกภพรันอยู่บนทรัพยากรภายนอก
- ห้ามใช้ "Information" สำหรับปริมาณชั้น $R_0$ — ใช้ "Resolution" หรือ "Constraint" (ทดสอบด้วย DEF-RN06)

---

## 4–5. *(carried from v4, unchanged)*

หมวด Interface Protocol (DEF-RN05) และหมวดการอ้างอิงข้ามสาขา คงเดิมทั้งหมด

---

## 6. การทดสอบและข้อห้าม (DEF-RN06, DEF-RN07)

### 6.1 DEF-RN06 — Receiver-Independence Test *(v4 meaning, retained)*

> ปริมาณนี้นิยามได้ชัดเจนหรือไม่ หากไม่มี R-event เกิดขึ้นเลย
> **ได้** → ชั้น $R_0$ → ใช้คำ "Resolution / Constraint"
> **ไม่ได้** → ชั้น $R_{\max}$ → ใช้คำ "Information" ได้

### 6.2 DEF-RN07 — Over-Weld Ban *(renamed in v5)*

> ห้ามผูกค่าที่วัดได้เข้ากับค่าคงที่ในคอร์ปัสด้วยความใกล้เชิงตัวเลข โดยไม่มีการอนุมานเชิงโครงสร้าง

**Convention Bridge Note (ratified v5):**

> ในเอกสาร ZC168–ZC193 คำว่า "DEF-RN06" ที่ปรากฏใน**บริบทของการจับคู่ค่า (value matching)** หมายถึง over-weld ban ซึ่งปัจจุบันคือ **DEF-RN07** เนื้อหาเชิงตัวเลขไม่เปลี่ยน ไม่มีการแก้ .tex ใดๆ (No-Loss) — bridge note นี้เป็นตัวถือ mapping
> ตั้งแต่ ZC194 เป็นต้นไป ให้อ้าง DEF-RN07 สำหรับ over-weld ban เท่านั้น

**หมายเหตุ governance:** การชนกันของ ID นี้เป็นสายพันธุ์เดียวกับปัญหา pedigree ของ $\sigma_\Omega$ — ป้ายเดียว เนื้อหาสอง

---

## 7. ค่าคงที่และปริมาณเชิงตัวเลข

### 7.4 ตารางค่าคงที่ T-canonical *(corrected and extended in v5)*

| สัญลักษณ์ | ค่า | ที่มา | สถานะ |
|---|---|---|---|
| $d_s$ | 3 (exact) | crystallisation outcome (GeomLock/NodeLifecycle; ZC123, V20.6) | **R-layer outcome ไม่ใช่พีชคณิต** |
| $n$ | 8 = $2^{d_s}$ | powerset | $R_0$ |
| $n_m$ | 5 = $n - d_s$ | matter split | $R_0$ |
| $\|\mathbb{Z}_{15}\|$ | 15 = $T_{n_m}$ | THM-Z101 (closed v17.3) | $R_0$ |
| $\alpha$ | $\ln 2$ | δ-bit entropy | $R_0$ |
| $D_0$ | $n(1-e^{-1/n}) = 0.940025$ | K2 (gauge-invariant) | $R_0$ |
| **$\beta$** | **2.2121135** = $3\ln 2/D_0$ = $d_s\mathcal{G}$ | K11 | **corrected v5** |
| **$\kappa$** *(new)* | **$\sqrt{3}\ln 2/8 = 0.1500708$** | ใช้ verbatim โดย engine | $R_0$ |
| $\kappa_R$ | $\ln 15/(15\sqrt{d_s}) = 0.10423$ | THM-ZC119-01 | DER, residual 0.23% open |
| $\varepsilon_{\rm bare}$ | $1/n = 0.125$ | นิยาม | $R_0$ |
| $\varepsilon_{\rm EIC}$ | 0.0075516147 | K35 inversion | **measured / MEASURED-MARKED** |
| $\varepsilon_{\rm univ}$ | 0.007599 | THM-ZC54-01 | bridge layer |
| $\varepsilon_{\rm TLS}$ | 0.007550 | spectral layer | spectral layer |

### 7.5 บันทึกความคลาดเคลื่อนของ β *(new v5, error preserved not erased)*

v4 §7.4 ระบุ β = 2.2571 ซึ่ง**ผิด** ไม่ใช่ค่าทางเลือก:

- v4 เองระบุ $D_0 \approx 0.9400 = n(1-e^{-1/n})$
- $3\ln 2 / 0.940025 = 2.2121135$
- ช่องว่าง 2.03% — มากเกินกว่าจะเป็นการปัดเศษ
- **v4 ขัดแย้งกับตัวเอง** ค่า 2.2571 ไม่มี witness line ในคอร์ปัส

**สถานะ:** 2.2571 = transcription error, ถอนจากการใช้งาน แต่บันทึกไว้ที่นี่ ไม่ลบ (No-Loss)
**ผลกระทบ:** ไม่มี — engine ไม่ใช้ β โดยตรง ไม่มีผลลัพธ์ใดในคอร์ปัสได้รับผล

### 7.6 กฎการอ้าง ε *(new v5)*

$\varepsilon$ มีหลายค่าและ**คนละชั้น** ห้ามเทียบข้ามชั้น — THM-ZC71-01 พิสูจน์แล้วว่า $\varepsilon_{\rm TLS} \in \mathbb{Q}$ และ $\varepsilon_{\rm univ} \in \mathbb{Q}(\sqrt5)\setminus\mathbb{Q}$ อยู่ในสนามที่แยกกันเชิงพีชคณิต การแยกชั้นเป็น**ผลลัพธ์เชิงโครงสร้าง ไม่ใช่ข้อบกพร่อง**

**ทุกครั้งที่เขียน $\varepsilon$ ต้องระบุ subscript** การเขียน $\varepsilon_0$ เปล่าๆ เป็นความคลุมเครือที่ห้ามใช้ตั้งแต่ v5

---

## 8. หลักปฏิบัติ

### หลัก 1 — Zero Free Parameters *(amended v5)*

**v4:** "ทุกปริมาณต้องสืบย้อนถึง δ"

**v5 amendment:** ข้อความนี้เป็น **สมบัติที่ตรวจสอบได้ (checkable property) ของกราฟการอนุมาน ไม่ใช่ข้ออ้างที่ต้องหาหลักฐานมาสนับสนุน**

ผลที่ตามมาสองข้อ:

1. การตรวจสอบคือ **audit** ไม่ใช่การโต้แย้ง — ผลผลิตคือ *audit record* พร้อม tag (§10)
2. **ห้ามเรียกว่า "claim"** การเรียกผิดทำให้ reach record ถูกจัดไปอยู่แกนหลักฐาน ซึ่งเป็นแกนที่ E4 ปฏิเสธมันอย่างถูกต้อง (PM-ZC194-02)

**เกณฑ์ "เป็นหนึ่งเดียวกับ CRF อย่างสมบูรณ์":** โซ่จากปริมาณนั้นถึงสัจพจน์**ไม่ขาด** ไม่ใช่ค่าตรงกัน

**ข้อบังคับการรายงาน:** โซ่ที่ผ่าน $d_s = 3$ ต้อง**ประกาศ R-layer joint** เพราะ $d_s=3$ เป็นผลลัพธ์เชิงพลวัต ไม่ใช่ขั้นพีชคณิต โซ่อาจปลอดพารามิเตอร์ได้โดยไม่ต้องเป็นพีชคณิตทั้งเส้น และ record ที่ไม่ประกาศ joint คือ record ที่กล่าวเกิน

### หลัก 2 — Form before value *(carried)*

อนุมานว่าโครงสร้างบังคับอะไร แล้วจึงเทียบกับข้อมูล ห้ามฟิตค่าแล้วย้อนสร้างกลไก

### หลัก 3 — Failure Stance *(amended v5)*

**v4:** บันทึกสมมติฐานที่ถูก falsify เป็น scar

**v5 amendment (frame-doubt rule, PWA-36):** ก่อนยอมรับคำตัดสินว่า "ตาย" ให้ตรวจว่าอะไรตายจริง — **observation / mechanism / frame** สมมติฐานที่ถูกฆ่าอาจตายเฉพาะใน**กรอบ** ไม่ใช่ตายในฐานะ**ปรากฏการณ์**

ทุก NOT-result ต้องมี **survivor register** ระบุสามชั้นนี้

---

## 9. คำศัพท์ความบรรจบ (new v5 — PWA-43)

เมื่อค่าหลายค่าบรรจบกัน ต้องจัดชนิดก่อนตัดสิน ห้ามข้ามไป promote และห้ามข้ามไป deflate

| ชนิด | นิยาม | คำที่ใช้ | ใบอนุญาต |
|---|---|---|---|
| **1** | โดเมนอิสระ วัตถุแยกกัน ข้ออ้างคนละข้อ | *independent confirmation* | E4 ใช้ได้ promote ได้ |
| **2** | โดเมนอิสระ วัตถุเดียว (ไม่แชร์เครื่องมือ) | **cross-formalism robustness** | ห้าม promote ข้ออ้าง; **ชั่วคราวเสมอ** |
| **3** | หลายเส้นทาง รากเดียว (แสดงเส้นทางร่วมได้) | **reach of a root** | ห้ามนับเป็นพยาน (E4); **ห้ามลบทิ้ง** |

### 9.1 นิยามคำใหม่

- **reach of a root** — รายชื่อโครงสร้างที่รากรับน้ำหนัก เป็น**การวัดเชิงการอนุมาน** บอกว่าอะไรจะเปลี่ยนถ้ารากเปลี่ยน **ไม่ใช่หลักฐานว่ารากถูก**
- **cross-formalism robustness** — วัตถุไม่ใช่ผลของสัญกรณ์หรือฟอร์มัลลิสม์ใดเดียว **ไม่ใช่**การยืนยันข้ออ้างที่วัตถุนั้นสนับสนุน

### 9.2 ข้อห้ามการใช้คำ

- **ห้าม**ใช้ *reach* หรือ *robustness* แทน *confirmation* หรือ *support*
- **ห้าม**เขียน "one object, fewer witnesses" โดยไม่เขียนต่อว่า *fewer* เท่าไร และ *reach* เท่าไร — ถ้าเขียนได้แค่ครึ่งแรก การจัดชนิดยังไม่เสร็จ
- ชนิด 2 **ต้อง**ระบุคำว่า provisional ทุกครั้ง เพราะการไม่พบเส้นทางร่วมไม่ใช่การไม่มี

---

### 9.3 ชนิดของราก (new v5.1 — OBS-ZC195.0-02)

reach record ของชนิด 3 ต้องระบุ chain ถึงสัจพจน์ chain ที่ผ่าน exponential
เป็นคนละ chain กับที่ไม่ผ่าน การใช้คำว่า "the root" คำเดียวสำหรับทั้งสอง
ทำให้ reach record ตรวจสอบยากกว่าที่เห็น จึงแยกคำศัพท์:

| ชนิดราก | รูปของราก | ตัวอย่าง | ความหมาย |
|---|---|---|---|
| **rational-layer root** | $d_s - 3$ | เส้นโค้ง selector สามเส้น (THM-ZC191-02) | การพบกันตกลงที่ชั้นตรรกยะ; $2^{d_s}$ เป็นผู้โดยสาร ไม่เข้าเงื่อนไข |
| **exponential-layer root** | $n - 2^{d_s}$ | THM-ZC195.0-02(c,d): $2^{d_s-2} = d_s-1$ | เงื่อนไขต้องการ exponential จริง ไม่ใช่ผู้โดยสาร |

**กฎการใช้:**

- reach record ที่ผ่าน exponential **ต้อง**ระบุว่าเป็น exponential-layer มิใช่เขียนรวมว่า "the root"
- คำศัพท์นี้เป็น**การจำแนก chain** ไม่ใช่ข้ออ้างว่าสองชนิดมีพฤติกรรมต่างกัน การอ้างว่าต่างกันต้อง derive แยก
- ห้ามใช้ความเป็น exponential-layer เป็นเหตุผล promote — มันยังอยู่ใต้ E4 และ PWA-43 ชนิด 3 เหมือนเดิม

---

## 10. ที่ตั้งของหลักฐาน (new v5)

หลัก 1 ยืนยันมาตรฐาน เอกสารที่**สาธิต**มาตรฐานอยู่ที่นี่:

| รายการ | เอกสาร | ขอบเขต |
|---|---|---|
| Audit record ชิ้นแรก | **ZC194** | layer family $\{8,7,6\}$; budget family $\{21,30,36,72\}$; K35 junction |
| Reach record ชิ้นแรก | **REACH-ZC194-01** | ราก $d_s=3$ กับหกโครงสร้างที่รับน้ำหนัก |
| Constants ledger | *ยังไม่มี — Phase 2 ที่เหลือ* | ค่าคงที่ที่เหลือทั้งหมด |
| Correspondence Ledger | *ยังไม่มี — วางแผนไว้* | CRF ↔ standard physics |

### 10.1 tag มาตรฐานห้าตัว

| tag | ความหมาย |
|---|---|
| `PARAMETER-FREE` | โซ่ถึงสัจพจน์ไม่ขาด ไม่รับค่าจากภายนอก |
| `MEASURED-MARKED` | โซ่ไปถึงปริมาณที่วัดมา ส่วนที่เหลือสมบูรณ์ |
| `NEEDS-NULL` | ต้องมี engine-free null ก่อนจะระบุที่มา (PWA-37) |
| `NEEDS-LEVER` | ข้ออ้างเชิง scaling ที่มี lever arm ต่ำกว่าราว 2 decade (PWA-38) |
| `NEEDS-RESEED` | ผลอยู่บน seed family เดียว หรือเก่ากว่า seed protocol ปัจจุบัน (PWA-39) |

### 10.2 สถานะที่รู้แล้ว ณ v5

- **PARAMETER-FREE:** $\{8,7,6\}$, $\{21,30,36,72\}$, ห้าเส้นทางไปหา 6, $\mathcal{G} = \alpha/D_0$ — ทั้งหมดประกาศ R-layer joint ที่ $d_s=3$
- **MEASURED-MARKED:** $\varepsilon_{\rm EIC}$ (จุดเดียวในขอบเขต ZC194)
- **NEEDS-RESEED:** เส้นทาง EIC/SINDy ($I_{\rm eff} = 0.7007$, seed เดียว, 4 หลัก, ไม่มี error bar)
- **ยังไม่ตรวจ:** ค่าคงที่ที่เหลือทั้งหมดในตาราง §7.4 และทุกอย่างใน Parts C–T

---

## 11. บันทึกการสืบทอด (v4 → v5)

**ไม่มีรายการใดของ v4 ถูกลบ** สิ่งที่เปลี่ยนสถานะ:

| รายการ v4 | สถานะใน v5 |
|---|---|
| DEF-RN06 (Receiver test) | **คงเดิม** |
| DEF-RN06 (over-weld ban, ใช้ใน ZC168–193) | **เปลี่ยนชื่อเป็น DEF-RN07** + bridge note §6.1 |
| β = 2.2571 | **ถอน** เป็น transcription error; บันทึกไว้ §7.5 |
| Resolution Layer สามชั้น | **ขยายเป็นสี่ชั้น** §2 |
| §7.4 ไม่มี κ | **เพิ่ม** §7.4 |
| หลัก 1 "ทุกปริมาณสืบถึง δ" | **คงข้อความ + amendment** ว่าเป็น property ไม่ใช่ claim §8 |
| หลัก 3 Failure Stance | **คงข้อความ + frame-doubt rule** §8 |
| ไม่มีคำศัพท์ความบรรจบ | **เพิ่ม §9** |
| ไม่มีที่ตั้งหลักฐาน | **เพิ่ม §10** |

---

*Lexicon Lock v5 — July 2026. Closes Audit Findings 1–3. Adds instrument layer,
κ, convergence vocabulary, evidence locations. β corrected. DEF-RN07 split
ratified with bridge note. v4 preserved.*
