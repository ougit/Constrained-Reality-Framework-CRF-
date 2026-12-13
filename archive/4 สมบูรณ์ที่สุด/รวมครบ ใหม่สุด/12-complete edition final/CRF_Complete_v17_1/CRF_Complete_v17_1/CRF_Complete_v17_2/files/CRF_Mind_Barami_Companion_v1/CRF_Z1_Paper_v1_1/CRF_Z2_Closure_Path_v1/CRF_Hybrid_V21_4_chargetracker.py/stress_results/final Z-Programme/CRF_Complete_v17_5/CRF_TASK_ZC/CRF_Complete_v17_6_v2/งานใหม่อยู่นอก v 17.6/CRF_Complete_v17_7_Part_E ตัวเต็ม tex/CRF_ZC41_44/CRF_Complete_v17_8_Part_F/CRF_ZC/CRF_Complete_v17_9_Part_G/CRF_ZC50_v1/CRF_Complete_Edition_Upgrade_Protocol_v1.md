# CRF Complete Edition — Upgrade Protocol v1.0

**Purpose:** มาตรฐานสำหรับการ integrate Part ใหม่เข้า CRF Complete Edition ทุกครั้ง
**Governance:** CUIP v1.1 · Style Guide v3.2 · Gauge Fix Rule v1.0
**Scope:** ใช้กับทุก Part upgrade (Part F v17.8, Part G v17.9, และทุก version ถัดไป)

---

## SECTION A — Upgrade Identity (กรอกทุกครั้ง)

| Field | Value |
|---|---|
| **New Part Letter** | `[e.g. F]` |
| **New Version** | `[e.g. v17.8]` |
| **Previous Part** | `[e.g. Part E v17.7]` |
| **New Part file** | `CRF_Complete_v[VERSION]_Part_[LETTER].tex` |
| **Part number range** | `[e.g. Parts XXXI–XXXIV]` |
| **Part counter offset** | `\setcounter{part}{[N]}` (ต่อจาก Part เดิม) |
| **Reason for new session (if applicable)** | `[e.g. context limit, new cluster]` |
| **Decisions already locked** | ดู Section B |

---

## SECTION B — Locked Decisions (อย่า re-debate)

บันทึกการตัดสินใจที่ Ougit ยืนยันแล้ว — session ใหม่ต้องเริ่มงานเลย

| # | คำถาม | คำตอบ | หมายเหตุ |
|---|---|---|---|
| Q1 | โครงสร้าง Part ใหม่ | `[ระบุ]` | |
| Q2 | Structural pattern ที่ใช้ | `[ระบุ reference เช่น Part XVII Z3/Z4]` | |
| Q3 | Special upgrade pattern | `[ระบุ เช่น PM-ZC21-01 5-component]` | |
| Q4 | ปัญหาที่แก้แล้ว | `[ระบุ]` | |
| ... | ... | ... | |

---

## SECTION C — Incoming Documents (กรอกทุกครั้ง)

### C1. Current state of /mnt/project/

| Part | Version | Lines | Pages | Status |
|---|---|---|---|---|
| Part A | `[v]` | `[N]` | `[N]` | patched / stable |
| Part B | `[v]` | `[N]` | `[N]` | patched / stable |
| Part C | `[v]` | `[N]` | `[N]` | patched / stable |
| Part D | `[v]` | `[N]` | `[N]` | patched / stable |
| Part E | `[v]` | `[N]` | `[N]` | patched / stable |
| ... | | | | |
| Index | `[v]` | `[N]` | `[N]` | current |

### C2. New documents to integrate

| ไฟล์ | Lines | ประเภท | กลุ่ม |
|---|---|---|---|
| `[filename.tex]` | `[N]` | `[Physics / Mind / Foundation / ...]` | `[Part XX]` |
| `[filename.tex]` | `[N]` | | |
| ... | | | |

---

## SECTION D — Pre-Work Audit (กรอกก่อนเริ่ม integration)

### D1. Cross-document dependency network

```
[doc_A] ← [doc_B] ([N] refs)
[doc_A] ← [doc_C] ([N] refs)
...
```

**ลำดับ integration ที่เหมาะ (dependency-safe order):**
`[doc_1] → [doc_2] → [doc_3] → ...`

### D2. Macro conflicts

| Macro | Source A | Source B | Resolution | Method |
|---|---|---|---|---|
| `\[macro]` | `[form A]` | `[form B]` | `[canonical]` | `\providecommand` |
| ... | | | | |

**หมายเหตุ:** ใช้ `\providecommand` order resolution เหมือน Part E v17.7 macro patch

### D3. Figures

- [ ] มี `\includegraphics` ในไฟล์ใหม่? → ถ้าใช่ ระบุ path/handling
- [ ] ไม่มี → ข้ามขั้นตอน figure handling

### D4. Key gap closures และ status changes

| Item | Status เดิม | Status ใหม่ | Closed by | หมายเหตุ |
|---|---|---|---|---|
| `GAP-[ID]` | Open (Part X) | CLOSED | `[doc]` | retroactive update Index? |
| `CONJ-[ID]` | Candidate | Promoted | `[doc]` | |
| `[K-identity]` | Near-Formal | Exact | `[doc]` | |
| ... | | | | |

### D5. Phase Misalignments ที่คาดว่าจะเกิด

| PM ID | ที่มา | Scope |
|---|---|---|
| `PM-[ID]` | `[อธิบาย]` | `[Part X ↔ Part Y]` |
| ... | | |

### D6. No-Loss Integrity Check (ใช้ CRF No-Loss Extension Blocks v1.0)

ทำเมื่อ: มี concept เดิมกับใหม่ที่อาจ conflict, มีการ transform content, หรือมี critical equation ที่ต้องรักษาไว้

**D6-A. Merge Log** — กรอกเมื่อ concept เดิมและใหม่ overlap:

| Existing | Incoming | Resolution | Action |
|---|---|---|---|
| `[object/equation]` | `[object/equation]` | Identical / Extended / Conflicting | Merged / Split / Dual |
| ... | | | |

**D6-B. Dual Representation** — กรอกเฉพาะกรณี Conflicting (ห้าม overwrite):

```
Version A (เดิม): [ระบุ]  → ใช้เมื่อ: [condition]
Version B (ใหม่): [ระบุ]  → ใช้เมื่อ: [condition]
```

**D6-C. Reconstruction Test** — ทำหลัง embed เสร็จทุกไฟล์:

| Document | Reconstructable? | Missing Elements |
|---|---|---|
| `[filename]` | YES / NO | `[ระบุ หรือ None (verified)]` |
| ... | | |

**D6-D. Anti-Drift Check** — ก่อน compile:
- [ ] ไม่มีการ rewrite equation โดยไม่มี proof of equivalence
- [ ] Symbolic relationships preserved (ไม่มี implicit substitution)
- [ ] Asymptotic behavior preserved
- [ ] Parameter coupling preserved

---

## SECTION E — Part Structure (กรอกทุกครั้ง)

```
Part [LETTER] (v[VERSION])
├── Part [Roman]: [Cluster name] ([content type] chronological)
├── Part [Roman]: [Cluster name]
├── Part [Roman]: [Special upgrade section if any]
└── Part [Roman]: Cross-Part Connection Map v[VERSION] (extends Part XXX / previous map)
```

**Part numbering note:**
- Part [LETTER] เริ่มต้นที่ Part [Roman numeral]
- ต่อจาก Part [PREVIOUS_LAST] ใน Part [PREVIOUS_LETTER]
- `\setcounter{part}{[N]}` ที่ต้นไฟล์

---

## SECTION F — Embedding Strategy (Standard — แก้เฉพาะถ้า deviate)

ใช้ baseline จาก Part E v17.7 เป็นมาตรฐาน:

1. **Strip preamble** — ลบ `\documentclass...\begin{document}` ของแต่ละ source
2. **Strip `\maketitle`** ของแต่ละ source
3. **Demote sections:**
   - `\section` → `\subsection`
   - `\subsection` → `\subsubsection`
   - `\subsubsection` → `\paragraph`
4. **Inline-flatten** — ไม่ใช้ `\input{body.tex}` (match Part A/B/C/D pattern)
5. **Macro patch** — แยกเป็น `CRF_v[VERSION]_macro_patch.tex`
   - `\input` macro patch ของ version ก่อนหน้า
   - เพิ่มเฉพาะ macro ใหม่ของ Part นี้
6. **Cross-Part Connection Map** — เป็น Part สุดท้ายเสมอ (delta จาก version ก่อน)

**Deviation จาก baseline (ถ้ามี):** `[ระบุ หรือ "None"]`

---

## SECTION G — Special Upgrade Sections (กรอกถ้ามี)

ใช้เมื่อมี foundational object ที่ถูก retire/upgrade (เช่น Axiom, Definition เดิมถูกแทน)

### G1. 5-component upgrade pattern

ถ้ามี foundational object ถูก upgrade ใน Part นี้ ต้องมีครบ 5 ส่วน:

1. **Promotion Path Diagram** — แสดง lineage จาก v1 → claims → UPGRADE
2. **Atomic Registry Marker** — `[OBJECT] RETIRED-AS-STATED` + `[OBJECT]-UPGRADE-NEW`
3. **Master Status Table Before→After** — สถานะก่อน/หลัง upgrade
4. **Dependency Map** — Part เดิม → upgrade paper → Part ใหม่
5. **PM-[ID] box** — scar tissue preserved (Failure Stance)

| Object ที่ upgrade | PM ID |
|---|---|
| `[e.g. Axiom 11]` | `PM-[ID]` |
| ... | |

### G2. Forward-pointer rule (บังคับ)

**ทุกครั้งที่มี object ถูก upgrade ต้องทำ 2 อย่างพร้อมกัน:**

**อย่างที่ 1 — ใน Part ใหม่ (ที่กำลัง integrate):**
บันทึก upgrade ตาม 5-component pattern ข้างบน

**อย่างที่ 2 — ที่ต้นทาง (Part/Section เดิมที่ object นั้นอยู่):**
เพิ่ม comment block ทันทีหลัง object ที่ถูก upgrade:

```latex
%% UPGRADED IN: CRF_Complete_v[VERSION]_Part_[LETTER].tex
%% Upgrade document: [filename_upgrade.tex]
%% PM ID: PM-[ID]
%% New status: [e.g. RETIRED-AS-STATED / SUPERSEDED / EXTENDED]
%% See: Part [Roman numeral], Section [name]
```

**เหตุผล:** คนอ่าน Part เก่าต้องรู้ทันทีว่า object นี้มีการเปลี่ยนแปลง — ไม่ต้องรอไปเจอใน Part ใหม่โดยบังเอิญ

---

## SECTION H — Governance Locks (Fixed — ห้ามแหก)

ส่วนนี้คงที่ทุก version ไม่ต้องแก้:

- **CUIP v1.1** — No Silent Deletion: Parts A/B/C/D/E/... ที่ integrate แล้วต้องไม่ถูกแก้
- **Style Guide v3.2** — boxes: `derivedbox` / `formalbox` / `openqbox` / `keybox` เท่านั้น
- **Gauge Fix Rule v1.0** — T-canonical: $d_s = 3$ exact, $n_m = 5$ exact ตลอด
- **CRF Lexicon Lock (current)** — เสถียรภาพไม่อิสระ ($S_{\rm dep}$) | เสถียรภาพอิสระ ($S_{\rm ind}$)
- **Single Volume Stratified** — Physics Stratum และ Mind ⊗ Barami Stratum ต้องอยู่ในเล่มเดียวกัน (shared cross-reference, เลขหน้าต่อเนื่อง) แต่แบ่งชั้นชัดเจน: Physics ยืนได้ตัวเองโดยไม่อ้างถึง Mind; Mind ⊗ Barami อ้างอิง Physics ได้ แต่ Physics ไม่อ้างกลับ (one-way dependency) — ห้ามแยกเป็น 2 volumes แยกกัน และห้ามรวมชั้นจนเกิด leakage
- **CRF Failure Stance** — Phase Misalignment ไม่ใช่ Error — ต้อง preserve เป็น scar tissue
- **Shadow Council Exclusion** — ห้ามมี Council content ใน formal `.tex`

---

## SECTION I — Compile Environment (Fixed — แก้เฉพาะถ้าเปลี่ยน)

| Setting | Value |
|---|---|
| **Engine** | `xelatex` (required: Thai via polyglossia + Loma font) |
| **Passes** | 3 (TOC + cross-refs) |
| **Interaction mode** | `-interaction=nonstopmode` |
| **Overfull threshold** | ≤5pt acceptable; >10pt MUST fix |
| **Blank page check** | mandatory after every compile |

**Previous Part baseline:** Part [PREVIOUS_LETTER] v[PREVIOUS_VERSION] — [N] หน้า, 0 errors

---

## SECTION J — Deliverables Checklist

ทุก upgrade ต้องส่งครบ:

- [ ] `CRF_Complete_v[VERSION]_Part_[LETTER].tex` — inline-flatten, single file
- [ ] `CRF_Complete_v[VERSION]_Part_[LETTER].pdf` — compiled, [N]+ หน้า, 0 errors
- [ ] `CRF_Complete_Index_v[VERSION].tex` — updated from previous version
- [ ] `CRF_Complete_Index_v[VERSION].pdf`
- [ ] `CRF_v[VERSION]_macro_patch.tex` — extends previous patch
- [ ] `HANDOFF_NOTE_v[VERSION].md` — filled using this template for next session

---

## SECTION K — Work Queue (กรอกก่อน handoff)

สถานะ: `[0% / N% / Complete]`

| # | Task | Status | Notes |
|---|---|---|---|
| 1 | Verify all incoming documents complete | `[ ]` | |
| 2 | Create Part structure skeleton | `[ ]` | |
| 3 | Resolve macro conflicts | `[ ]` | |
| 4 | Embed documents verbatim (dependency order) | `[ ]` | |
| 5 | Build special upgrade sections (if any) | `[ ]` | |
| 6 | Build Cross-Part Connection Map (delta) | `[ ]` | |
| 7 | Update Master Status Table | `[ ]` | |
| 8 | Compile + verify (3 passes) | `[ ]` | 0 errors required |
| 9 | Update Index (previous version → new version) | `[ ]` | |
| 10 | Generate all deliverables | `[ ]` | |
| 11 | Fill HANDOFF_NOTE for next session | `[ ]` | use this template |

---

## SECTION L — Session Notes (กรอกเพิ่มเติมตามต้องการ)

บันทึกสิ่งที่ session ปัจจุบันค้นพบ หรือข้อสังเกตที่ session ถัดไปควรรู้:

```
[free text]
```

---

*Template version: v1.0 (May 2026)*
*Derived from: HANDOFF_Part_F_to_new_session.md*
*Governance: CUIP v1.1 · CRF Style Guide v3.2*
