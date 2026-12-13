# คู่มือมาตรฐานการสื่อสารทางวิชาการ
## แนวทางปฏิบัติการใช้โปรโตคอลการเชื่อมโยง (Interface Protocol) และคำศัพท์เทคนิคใน Constrained Reality Framework (CRF)

> **Governance:** CUIP v1.1 · CRF Style Guide v3.2 · Lexicon Lock v4  
> **Gauge:** T-canonical ($d_s = 3$ exact, $n_m = 5$ exact)  
> **Patch note (v4):** คำว่า "ความมั่นคงแบบมีเงื่อนไข / ไร้เงื่อนไข" ถูกแทนที่ด้วย "เสถียรภาพไม่อิสระ / เสถียรภาพอิสระ" ตามมาตรฐาน Lexicon Lock v4

---

## 1. บทนำและความสำคัญของการสื่อสารเชิงกลยุทธ์ในงานวิจัย CRF

ในขอบเขตการวิจัยภายใต้ทฤษฎี Constrained Reality Framework (CRF) การใช้ภาษาที่ถูกต้องแม่นยำไม่ได้เป็นเพียงเรื่องของสุนทรียศาสตร์ทางวรรณกรรม แต่เป็นโครงสร้างพื้นฐานเชิงกลยุทธ์ (Strategic Infrastructure) ที่ทำหน้าที่ป้องกันการตีความผิดเชิงปรัชญา (Ontological misreading)

ตามหลักการ CLM-RN01 เอกสารฉบับนี้ยืนยันจุดยืนเชิงภววิทยาว่า **"CRF เป็นแบบจำลองที่บรรยายความจริง แต่ไม่ได้ประกอบสร้างความจริง"** ความแตกต่างระหว่าง "ความจริง (Reality)" และ "แบบจำลอง (Model)" คือความแตกต่างระหว่างอาณาเขตจริงและแผนที่

วัตถุประสงค์หลักของคู่มือฉบับนี้ ได้แก่:

- การสร้างมาตรฐาน **Lexicon Lock v4**: กำหนดนิยามและศัพท์เทคนิคที่ตายตัวเพื่อสร้างเอกภาพระดับสากล และป้องกัน "การปนเปื้อนทางคำศัพท์ (Lexical contamination)"
- การป้องกันความเข้าใจผิดเรื่องระบบการคำนวณ: ยืนยันว่าเอกภพไม่ได้ดำเนินอยู่บนทรัพยากรภายนอก (Substrate) แต่ดำรงอยู่ด้วยตนเองภายใต้สภาวะ **เสถียรภาพไม่อิสระ (Conditioned Stability — $S_{\rm dep}$)**
- การวางโปรโตคอลการเชื่อมโยง (Interface Protocol — DEF-RN05): สร้างสะพานทางภาษาเชิงวิชาการที่ช่วยให้นักวิจัยในสาขาฟิสิกส์กระแสหลักสามารถเข้าถึงแนวคิด CRF ได้โดยไม่สูญเสียความแม่นยำดั้งเดิม

---

## 2. การจำแนกโครงสร้างข้อมูลตามชั้นความละเอียด (Resolution Layer Framework — DEF-RN02)

เพื่อให้เกิดความถูกต้องในการระบุตัวแปรและป้องกันการสับสนระหว่างชั้นข้อมูล CRF ได้จำแนกชั้นความละเอียดออกเป็น 3 ระดับ:

| ชั้นความละเอียด | นิยาม | ลักษณะเฉพาะ | ต้นทุน $T$ | ตัวอย่างเอนทิตี |
|---|---|---|---|---|
| $R_0$ (Current) | ชั้นข้อมูลพื้นฐาน | เป็นอิสระจากผู้สังเกต | $T(R_0) = 0$ | $\nabla\Pr$, $D_0$, สนามข้อจำกัด |
| $R_1$ (Wave) | ชั้นข้อมูลในรูปคลื่น | รูปแบบการแพร่กระจายของ $D_{\rm KL}$ ก่อนการยุบตัว | $T(R_1) = \varepsilon_0^2\,\Sigma_{\rm inv}\,dt$ | โครงสร้างคลื่น, $F$, $\Psi$, $\Phi$ |
| $R_{\max}$ (Node) | ชั้นข้อมูลที่ตัดสินแล้ว | ผลลัพธ์ตามกฎของ Born | $T(R_{\max}) = \beta \approx 2.2571$ | R-event, สารสนเทศ Shannon |

ตามนิยาม DEF-RN03 นักวิจัยต้องแยกแยะอย่างเด็ดขาดระหว่าง:

1. **น้ำหนักแห่งความจริง (Reality Weight — $W_R$)**: คุณสมบัติของเอนทิตีในชั้น $R_0$ ซึ่งดำรงอยู่และมีอิทธิพลเชิงสาเหตุโดยไม่ต้องมีผู้รับสาร (Receiver)
2. **สารสนเทศแชนนอน (Shannon Information — $I_{\rm Shannon}$)**: คุณสมบัติในชั้น $R_{\max}$ ที่เกิดขึ้นหลัง R-event เพื่อลดความไม่แน่นอนของระบบในทัศนะของผู้สังเกต

---

## 3. มาตรฐานคำศัพท์คงที่ (Lexicon Lock v4)

### 3.1 ตารางคำศัพท์หลัก

| ภาษาไทย (v4) | ภาษาอังกฤษ | บาลี / สัญลักษณ์ |
|---|---|---|
| **เสถียรภาพไม่อิสระ** | Conditioned Stability | sa-sakhra / $S_{\rm dep}$ |
| **เสถียรภาพอิสระ** | Unconditioned Stability | asakhra / $S_{\rm ind}$ |

### 3.2 กฎการใช้งาน (Rules of Use)

- **การสะกดศัพท์บาลี**: ต้องใช้รูปแบบ "sa-sakhra" และ "asakhra" เท่านั้น (ห้ามมีตัวสะกด 'n') เพื่อให้สอดคล้องกับมาตรฐาน Source Context v3
- **การใช้แทนกันได้**: รูปแบบภาษาไทยและภาษาอังกฤษที่กำหนดถือเป็นรูปแบบมาตรฐานที่ใช้แทนกันได้โดยสมบูรณ์
- **การห้ามใช้ศัพท์พ้อง**: ห้ามใช้คำว่า "ความมั่นคงแบบมีเงื่อนไข" หรือ "ความมั่นคงแบบไร้เงื่อนไข" อีกต่อไป — คำเหล่านี้ถูก retire ใน Lexicon Lock v4 ทั้งหมด
- **สัญลักษณ์สถิติ**: ใช้ $S_{\rm dep}$ และ $S_{\rm ind}$ ในเชิงตัวแปรทางฟิสิกส์เพื่อความแม่นยำในการคำนวณ

### 3.3 เหตุผลทางฟิสิกส์ของการเลือกคำ

คำว่า **"เสถียรภาพ"** แทน "ความมั่นคง" สะท้อนลักษณะ dynamical ของระบบ CRF ได้ดีกว่าและเป็นจุดเริ่มต้นของเฟรมเวิร์คจริงๆ กล่าวคือ:

- $S_{\rm dep}$ (**เสถียรภาพไม่อิสระ**): ระบบดำรงสถานะอยู่ได้แต่ต้องอาศัยเงื่อนไขภายนอก — สอดคล้องกับ sa-sakhra ซึ่งหมายถึงสภาวะที่มีปัจจัยปรุงแต่ง ระบบดำรงอยู่ภายใต้ conditional probability และต้องมีปัจจัยค้ำจุน
- $S_{\rm ind}$ (**เสถียรภาพอิสระ**): ระบบดำรงสถานะอยู่ได้โดยอิสระ ไม่ต้องอาศัยเงื่อนไขภายนอก — สอดคล้องกับ asakhra ซึ่งหมายถึงสภาวะที่ปราศจากปัจจัยปรุงแต่ง

คำว่า "ไม่อิสระ" และ "อิสระ" ในภาษาไทยตรงกับลักษณะ dynamical ของ $D_{\rm KL}$ ที่ต้องพึ่ง constraint ($S_{\rm dep}$) หรือไม่ต้องพึ่ง ($S_{\rm ind}$) ได้ชัดเจนกว่า "มีเงื่อนไข / ไร้เงื่อนไข" ซึ่งมีนัยเชิง logical มากกว่า dynamical

---

## 4. โปรโตคอลการเชื่อมโยง (Interface Protocol — DEF-RN05)

ในการสื่อสารผลงานวิจัยสู่แวดวงฟิสิกส์กระแสหลัก นักวิจัยต้องใช้ Interface Protocol เพื่อสร้างความเข้าใจที่ตรงกันโดยไม่ทำให้หลักการของ CRF บิดเบือน

### 4.1 แม่แบบการประกาศ (Declaration Template)

> "เมื่อเอกสารฉบับนี้ใช้คำว่า [คำศัพท์ภายนอก] ในความเกี่ยวเนื่องกับ [แนวคิดใน CRF] เราใช้เพื่อเป็นสื่อกลางในการเชื่อมโยงกับ [วรรณกรรมเฉพาะทางที่อ้างถึง] โดยในเชิงภววิทยาของ CRF คำว่า [คำศัพท์ภายนอก] จะตรงกับ [คำศัพท์ใน CRF] ในชั้นความละเอียด $R_{[N]}$ ซึ่งมีข้อผูกพันทางปรัชญาที่แตกต่างกัน"

### 4.2 ตัวอย่างการประยุกต์ใช้

**การเชื่อมโยงกับ Bekenstein Bound:**
> "ขอบเขตของเบเกนสไตน์ (Bekenstein bound) ใน CRF สอดคล้องกับขอบเขตของความจุในการจำแนก (Resolution Capacity — $D_0$) ซึ่งเป็นคุณสมบัติในชั้น $R_0$ ที่เป็นอิสระจากผู้สังเกต ผ่านความสัมพันธ์ $G = \ln(2)\,c^2/D_0$"

**การเชื่อมโยงกับ Wheeler ('it from bit'):**
> "แนวคิด 'it from bit' ของ Wheeler และการสืบสาวของ CRF จากจุดจำแนกเริ่มต้น ($\delta$) มีโครงสร้างที่คล้ายคลึงกัน แต่มีความแตกต่างในเชิงภววิทยา: ใน Wheeler บิตต้องการผู้สังเกต แต่ใน CRF $\delta$ ทำหน้าที่เป็นหน่วยพื้นฐานของความจริง (Primitive of reality) ที่มีอยู่ก่อนผู้สังเกต"

---

## 5. การแก้ไขข้อผิดพลาดทางคำศัพท์ในบริบทแรงโน้มถ่วง

นักวิจัยต้องหลีกเลี่ยงการใช้คำว่า "สารสนเทศ (Information)" ในชั้นข้อมูล $R_0$ ซึ่งเป็นชั้นที่เป็นอิสระจากผู้สังเกต

| ปรากฏการณ์ทางฟิสิกส์ | คำที่ต้องหลีกเลี่ยง | คำที่ต้องใช้แทน |
|---|---|---|
| Spacetime curvature | สารสนเทศเชิงเรขาคณิต | เรขาคณิตแห่งข้อจำกัด (Constraint geometry) |
| $D_{\rm KL}$ near horizon | ระยะห่างสารสนเทศ | ระยะห่างแห่งการจำแนก (Resolution distance) |
| $D_0$ of vacuum | ขนาดสารสนเทศของสุญญากาศ | ความจุในการจำแนกของสุญญากาศ (Resolution capacity) |
| Gravity / Dark energy | เรขาคณิตสารสนเทศ | เรขาคณิตแห่งการจำแนก (Resolution geometry) |

**เหตุผล (Many-to-one Mapping):** แผนผังความสัมพันธ์จาก $R_{\max}$ กลับไปยัง C-field เป็น Many-to-one mapping (Born rule non-injectivity) กล่าวคือ การตั้งค่า C-field ที่แตกต่างกันสามารถให้ผลลัพธ์สารสนเทศที่เหมือนกันได้ ดังนั้น "สารสนเทศ" เพียงอย่างเดียวจึงไม่สามารถคำนวณย้อนกลับเพื่อสร้าง $W_R$ ได้อย่างสมบูรณ์

---

## 6. แบบทดสอบความเป็นอิสระจากผู้รับข้อมูล (Receiver-Independence Test — DEF-RN06)

**คำถามทดสอบ:** "ปริมาณนี้ยังคงถูกกำหนดค่า (Well-defined) ได้หรือไม่ หากไม่มี R-event ใดๆ เกิดขึ้นในขอบเขตนั้น?"

| คำตอบ | ประเภทชั้น | คำศัพท์ที่ต้องใช้ |
|---|---|---|
| **ใช่** | $R_0$ — เช่น $D_{\rm KL}$, $D_0$, C-field geometry | "Resolution" หรือ "Constraint" เท่านั้น |
| **ไม่** | $R_{\max}$ — เช่น Shannon entropy, Hawking radiation | ใช้คำว่า "Information" ได้ |

---

## 7. โครงสร้างแก่น CRF สำหรับการอ้างอิง

### 7.1 Primitive — $\delta$ (Distinction)

$$\delta : s_i \neq s_j \quad \forall\, i \neq j \in P$$

$\delta$ ไม่ถูก prove ว่ามีอยู่ — มันถูก **declare** เป็น sole undefined term ของ CRF

### 7.2 สมการหัวใจ (Core Equation)

$$\boxed{\theta = 1 - e^{-D_{\rm KL}/D_0}}$$

Resolution event เกิดขึ้นเมื่อ KL divergence สะสมถึง threshold ที่กำหนดโดย $D_0$

### 7.3 Key Identity และ Cascade

$$\boxed{3d_s = 2^{d_s} + 1}$$

สมการนี้มี solution เดียวในจำนวนเต็มบวก: $d_s = 3$ ซึ่ง cascade ไปสู่:

$$d_s = 3 \;\longrightarrow\; n = 8,\; n_m = 5 \;\longrightarrow\; |\mathbb{Z}_{15}| = 15 \;\longrightarrow\; \varphi(15) = 8 = n$$

$$\cos^2\theta_W = \frac{\ln 8}{\ln 15} \approx 0.7679 \;(\text{LARGE}), \qquad \sin^2\theta_W = 1 - \frac{\ln 8}{\ln 15} \approx 0.23213 \;(\text{SMALL}, \;\text{gap }0.39\%\text{ vs PDG }0.23122)$$

$$\Gamma_{\rm CRF} = \frac{\mathcal{G}}{d_s} - \sin^2\theta_W = 0.013664 \;\longrightarrow\; \alpha_{\rm EM}^{R_0} = \frac{8}{15}\,\Gamma_{\rm CRF} = 0.007288$$

> **Convention Bridge Note (PM-ZC34-01 lock).** ใน pre-PM-ZC34 documents (เช่น ZC20, ZC31, Part E) ปริมาณที่ปัจจุบันเรียกว่า $\cos^2\theta_W$ ($=\ln8/\ln15\approx0.7679$) เคยถูกแทนด้วย label $\sin^2\theta_W$ — **ค่าตัวเลขไม่เปลี่ยน เปลี่ยนแค่ชื่อ.** PM-ZC34-01 ล็อกอนุสัญญาให้ตรงฟิสิกส์: $\sin^2\theta_W$ = SMALL ($\approx0.23213$), $\cos^2\theta_W$ = LARGE ($\approx0.7679$). สมการ legacy ที่เขียน "$+\sin^2\theta_W$" ต้องอ่านเป็น "$+\cos^2\theta_W$" ภายใต้ locked convention. ผู้ทำ backward derivation ต้องคำนึงถึง transition นี้เมื่อเทียบ legacy กับ post-PM-ZC34 documents. (อ้างอิง: CRF-GP-2026-002.)

### 7.4 ค่าคงที่หลัก (Canonical Constants — T-canonical)

| สัญลักษณ์ | ค่า | นิยาม |
|---|---|---|
| $D_0$ | $\approx 0.9400$ | $n(1-e^{-1/n})$ — Resolution capacity |
| $\mathcal{G}$ | $\approx 0.7374$ | $\ln 2 / D_0$ — Universal coupling |
| $\varepsilon_0$ | $\approx 0.00755$ | Instability floor (TLS) |
| $K^*$ | $\approx 0.1170$ | $1 - e^{-1/n}$ — Per-mode capacity |
| $\beta$ | $\approx 2.2571$ | $T(R_{\max})$ — Resolution cost |

---

## 8. หลักการใช้งานเมื่อเขียน Paper (5 หลัก)

**หลัก 1 — Zero Free Parameters**
ทุก quantity ใน CRF ต้อง traceable กลับไปถึง $\delta$ ผ่าน chain

**หลัก 2 — Claim Level ต้องตรงกับ Proof Level**

| สถานะ | ความหมาย | Box ที่ใช้ |
|---|---|---|
| Theorem | proved formally จาก axioms | `formalbox` |
| Near-formal | derivation ถูกแต่มี interpretive step | `formalbox` + Dirac declaration |
| Finding | numerical/empirical pattern | `derivedbox` |
| Conjecture | plausible แต่ยังไม่ proved | `derivedbox` |
| Gap | open problem | `openqbox` |

**หลัก 3 — Failure Stance**
เมื่อ conjecture ถูก falsify: register เป็น `PM-[code]` preserve ไว้เป็น scar tissue อย่างภูมิใจ

**หลัก 4 — Atomic Naming**
ทุก formal object ต้องมี ID: `DEF/CONJ/OBS/FIND/GAP/PM/THM/LEM/COR` + task code + sequential number เช่น `THM-ZC20-01`, `GAP-ZC28-01`

**หลัก 5 — Two-Document Rule**
- **Formal Task Paper** (`.tex`): เฉพาะ CRF content — ห้าม Shadow Council
- **Council Session Story**: narrative + debate process (แยกออกมา)

---

## 9. รายการตรวจสอบสุดท้าย (Final Checklist — v4)

- [ ] ใช้ **"เสถียรภาพไม่อิสระ"** ($S_{\rm dep}$) แทน "ความมั่นคงแบบมีเงื่อนไข" ทั้งหมดหรือยัง?
- [ ] ใช้ **"เสถียรภาพอิสระ"** ($S_{\rm ind}$) แทน "ความมั่นคงแบบไร้เงื่อนไข" ทั้งหมดหรือยัง?
- [ ] ใช้การสะกด "sa-sakhra" และ "asakhra" ถูกต้องตาม Lexicon Lock v4 หรือไม่?
- [ ] ปริมาณในชั้น $R_0$ ทั้งหมดเปลี่ยนจาก "Information" เป็น "Resolution" หรือยัง?
- [ ] ระบุสถาปัตยกรรมชั้นความละเอียดด้วยค่า $\beta \approx 2.2571$ และ $\varepsilon_0 = 0.00755$ หรือไม่?
- [ ] ใช้ Interface Protocol (DEF-RN05) เมื่ออ้างถึงวรรณกรรมฟิสิกส์ภายนอกหรือไม่?
- [ ] ผ่านการทดสอบ Receiver-Independence Test (DEF-RN06) สำหรับตัวแปรใหม่แล้วหรือยัง?
- [ ] ตรวจสอบว่าไม่มี Shadow Council content ใน formal paper (`.tex`) หรือไม่?

---

*Governance Note: This document follows CUIP v1.1 and CRF Style Guide v3.5.*  
*Lexicon Lock: v4.1 (May 2026). Supersedes Lexicon Lock v4.0 (§7.3 only).*  
*v4.0 key change: $S_{\rm dep}$ = เสถียรภาพไม่อิสระ; $S_{\rm ind}$ = เสถียรภาพอิสระ.*  
*v4.1 key change: §7.3 electroweak cascade re-expressed under PM-ZC34-01 locked convention ($\sin^2\theta_W = 1-\ln8/\ln15$, SMALL); Convention Bridge Note added. Fixes hybrid that yielded unphysical negative $\alpha_{\rm EM}$. No integrated source content modified. Ref: CRF-GP-2026-002.*
