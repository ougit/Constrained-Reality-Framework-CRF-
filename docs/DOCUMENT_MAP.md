# CRF — แผนที่เอกสาร (Document Map)

เอกสารนี้จัดระเบียบไฟล์ทั้งหมดใน repo ตามชุดงาน (series), สถานะ และไฟล์ซ้ำ
**ข้อจำกัด:** การจัดนี้อิงจาก *ชื่อไฟล์* (ตัวเลขเวอร์ชัน) และ *checksum (MD5)* เท่านั้น
ยังไม่ได้เปิดอ่านเนื้อหาทฤษฎีทีละฉบับ ดังนั้นคำว่า "ฉบับล่าสุด" หมายถึง
เวอร์ชันสูงสุดในชื่อไฟล์ของชุดนั้น ซึ่งต้องยืนยันด้วยการอ่านในขั้นตอนถัดไป

## สถานะที่ใช้

| สถานะ | ความหมาย |
|---|---|
| **ล่าสุด (ตามชื่อ)** | เวอร์ชันสูงสุดในชุดงานเดียวกัน ตามชื่อไฟล์ |
| **เก่า / แทนที่แล้ว** | มีเวอร์ชันสูงกว่าในชุดเดียวกัน |
| **ซ้ำ** | เนื้อหาไบต์ตรงกับไฟล์อื่น (checksum เหมือนกัน) |
| **ไม่ระบุ** | ไม่มีตัวเลขเวอร์ชันหรือชื่อบอกลำดับ |

---

## 1. ไฟล์รวม / สถานะปัจจุบัน

| ไฟล์ | ที่อยู่ | สถานะ | หมายเหตุ |
|---|---|---|---|
| `CRF_Complete_v17_17` (Index + Parts A–M) | `complete-edition/` | **ล่าสุด (ตามชื่อ)** | ชุดที่ใหม่ที่สุดของ Complete Edition (v17.17) |
| `CRF_Complete_v9.pdf` | `Update data/` | เก่า | |
| `CRF_Complete_v8.pdf` | root | เก่า | README ยังแนะนำให้เริ่มจากไฟล์นี้ (ดูหัวข้อปัญหา) |
| `CRF_State_Summary_v20.pdf` | `Update data 2/` | **ล่าสุด (ตามชื่อ)** | State Summary สูงสุดที่พบ (v1–v20) |
| `CRF_Synthesis_Final_v16.pdf` / `CRF_Synthesis_Final.pdf` | `Update data 2/` | ไม่ระบุ / เก่า | ควรตรวจว่าสองฉบับต่างกันอย่างไร |
| `CRF_Master_v2_1.pdf`, `CRF_Master_Synthesis_v2.pdf` | `Update data/` | เก่า | ชุด Master รุ่นก่อน |
| `CRF_GrandSynthesis.pdf`, `CRF_SessionSynthesis.pdf`, `CRF_FinalSession.pdf` | `Update data 2/` | ไม่ระบุ | ชุดสรุปปลายทาง ยังไม่ทราบว่าเป็นฉบับล่าสุดหรือไม่ |

## 2. ชุดบทความหลัก (Paper)

| ชุด | ฉบับ | ที่อยู่ | สถานะ |
|---|---|---|---|
| Paper | v1, v2, v3 (`.pdf` + `.tex`) | root | v1, v2 เก่า; **v3 เป็นฉบับ `.tex` เดียวที่แก้ได้ในราก** |
| Paper | v4 (`.pdf` + `.tex`) | `Update data/` | README ระบุว่าเป็น "start here" แต่ไฟล์อยู่ในโฟลเดอร์ย่อย (ดูปัญหา) |
| Paper | v5 | `Update data/` | เก่ากว่า v6, v7 |
| Paper | v6 | `Update data 2/` | เก่า |
| Paper | v7 (2) | `Update data 2/` | **ล่าสุด (ตามชื่อ)** — ชื่อมี "(2)" ตรวจว่าเป็นสำเนาหรือไม่ |
| Part 1 / Part 2 / Part 3 | `CRF_Part1_updated`, `CRF_Part2_v4`, `CRF_Part3_v7` | root | ชุดแยกส่วน ยังไม่รู้ความสัมพันธ์กับ Paper v4–v7 |
| Detector Paper | `CRF_DetectorPaper.pdf` | root และ `Update data/` | **ซ้ำ** (checksum เดียวกัน) |
| P0 Paper + One-pager | `CRF_P0/` | `CRF_P0/` | ฉบับที่เกี่ยวกับการทดลอง P0 โดยตรง |

## 3. บันทึกการพัฒนา (Session logs)

| ไฟล์ | ที่อยู่ | สถานะ |
|---|---|---|
| `CRF_Session4` ถึง `CRF_Session11` | root (ทั้งหมด) และ Session4, Session5 ซ้ำกับ `Update data/` | Session11 ล่าสุด |
| `CRF_Session_Record.pdf`, `CRF_21_SessionRecord.pdf` | `Update data 2/` | ไม่ระบุ |

README ระบุหัวข้อของแต่ละ Session ไว้ครบ (Session 4–11) จึงใช้เป็นดัชนีของชุดนี้ได้

## 4. ชุดตัวเลข / การทดลอง

| ชุดงาน | ไฟล์ตัวอย่าง | สถานะ |
|---|---|---|
| Experiments A/B/C | `CRF_ExpA_Paper`, `CRF_ExpB_Paper`, `CRF_ExpB_v2_Paper`, `CRF_ExpC_Paper` + ผล `.png` | B มี v2 → B v2 ล่าสุด; A และ C ไม่มีรุ่นต่อ |
| P0H (Hypothesis) | `CRF_P0H_3Subjects`, `CRF_P0H_DoublePeak`, `CRF_P0H_InvertedU` | ไม่ระบุ |
| Hybrid simulator (โค้ด `.py`) | `CRF_Hybrid_V16` … `V20_5` | **V20_5 ล่าสุด** (อยู่ใน `Update data 2/`) |
| Simulator เอกสาร | `CRF_Simulator_Spec`, `CRF_Simulator_Report`, `CRF_Simulator_Canonical` | `Update data/` |
| ผลลัพธ์ V16–V20 (`.png`) | `CRF_V16`…`CRF_V20_5_test` | ตรงกับเวอร์ชันของโค้ด |
| Stability Declaration | `v4` (root), `v5` (`Update data/`) | **v5 ล่าสุด** |
| State / Session images | `NotebookLM Mind Map CRF.png` | ไม่ระบุ |

## 5. ชุดหัวข้อเชิงทฤษฎี (ชื่อมีเวอร์ชันหรือหลายฉบับ)

| ชุด | ฉบับที่พบ | สถานะ |
|---|---|---|
| Fluctuation Law | (1), base, `_kappa`, `v2`, `v3`, `v3_final` | **`v3_final` ล่าสุด** — ฉบับ "(1)" และฉบับไม่มีเลขอาจซ้ำ |
| GeomLock | base, `v2`, `v3`, `v4` | **v4 ล่าสุด** |
| NodeLifecycle | base, `v2`, `v3` | **v3 ล่าสุด** (ฉบับ base และ v2 ซ้ำกับ `Update data/`) |
| ThetaTower | base, `v2` | **v2 ล่าสุด** (ฉบับ base ซ้ำกับ v2) |
| ThreePhase | base, `v2` | **v2 ล่าสุด** (ซ้ำ) |
| Clifford | base, (2), (3), `_3`, `_Paper2` | `CRF_Clifford_3` และ `Clifford_Paper2` ต้องตรวจว่าชุดไหนเป็นฉบับล่าสุด |
| Beta | Derivation, Proof, Closure, Status_Final, Chain_Final, `BetaGamma (4)` | ชุดที่ชัดสุด: **`CRF_Beta_Status_Final`** (ตรวจว่าครอบคลุม `Chain_Final` หรือไม่) |
| Matter Split | base, `(3)` | ซ้ำกัน (checksum เดียว) |
| System Complete | base, `(2)` | ซ้ำกัน |
| State Summary | v2–v20 | v20 ล่าสุด (ดูหัวข้อ 1) |
| Wave | `Wave`, `WaveDeriv_v2`, `WaveDerivation`, `Wave_Paper` | ไม่ระบุ — มีหลายชื่อที่คล้ายกันมาก |
| Form Structure | base, `(3)` | ไม่ระบุ |
| Contraction | `Contraction.2` | ไม่ระบุ |
| Tavg | `Tavg_Derivation`, `Tavg_v2` | `v2` ล่าสุด |
| Resolution / Spectral / Walsh | `Resolution_Scale`, `SpectralBridge`, `SpectralModes`, `WalshStructure` | ไม่ระบุ |
| Gravitational Constant | root และ `Update data/` | **ซ้ำ** |
| Kerr / Schwarzschild | `CRF_Kerr`, `CRF_Schwarzschild_v2` (root และ `Update data/`) | v2 ล่าสุดของ Schwarzschild |
| Theta Tower / Θ | `CRF_ThetaTower` | ดูหัวข้อ ThetaTower ข้างบน |
| 21-series (CRF_21_*) | ประมาณ 25 ไฟล์ เช่น `_Final`, `_Final_v2`, `_Closed`, `_Full`, `_ScanFinal` | ซับซ้อนที่สุด — มี `Final` และ `Final_v2` ต้องตรวจก่อน |
| K-series (K7…K38) | `CRF_K7_GapLocation`, `CRF_K11K12K14`, `CRF_K20K24`, `CRF_K25_Structure`, `CRF_K27K28_Final`, `CRF_K35`, `CRF_K35K38`, `CRF_KStar_*`, `CRF_MasterSystem_K17K19` | ไม่มี index; ช่วงเลขกับไฟล์ไม่ตรงกันเสมอ — ต้องตรวจก่อนจัดลำดับ |
| Closures | `CRF_Closures_v12`, `CRF_GoldenClosure`, `CRF_GoldenPartition`, `CRF_BetaClosure` | ไม่ระบุ |
| Formal Proofs | `CRF_FormalProofs_v14`, `CRF_Formal_Proof_gamma_hbar` (root) | ไม่ระบุ |
| Other singletons | `CRF_Identity`, `CRF_Nirvana`, `CRF_Track_A`, `CRF_Trajectory`, `CRF_Synchronicity`, `CRF_Emergence`, `CRF_HDynamics`, `CRF_NewtonLimit`, `CRF_SO3_Proof`, `CRF_3D_SO3`, `CRF_FixedPoint`, `CRF_FourFixedPoints`, `CRF_Isotropic8D`, `CRF_KCoupling`, `CRF_UniversalCoupling`, `CRF_PhiESystem`, `CRF_MatterSplit`, `CRF_MindLayer_Bridge`, `CRF_EIC_Bridge`, `CRF_CWRC_Bridge`, `CRF_CWRC_IDV`, `CRF_Paper_IDV`, `CRF_UF_Addendum`, `CRF_UF_Bridge`, `CRF_GtRate`, `CRF_dsMeasure`, `CRF_eps0_Analysis`, `CRF_DeepStructure`, `CRF_PatternMining`, `CRF_ThreePaths`, `CRF_ThreeGraph`, `CRF_WhereIs3D` (+ `_K35`), `CRF_SpatialCorr`, `CRF_C_r_Continuum`, `CRF_Cr_*` (.png), `CRF_Wave_Paper`, `CRF_VarLambda_verify.png` | ไม่มีชุดต่อ — ระบุเป็นเอกสารเดี่ยว |

## 6. ไฟล์ซ้ำ (byte-identical)

| ไฟล์ A | ไฟล์ B | แนะนำ |
|---|---|---|
| `CRF_GravitationalConstant.pdf` (root) | `Update data/CRF_GravitationalConstant.pdf` | เก็บไว้ที่เดียว |
| `CRF_Position.pdf` (root) | `Update data/CRF_Position.pdf` | เก็บไว้ที่เดียว |
| `CRF_UF_Bridge.pdf` (root) | `Update data/CRF_UF_Bridge.pdf` | เก็บไว้ที่เดียว |
| `CRF_Phase3.pdf` (root) | `Update data/CRF_Phase3.pdf` | เก็บไว้ที่เดียว |
| `CRF_Session4.pdf`, `CRF_Session5.pdf` (root) | `Update data/` | เก็บไว้ที่เดียว |
| `CRF_Schwarzschild_v2.pdf` (root) | `Update data/CRF_Schwarzschild_v2.pdf` | เก็บไว้ที่เดียว |
| `CRF_Narrative.pdf` (root) | `Update data/CRF_Narrative.pdf` | เก็บไว้ที่เดียว |
| `CRF_Narrative.pdf` (`CRF_BlackHole/`) | `Update data/CRF_Narrative 2.pdf` | เก็บไว้ที่เดียว |
| `CRF_DetectorPaper.pdf` (root) | `Update data/CRF_DetectorPaper.pdf` | เก็บไว้ที่เดียว |
| `CRF_Beta_Derivation.pdf` | `Update data/CRF_Beta_Derivation.pdf` | เก็บไว้ที่เดียว |
| `CRF_NodeLifecycle.pdf`, `_v2.pdf` | `Update data/` | เก็บไว้ที่เดียว |
| `CRF_State_Summary v2.pdf` | `Update data/` | เก็บไว้ที่เดียว |
| `CRF_MatterSplit.pdf` / `(3).pdf` | `Update data 2/` | เก็บไว้ที่เดียว |
| `CRF_ThetaTower.pdf` / `v2.pdf` | `Update data 2/` | ฉบับ base ซ้ำกับ v2 |
| `CRF_ThreePhase.pdf` / `v2.pdf` | `Update data 2/` | ฉบับ base ซ้ำกับ v2 |
| `CRF_System_Complete.pdf` / `(2).pdf` | `Update data 2/` | เก็บไว้ที่เดียว |
| `CRF_Hybrid_V20`, `_V20_2`, `_V20_3` (.py) | `Update data/` และ `Update data 2/` | เก็บไว้ที่เดียว |
| `CRF_V20_results.png`, `CRF_V20_2_results.png` | สองโฟลเดอร์ | เก็บไว้ที่เดียว |
| `copilot_image_*.jpeg` (4 ไฟล์) | สองโฟลเดอร์ | เก็บไว้ที่เดียว |
| `README.md` (ใน `CRF_BlackHole/`, `CRF_P0/`, `Update data/`, `Update data 2/`) และ `complete-edition/Complete-edition.md` | ว่างเปล่า (ไฟล์ละ 1 ไบต์) | ตรวจก่อนลบ — ดูหัวข้อปัญหา |

**พบ 28 กลุ่มไฟล์ซ้ำ** (นับจาก MD5 ของไฟล์ที่ track ไว้ทั้งหมด)

## 7. ปัญหาที่พบระหว่างจัดระเบียบ

1. **README ชี้ไฟล์ผิดตำแหน่ง** — ระบุ `CRF_Paper_v4.pdf` เป็น "start here" แต่ไฟล์นี้อยู่ใน `Update data/`, ไม่ใช่ราก
2. **ชื่อไฟล์ใน README ไม่ตรง** — เขียน `CRFCompletev8.pdf` แต่ไฟล์จริงคือ `CRF_Complete_v8.pdf`
3. **ฉบับแนะนำล้าสมัย** — README แนะนำ `CRF_Complete_v8` แต่มี Complete Edition ถึง v17.17 แล้ว
4. **Index ยังเป็นแม่แบบ** — `docs/INDEX.md` ยังมีข้อความ placeholder ("Title of Core Paper 1")
5. **README ย่อยว่าง** — `CRF_P0/README.md`, `CRF_BlackHole/README.md`, `Update data/README.md`, `Update data 2/README.md` และ `complete-edition/Complete-edition.md` ว่างเปล่า
6. **Governance files ไม่ได้อยู่ใน repo** — handoff note อ้างถึง `CRF_Governance_Manifest_v1.md`, `CRF_Reference_LexiconLock_v4.md`, `CRF_PWA_Scattered_Knowledge_Note.md` และ `CRF_Style_Guide_v3_6.md` ซึ่งไม่พบในไฟล์ที่ track ไว้ ถ้าไฟล์เหล่านี้ยังมีอยู่ที่อื่น ควรนำเข้า repo
7. **มีสองระบบเอกสารคู่ขนาน** — `complete-edition/` มี `.tex` ที่แก้ได้ (Part A–M) แต่ชุดทฤษฎีที่เหลือมีแค่ PDF จึงตรวจย้อนกลับหาต้นฉบับไม่ได้
8. **เวอร์ชันซ้อน** — เช่น Synthesis_Final vs Synthesis_Final_v16, 21_Final vs 21_Final_v2, Fluctuation_Law (1) กับฉบับไม่มีเลข

## 8. ขั้นตอนถัดไปที่แนะนำ (ยังไม่ได้ทำ)

1. ยืนยันฉบับล่าสุดของชุดหลัก (Complete, Paper, State Summary, Hybrid) โดยเปิดอ่านหัวกระดาษหรือ `.tex`
2. ลบหรือรวมไฟล์ซ้ำ (หัวข้อ 6) หลังได้รับการยืนยันจากเจ้าของ เพราะเป็นการลบ
3. แก้ README ให้ชี้ไฟล์ที่ถูกต้องและชื่อที่ตรง (ปัญหา 1–3)
4. เติม `docs/INDEX.md` ให้เป็นดัชนีจริง
5. ตรวจว่า governance files ที่ handoff อ้างอิงอยู่ที่ไหน

---

## 9. ผลการยืนยันฉบับล่าสุด (ตรวจจากเนื้อหา PDF)

หลักการแยก 3 ประเภท:
- **ไฟล์ซ้ำ** = checksum ตรงกันทุกไบต์
- **ไฟล์ต่อเนื่อง** = ชุดเดียวกัน เนื้อหาต่อยอดกัน (ฉบับหลังมีเนื้อหาครอบคลุมฉบับก่อน หรือระบุว่าแทนที่)
- **ชื่อซ้ำแต่คนละเรื่อง** = ชื่อคล้ายกันหรือมี `(n)` แต่เนื้อหาต่างกัน ไม่ใช่สำเนา

### 9.1 ชุดที่ยืนยันแล้วว่าต่อเนื่อง

| ชุด | ลำดับ | ฉบับล่าสุดที่ยืนยัน | หลักฐาน |
|---|---|---|---|
| **Paper** | v1 → v2 → v3 → v4 → v5 → v6 → v7 (2) | **Paper v7 (2)** (`Update data 2/`) | v7 ระบุว่าเป็น companion ของ v1–v6; ไม่มี v7 อื่น |
| **State Summary** | v2 → v3 → v4 → v4 (Final) → v5 → … → v20 | **v20** (`Update data 2/`) | แต่ละฉบับอ้างฉบับก่อนหน้า; v20 "Starting from v19" |
| **Complete Edition (สาย Parts I–III)** | v8 → v9 | **v9** (`Update data/`) | v9 มีคำเพิ่ม 100 คำ ไม่มีคำหายไป; วันที่ 12 มี.ค. หลัง v8 (11 มี.ค.) |
| **Complete Edition (สาย v17)** | v17.15 → v17.16 (Parts) → v17.17 | **v17.17** (`complete-edition/`) | Index v17_17 + Part M; เป็นสายแยกจาก v9 และใหม่กว่า |
| **Stability Declaration** | v4 → v5 | **v5** (`Update data/`) | v5 มีคำเพิ่ม 157 คำ ไม่มีคำหายไป |

หมายเหตุสำหรับ Paper: v3 ใช้ชื่อใหม่จาก v1–v2 ("Constrained Stability…" → "Deriving Quantum Measurement…") จึงถือว่าต่อเนื่องกัน

### 9.2 ชุด Fluctuation Law (มีคำระบุการแทนที่ชัด)

| ฉบับ | เนื้อหา | สถานะ |
|---|---|---|
| base | ฉบับแรก | แทนที่แล้ว |
| `(1)` | ค่า κ = 0.15 เฉพาะจุด | **ไม่ใช่สำเนา** เป็นรุ่นย่อย ถูกแทนที่แล้ว |
| `_v2` | แก้ label | แทนที่แล้ว (ระบุว่าอัปเดต v1) |
| `_v3` | "Supersedes v1 and v2" | แทนที่แล้ว |
| **`_v3_final`** | "Supersedes v1 and v2" + "Canonical definition fixed" | **ล่าสุด** |

หมายเหตุ: `_kappa` เป็นรุ่นแยกที่เน้นการพึ่งพา κ ไม่ใช่ลำดับเดียวกับ v1–v3

### 9.3 ชื่อซ้ำแต่คนละเรื่อง (ไม่ใช่สำเนา ไม่ควรลบ)

| ชุด | ไฟล์ | หมายเหตุ |
|---|---|---|
| **Clifford** | base, `(2)`, `(3)`, `_3`, `_Paper2`, `Paper_Clifford` | **ไม่ใช่สายเดียว** เป็นหลายเอกสารจากหลาย session คนละมุม: `_3` อ้างอิง "Clifford (v1 v2)", `(2)` อ้างอิง Paper v7, `Paper_Clifford` อ้างอิง Paper v7 ยังไม่สามารถระบุฉบับเดียวเป็น "ล่าสุด" จากชื่ออย่างเดียว |
| **Form Structure** | base, `(3)` | โฟกัสต่างกัน: base = ds=3 + Hodge duality; `(3)` = K35 consistency theorem ไม่มีการระบุว่าแทนที่ |
| **Beta** | Derivation, BetaProof, Chain_Final, Status_Final | `Status_Final` มีขอบเขตกว้างกว่า (gap 41% → 16%); `Chain_Final` เป็นส่วนย่อยที่ระบุ gap ที่ Hafter |
| **BetaGamma (4)** | เดี่ยว | เป็นอีกหัวข้อ (exchange rate identity ทำร่วมกับ Paper v6 และ ThreePhase v2) ไม่ใช่ส่วนของสาย Beta |
| **State Summary v19 (2)** | เดี่ยว | ไม่มี v19 อื่น — `(2)` เป็นแค่ชื่อไฟล์ ถือเป็น v19 |

### 9.4 ปัญหาที่พบระหว่างยืนยัน
- **Complete Edition Part A** แสดงหัวกระดาษว่า "v17.1" แต่ชื่อไฟล์เป็น v17_16 (หัวกระดาษอาจค้างเก่า)
- **Complete v8 กับ v9** ใช้หน้าปกเดียวกันแต่หมายเลขหน้าในสารบัญต่างกัน (v9 ใช้ 4 แทน 2 ที่หัวข้อ Introduction) จึงเป็นการแก้ไขจริง

---

## 10. การดำเนินการที่ทำแล้ว

- ลบไฟล์ซ้ำ byte-identical 27 ไฟล์ โดยเก็บฉบับที่อยู่ที่รากก่อน และฉบับใน `Update data 2/` ก่อน `Update data/` ตามกฎ: root > `Update data 2/` > `Update data/`; ชื่อที่ถูกต้องก่อนชื่อที่มี `(n)` หรือ base ที่มี v2 ที่ซ้ำ
- เขียน README ใหม่ แทนรูปแบบเดิมที่ซ้ำกัน 4 รอบ และแก้ path/ชื่อไฟล์ที่ไม่ตรง
- `docs/INDEX.md` เปลี่ยนจากแม่แบบเป็นดัชนีชี้ไปยัง README, DOCUMENT_MAP และ CITATION.cff
- ยังไม่ได้ลบ: ไฟล์ README ว่าง 1 ไบต์ จำนวน 5 ไฟล์ (`CRF_BlackHole/`, `CRF_P0/`, `Update data/`, `Update data 2/`, `complete-edition/Complete-edition.md`) ซึ่งเป็น checksum เดียวกัน รอการตัดสินใจ
