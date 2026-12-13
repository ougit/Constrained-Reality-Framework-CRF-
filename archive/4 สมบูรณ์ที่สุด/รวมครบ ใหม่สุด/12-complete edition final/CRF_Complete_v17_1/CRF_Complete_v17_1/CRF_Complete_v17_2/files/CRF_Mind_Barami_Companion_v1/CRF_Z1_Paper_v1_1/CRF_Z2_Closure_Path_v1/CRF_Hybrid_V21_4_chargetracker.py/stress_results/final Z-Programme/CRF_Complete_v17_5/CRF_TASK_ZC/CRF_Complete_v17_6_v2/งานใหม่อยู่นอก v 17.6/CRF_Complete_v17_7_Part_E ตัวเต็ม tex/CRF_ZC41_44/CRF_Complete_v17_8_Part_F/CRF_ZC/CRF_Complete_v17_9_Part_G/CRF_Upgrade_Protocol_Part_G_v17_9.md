# CRF Complete Edition — Upgrade Protocol v1.0
## FILLED: Part G (v17.9)

**Purpose:** Integrate ZC45–ZC49 into CRF Complete Edition as Part G
**Governance:** CUIP v1.1 · Style Guide v3.2 · Gauge Fix Rule v1.0
**Scope:** Part G upgrade (v17.8 → v17.9)

---

## SECTION A — Upgrade Identity

| Field | Value |
|---|---|
| **New Part Letter** | `G` |
| **New Version** | `v17.9` |
| **Previous Part** | `Part F v17.8` |
| **New Part file** | `CRF_Complete_v17_9_Part_G.tex` |
| **Part number range** | `Parts XXXV–XXXVII` |
| **Part counter offset** | `\setcounter{part}{34}` (ต่อจาก Part XXXIV ใน Part F) |
| **Reason for new session** | Context limit; Part F v17.8 ปิดที่ ZC44; ZC45–49 เป็น cluster ใหม่ |
| **Decisions already locked** | ดู Section B |

---

## SECTION B — Locked Decisions (อย่า re-debate)

| # | คำถาม | คำตอบ |
|---|---|---|
| Q1 | โครงสร้าง Part G | Part XXXV (ZC45 standalone), Part XXXVI (ZC46–49 chain), Part XXXVII (Cross-Part Connection Map v17.9) |
| Q2 | Structural pattern | Chronological by ZC number + Connection Map ท้าย (same as Part E/F) |
| Q3 | Special upgrade sections | ไม่มี foundational object ถูก retire ใน ZC45–49 — ไม่ต้องทำ 5-component pattern |
| Q4 | Cluster split rationale | ZC45 = Physics↔Mind bridge (Universal Floor); ZC46–49 = linear ℤ₁₅ projection chain — ใส่ Part เดียวกันเพื่อ coherence |
| Q5 | ZC45 cluster position | Part XXXV (standalone — refs ZC41 เท่านั้น, ไม่ขึ้น ZC46–49) |
| Q6 | Part counter | `\setcounter{part}{34}` ที่ต้นไฟล์ |

---

## SECTION C — Incoming Documents

### C1. Current state of /mnt/project/

| Part | Version | Lines | Pages | Status |
|---|---|---|---|---|
| Part A | v17.5 | 3,950 | ~55 | patched / stable |
| Part B | v17.5 | 5,941 | ~80 | patched / stable |
| Part C | v17.6 | 14,343 | ~190 | patched / stable |
| Part D | v17.6 | 11,370 | ~155 | patched / stable |
| Part E | v17.7 | 9,058 | 125 | stable |
| Part F | v17.8 | 6,606 | 100 | **standalone, 0 errors** |
| Index | v17.8 | 1,671 | ~25 | current (covers ZC41–44) |

### C2. New documents to integrate

| ไฟล์ | Lines | ประเภท | กลุ่ม |
|---|---|---|---|
| `CRF_ZC45_v1.tex` | 692 | Physics + Mind bridge | Part XXXV |
| `CRF_ZC46_v2.tex` | 914 | Physics: ℤ₁₅ Three-Projection | Part XXXVI |
| `CRF_ZC47_v1.tex` | 990 | Physics: CRT Sector Decoupling | Part XXXVI |
| `CRF_ZC48_v1.tex` | 897 | Physics: Lock-Ratio Exact | Part XXXVI |
| `CRF_ZC49_v1.tex` | 903 | Physics: Four-Axis Duality | Part XXXVI |
| **รวม** | **4,396** | | |

---

## SECTION D — Pre-Work Audit

### D1. Cross-document dependency network

```
ZC45 ← ZC41 (1 ref: THM-ZC41-01)
ZC46 ← ZC44 (15 refs: CONJ-ZC44-01 promoted → THM-ZC46-01)
ZC46 ← ZC43 (9 refs: LEM-ZC46-02 uses uniqueness)
ZC47 ← ZC46 (19 refs: GAP-ZC46-01 closed by THM-ZC47-01)
ZC48 ← ZC47 (22 refs: CONJ-ZC47-01 promoted → THM-ZC48-01)
ZC49 ← ZC48 (9 refs: LEM-ZC48-01 used in Four-Axis)
```

**ลำดับ integration (dependency-safe):**
`ZC45 → ZC46 → ZC47 → ZC48 → ZC49`

ZC45 แยก Part XXXV เพราะ standalone (refs ZC41 ที่อยู่ Part F แล้ว)
ZC46–49 อยู่ Part XXXVI เพราะเป็น linear chain ที่ tight

### D2. Macro conflicts (Pre-Work Audit ZC45–49)

| Macro | Source | ค่า | Resolution |
|---|---|---|---|
| `\eps` | ZC45–49 ทุกตัว | `\varepsilon_0` | `\providecommand` (เหมือน v17.8: `\eps` → `\epsz`) |
| `\ds` | ZC46–49 | `d_s` | `\providecommand` (v17.8 patch มีแล้ว) |
| `\nm` | ZC46–49 | `n_m` | `\providecommand` (v17.8 patch มีแล้ว) |
| `\Zft` | ZC45–49 | `\mathbb{Z}_{15}` | `\providecommand` (v17.7 มีแล้ว) |
| `\phitot` | ZC46–49 | `\varphi` | `\providecommand` (v17.8 มีแล้ว) |
| `\Rcal` | ZC45–46 | `\mathcal{R}` | `\providecommand` (v17.8 มีแล้ว) |
| `\Gcrf` | ZC48–49 | `\Gamma_{\rm CRF}` | conflict: v17.6 `\Gcrf = \mathcal{G}`; ZC48–49 = `\Gamma_{\rm CRF}` → ใช้ `\GammaCRF` (v17.6) แทน; `\providecommand{\Gcrf}{\mathcal{G}}` เหมือนเดิม, ZC48–49 body ใช้ `\GammaCRF` |
| `\tZ` | ZC48–49 | `\tau_{\mathbb{Z}_{#1}}` | **NEW** — ต้องเพิ่มใน v17.9 patch |
| `\TR` | ZC49 | `T(R_1)_{\rm #1}` (mandatory arg) | conflict กับ v17.7 optional-arg version → v17.7 hybrid form wins; body ZC49 ใช้ `\TR[sector]` form |
| `\ka`, `\kb`, `\ga`, `\gb` | ZC47 | sector indices | **NEW** — ต้องเพิ่มใน v17.9 patch |
| `\epsS`, `\epsA` | ZC45 | `\varepsilon_{0,\mathrm{Spont/Agent}}` | **NEW** — ต้องเพิ่มใน v17.9 patch |
| `\Cfour` | ZC45 | `\mathcal{C}_4` | **NEW** — ต้องเพิ่ม |
| `\aEM`,`\aW`,`\aS`,`\aV` | ZC48–49 | `\alpha_{\rm X}^{R_0}` | **NEW** — ต้องเพิ่ม |

**หมายเหตุสำคัญ:** `\Gcrf` conflict ระหว่าง v17.6 convention (`\mathcal{G}`) และ ZC48–49 (`\Gamma_{\rm CRF}`)  
→ **Resolution:** `\providecommand` takes v17.6 form first; ZC48–49 body references `\GammaCRF` ซึ่ง v17.6 patch define ไว้แล้ว  
→ Register เป็น PM-ZC48-MACRO-01 ใน Cross-Part Connection Map

### D3. Figures

- ✅ ไม่มี `\includegraphics` ใน ZC45–49 — ข้ามขั้นตอน figure handling

### D4. Key gap closures และ status changes

| Item | Status เดิม | Status ใหม่ | Closed by | หมายเหตุ |
|---|---|---|---|---|
| `GAP-GJ-01` | Open (Part F / Part XXXII) | CLOSED | ZC45 THM-ZC45-01 | retroactive note ใน Index |
| `GAP-ZC42-02` | Open (Wald residual) | Inherited (not closed) | ZC45 PM-ZC45-01 | 0.16% gap remains → scar |
| `GAP-ZC46-01` | Open (registered in ZC46) | CLOSED | ZC47 COR-ZC47-01 | same Part |
| `CONJ-ZC44-01` | Candidate (Part F) | PROMOTED → THM-ZC46-01 | ZC46 COR-ZC46-01 | |
| `CONJ-ZC47-01` | Candidate (ZC47) | PROMOTED → THM-ZC48-01 | ZC48 | |
| `THM-ZC46-01` | Conditional (GAP-ZC46-01 open) | UNCONDITIONAL | ZC47 COR-ZC47-02 | |

### D5. Phase Misalignments ที่คาดว่าจะเกิด

| PM ID | ที่มา | Scope |
|---|---|---|
| `PM-ZC45-01` | 0.16% gap ระหว่าง canonical ε₀ และ Wald residual (GAP-ZC42-02) | ZC45 ↔ ZC42 |
| `PM-ZC46-01` | Probe P1 ใช้ incomplete condition (บันทึกใน ZC46 แล้ว) | ZC46 internal |
| `PM-ZC47-01` | Two probe specification scars (บันทึกใน ZC47 แล้ว) | ZC47 internal |
| `PM-ZC48-01` | PC/PG probe specification errors (บันทึกใน ZC48 แล้ว) | ZC48 internal |
| `PM-ZC48-MACRO` | `\Gcrf` convention: ZC48–49 ใช้ `\Gamma_{\rm CRF}` แต่ v17.6 = `\mathcal{G}` | ZC48–49 ↔ Part D |

---

## SECTION E — Part Structure

```
Part G (v17.9)
├── Part XXXV: ZC45 — Universal Floor & δ Two-Mode Bridge
│   (Physics↔Mind bridge: ε₀,Spont = ε₀,Agent = ε₀)
├── Part XXXVI: ZC46–49 Cluster — ℤ₁₅ Projection Chain & Four-Axis Duality
│   (CONJ-ZC44-01 → THM-ZC46-01 → THM-ZC47-01 → THM-ZC48-01 → THM-ZC49-01)
└── Part XXXVII: Cross-Part Connection Map v17.9
    (extends Part XXXIV / v17.8 map; delta: ZC45–49 connections)
```

**Part numbering:**
- Part G เริ่มที่ Part XXXV (Roman numeral 35)
- ต่อจาก Part XXXIV ใน Part F
- `\setcounter{part}{34}` ที่ต้นไฟล์

---

## SECTION F — Embedding Strategy (Standard — ไม่ deviate)

ใช้ baseline Part F v17.8 (standalone):

1. **Strip preamble** — ลบ `\documentclass...\begin{document}` ของ ZC source
2. **Strip `\maketitle`**
3. **Demote sections:**
   - `\section` → `\subsection`
   - `\subsection` → `\subsubsection`
   - `\subsubsection` → `\paragraph`
4. **Inline-flatten** — ไม่ใช้ `\input{body.tex}`
5. **Macro patch** — `CRF_v17_9_macro_patch.tex`
   - `\input{CRF_v17_7_macro_patch.tex}` (chain ต่อเนื่อง)
   - เพิ่มเฉพาะ macros ใหม่ของ ZC45–49 (ดู D2)
   - Note: v17.8 patch macros ถูก inline ไว้ใน Part F standalone แล้ว — v17.9 patch ต้อง re-provide เพื่อ standalone compilation
6. **Cross-Part Connection Map** — Part XXXVII เสมอ (delta from v17.8)

**Deviation:** None

---

## SECTION G — Special Upgrade Sections

ไม่มี foundational object ถูก retire/upgrade ใน ZC45–49  
→ ไม่ต้องทำ 5-component pattern  
→ ไม่มี Section G content

---

## SECTION H — Governance Locks (Fixed)

- **CUIP v1.1** — No Silent Deletion
- **Style Guide v3.2** — boxes: `derivedbox` / `formalbox` / `openqbox` / `keybox`
- **Gauge Fix Rule v1.0** — $d_s = 3$, $n_m = 5$ exact
- **CRF Lexicon Lock** — เสถียรภาพไม่อิสระ ($S_{\rm dep}$) | เสถียรภาพอิสระ ($S_{\rm ind}$)
- **Single Volume Stratified** — Physics + Mind ⊗ Barami ต้องอยู่ในเล่มเดียวกัน ห้ามแยก
- **CRF Failure Stance** — Phase Misalignment ไม่ใช่ Error
- **Shadow Council Exclusion** — ห้ามมี Council content ใน formal `.tex`

---

## SECTION I — Compile Environment

| Setting | Value |
|---|---|
| **Engine** | `xelatex` (required) |
| **Passes** | 3 (TOC + cross-refs) |
| **Interaction mode** | `-interaction=nonstopmode` |
| **Overfull threshold** | ≤5pt acceptable; >10pt MUST fix |
| **Blank page check** | mandatory after every compile |

**Previous Part baseline:** Part F v17.8 — 100 หน้า, 0 errors, max overfull 5.6pt

---

## SECTION J — Deliverables Checklist

- [ ] `CRF_Complete_v17_9_Part_G.tex` — inline-flatten, single file
- [ ] `CRF_Complete_v17_9_Part_G.pdf` — compiled, 0 errors
- [ ] `CRF_Complete_Index_v17_9.tex` — updated from v17.8
- [ ] `CRF_Complete_Index_v17_9.pdf`
- [ ] `CRF_v17_9_macro_patch.tex` — extends v17.7 patch
- [ ] `HANDOFF_NOTE_v17_9.md`

---

## SECTION K — Work Queue

สถานะ: **0%**

| # | Task | Status |
|---|---|---|
| 1 | สร้าง `CRF_v17_9_macro_patch.tex` | `[ ]` |
| 2 | สร้าง Part G skeleton (preamble + \setcounter{part}{34}) | `[ ]` |
| 3 | Embed ZC45 verbatim (section demotion) → Part XXXV | `[ ]` |
| 4 | Embed ZC46–49 verbatim (dependency order) → Part XXXVI | `[ ]` |
| 5 | สร้าง Cross-Part Connection Map v17.9 → Part XXXVII | `[ ]` |
| 6 | Compile pass 1 — fix errors | `[ ]` |
| 7 | Compile passes 2–3 — fix refs + overfull | `[ ]` |
| 8 | Update Index v17.8 → v17.9 | `[ ]` |
| 9 | Generate all deliverables | `[ ]` |
| 10 | Fill HANDOFF_NOTE_v17_9.md | `[ ]` |

---

## SECTION L — Session Notes

**ZC45 character:** เป็น Physics↔Mind bridge — อยู่ใน Part XXXV แยกเพราะ:
1. Standalone dependency (refs ZC41 เท่านั้น)
2. เนื้อหาเชื่อม Spontaneous Mode (matter) กับ Agentive Mode (mind) ผ่าน ε₀
3. เป็น natural opener ของ Part G ก่อนเข้า ℤ₁₅ chain

**ZC46–49 chain tightness:**
ZC46 opens GAP-ZC46-01 → ZC47 closes it (COR-ZC47-01) → ZC47 opens CONJ-ZC47-01 → ZC48 promotes it → ZC49 synthesizes Four-Axis
→ ห้ามตัดกลาง chain — ต้องอยู่ Part XXXVI ทั้งหมด

**\Gcrf conflict:** ต้อง register เป็น PM ใน Cross-Part Map — เป็น scar tissue ที่สำคัญ

---

*Protocol filled: May 2026*
*Governance: CUIP v1.1 · CRF Style Guide v3.2*
