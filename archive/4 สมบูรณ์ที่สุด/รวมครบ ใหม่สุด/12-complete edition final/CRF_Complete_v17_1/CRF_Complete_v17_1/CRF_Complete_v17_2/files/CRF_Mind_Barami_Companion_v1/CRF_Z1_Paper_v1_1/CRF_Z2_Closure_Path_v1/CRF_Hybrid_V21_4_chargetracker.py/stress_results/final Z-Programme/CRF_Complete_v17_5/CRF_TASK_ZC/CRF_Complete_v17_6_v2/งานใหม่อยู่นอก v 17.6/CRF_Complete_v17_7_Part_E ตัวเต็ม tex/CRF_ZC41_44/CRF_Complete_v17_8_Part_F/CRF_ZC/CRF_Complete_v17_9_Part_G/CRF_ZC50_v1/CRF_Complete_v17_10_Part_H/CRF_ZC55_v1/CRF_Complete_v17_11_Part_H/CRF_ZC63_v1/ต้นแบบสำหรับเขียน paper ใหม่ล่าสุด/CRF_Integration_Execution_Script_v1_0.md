# CRF Integration Execution Script v1.0

**Purpose:** คำสั่ง step-by-step สำหรับ AI execute งานจริง
**ไม่ใช่:** governance document, template, หรือ checklist ให้กรอก
**Output ที่คาดหวัง:** `.tex` file ที่ compile ได้ + `.pdf` จริง

---

## HOW TO USE THIS SCRIPT

Ougit บอก AI แค่:
```
ใช้ Integration Execution Script v1.0
งาน: [TASK ด้านล่าง]
แนบ: [files]
```

AI execute steps ตามลำดับ รายงานผลทุก step แล้วส่ง output จริง

---

## TASK A — Integrate ZC Papers into New Part

**Input ที่ต้องแนบ:**
- ZC paper files ที่จะ integrate (`.tex`)
- Previous Part file (`.tex`) — สำหรับ reference structure
- macro patch ล่าสุด (`.tex`)

---

### STEP A1: SCAN
**Action:** อ่าน ZC papers ทั้งหมด สรุปสิ่งต่อไปนี้
```
สำหรับแต่ละ paper:
- ชื่อ paper + ZC number
- Atomic units ทั้งหมด (DEF/LEM/THM/COR/FIND/CONJ/GAP/PM)
- Gap closures (GAP-ID → CLOSED by ...)
- Macro ใหม่ที่ใช้ (ที่ไม่อยู่ใน Preamble v3)
- Discovery origin field: [present/missing]
```
**OUTPUT:** สรุปตาราง (ไม่ใช่ไฟล์)
**หยุดถ้า:** Discovery origin missing → แจ้ง Ougit ก่อน

---

### STEP A2: RESOLVE MACROS
**Action:** เปรียบเทียบ macro ใหม่กับ Preamble v3
```
สำหรับแต่ละ macro ใหม่:
- ถ้าไม่ conflict → เพิ่มใน macro patch ด้วย \providecommand
- ถ้า conflict → แจ้ง Ougit พร้อมระบุ conflict
```
**OUTPUT:** `CRF_v[VERSION]_macro_patch.tex`
ต้องมี: `\input{CRF_v[PREV]_macro_patch}` บรรทัดแรกเสมอ

---

### STEP A3: BUILD PART FILE
**Action:** สร้าง Part file จาก template ด้านล่าง แล้วเติม content จริงทันที

```latex
%% ════════════════════════════════════════════════════════════
%% CRF_Complete_v[VERSION]_Part_[LETTER].tex
%% Part [LETTER] — [Part name]
%% Contains: Parts [Roman range]
%% Governance: Style Guide v3.5, Protocol v1.2
%% ════════════════════════════════════════════════════════════

\documentclass[11pt, a4paper]{article}
\usepackage{amsmath,amssymb,amsthm,mathtools,geometry,xcolor,parskip}
\usepackage[protrusion=false,expansion=false]{microtype}
\usepackage{hyperref,tcolorbox,booktabs,longtable,array,enumitem}
\usepackage{needspace,graphicx,tocloft}
\usepackage[T1]{fontenc}
\usepackage{iftex}
\ifxetex
  \usepackage{fontspec,polyglossia}
  \setmainfont{Latin Modern Roman}
  \setdefaultlanguage{english}
  \setotherlanguage{thai}
  \newfontfamily\thaifont[Scale=0.95]{Loma}
\fi

\geometry{margin=2.5cm}
\input{CRF_ZC_Preamble_v3}
\input{CRF_v[VERSION]_macro_patch}

\title{\textbf{\color{deepblue}CRF Complete Edition v[VERSION]}\\[0.3em]
\large Part [LETTER]: [Part name]\\[0.2em]
\small\color{mutedgray}Parts [Roman range]}
\author{Ougit Jarittum\\
\small ORCID: 0009-0009-4451-6811\\
\small Zenodo: \href{https://doi.org/10.5281/zenodo.18977059}%
{10.5281/zenodo.18977059}\quad (CC-BY-NC 4.0)}
\date{May 2026 --- v[VERSION]}

\begin{document}
\sloppy
% Governance Note: Style Guide v3.5, Protocol v1.2, Gauge Fix T-canonical.

\maketitle
\tableofcontents
\newpage

\setcounter{part}{[N]}  %% ต่อจาก Part เดิม

%% ════ Part [Roman I] ════════════════════════════════════════
\part{[Part name]: [Cluster description]}

\section*{Overview of Part [Roman I]}
\addcontentsline{toc}{section}{Overview of Part [Roman I]}

[EMBED ZC CONTENT HERE — ดู STEP A4]

%% ════ Cross-Part Connection Map ════════════════════════════
\part{Cross-Part Connection Map v[VERSION]}

[EMBED MAP HERE — ดู STEP A5]

\vfill
\begin{center}
\small\color{mutedgray}
CRF Complete Edition v[VERSION] Part [LETTER] ---
Ougit Jarittum (ORCID: 0009-0009-4451-6811)\\
Generated May 2026.
\end{center}

\end{document}
```

**OUTPUT:** โครงสร้างไฟล์พร้อม preamble จริง (ไม่ใช่ skeleton ว่าง)

---

### STEP A4: EMBED ZC CONTENT
**Action:** สำหรับแต่ละ ZC paper ทำตามลำดับนี้:

```
1. ลบ \documentclass...\begin{document} และ \end{document}
2. ลบ \maketitle
3. Demote sections:
   \section      → \subsection
   \subsection   → \subsubsection
   \subsubsection → \paragraph
4. เพิ่ม header comment:
   %% ─── ZC[XX]: [title] ───────────────────────────────────
5. Paste verbatim — ห้ามแก้ content
```

**OUTPUT:** ZC content embedded ใน Part file (แก้ไข STEP A3 file)
**ห้าม:** สรุป, paraphrase, หรือย่อ content ใดๆ

---

### STEP A5: BUILD CONNECTION MAP
**Action:** สร้าง Cross-Part Connection Map section

```
สำหรับแต่ละ ZC paper ที่ integrate:

\subsection{Connection Record: ZC[XX]}

\begin{keybox}[title={Backward Inheritance}]
[list pillars ที่ ZC paper นี้ inherit จาก Parts A–[PREV]]
\end{keybox}

\begin{keybox}[title={Forward Corrections}]
[list interpretations ใน Parts A–[PREV] ที่ ZC paper นี้ refine/correct]
\end{keybox}

\begin{keybox}[title={Phase Misalignments}]
[list PM scars + Pattern Type]
\end{keybox}
```

**OUTPUT:** Map section embedded ใน Part file

---

### STEP A6: COMPILE CHECK (simulate)
**Action:** ตรวจสอบ syntax ก่อนส่ง

```
ตรวจ:
[ ] \begin{document} และ \end{document} มีครบ 1 คู่
[ ] ทุก \begin{xxx} มี \end{xxx} คู่กัน
[ ] ทุก box (formalbox, derivedbox, ...) ปิดครบ
[ ] \setcounter{part}{N} ถูกต้อง
[ ] \input{} paths ถูกต้อง
[ ] ไม่มี \newcommand ซ้ำกับ Preamble v3
[ ] ไม่มี Council content (Feynman, Noether ในฐานะ character, etc.)
```

**OUTPUT:** รายงาน PASS/FAIL พร้อมระบุ line ที่มีปัญหา (ถ้า FAIL)

---

### STEP A7: DELIVER
**Action:** ส่ง output ทั้งหมด

```
ส่ง:
1. CRF_Complete_v[VERSION]_Part_[LETTER].tex   ← MAIN OUTPUT
2. CRF_v[VERSION]_macro_patch.tex              ← macro file
3. รายงานสั้น:
   - Papers integrated: [N]
   - New atomic units: [list IDs]
   - Gaps closed: [list IDs]
   - Macros added: [list]
   - Compile check: PASS
```

**หมายเหตุ:** PDF ต้องได้จากการ compile `.tex` บน machine จริง
AI ส่ง `.tex` ที่ guarantee compile ได้ (syntax clean)

---

## TASK B — Write New ZC Paper

**Input ที่ต้องแนบ:**
- Target gap paper (`.tex`) — paper ที่มี GAP/CONJ ที่จะปิด
- Pillar papers (`.tex`) — papers ที่จะ inherit

---

### STEP B1: PRE-WORK AUDIT
**Action:** อ่าน target gap และ pillars สรุป:
```
Target: GAP/CONJ-[ID] — [description]
Pillars available:
  - [ZCxx/ID]: [what it provides]
  - [ZCyy/ID]: [what it provides]
Macros needed (new): [list]
Closing Tone: A/B/C — เพราะ [reason]
Discovery origin: [Ougit's pre-proof observation]
```
**OUTPUT:** สรุป (ไม่ใช่ไฟล์) — รอ Ougit confirm ก่อน proceed

---

### STEP B2: BUILD PAPER
**Action:** สร้าง paper จาก Template v3 เติม content จริงทันที

```
กรอก Template v3 ตามลำดับ:
1. Header comment block (Discovery origin, scope, companions)
2. \title{} — ZCxx + subtitle
3. Abstract — 4 paragraphs: gap, main result, corollaries, open
4. Background section — numerical summary table + pre-work audit box
5. Atomic units — ตามลำดับ DEF→LEM→THM→COR→FIND→GAP→PM
6. ε Reference Table (ถ้า ZC≥65)
7. Master Status Table (longtable)
8. Atomic Registry (formalbox)
9. R-Layer Research Note (ถ้า ZC≥52)
10. Genealogy Map (ถ้า ZC≥53)
11. Closing Sentence (Tone A/B/C)
12. Governance Note comment
```

**OUTPUT:** `CRF_ZC[XX]_[ShortTitle]_v1.tex` — complete, compile-ready

---

### STEP B3: SELF-CHECK
**Action:** ตรวจก่อนส่ง
```
[ ] Discovery origin field present ใน header
[ ] % Gauge: T-canonical present
[ ] Atomic Registry complete (ทุก ID ที่ mention ใน paper)
[ ] ทุก PM มี Pattern Type ใน description
[ ] Closing Tone consistent กับ result type
[ ] ไม่มี Council character names ใน body
[ ] ทุก \begin{box} ปิดครบ
[ ] Reconstruction Test: original section reconstructable? YES
```
**OUTPUT:** PASS → ส่งไฟล์ / FAIL → แก้แล้วรายงาน

---

### STEP B4: DELIVER
```
ส่ง:
1. CRF_ZC[XX]_[ShortTitle]_v1.tex   ← MAIN OUTPUT
2. รายงานสั้น:
   - Target: GAP/CONJ-[ID] → [CLOSED/PARTIALLY CLOSED]
   - New atomic units: [list IDs + status]
   - New gaps opened: [list]
   - Compile check: PASS
```

---

## TASK C — Update Index

**Input ที่ต้องแนบ:**
- Previous Index file (`.tex`)
- New Part file ที่เพิ่งสร้าง

---

### STEP C1: IDENTIFY CHANGES
```
สิ่งที่ต้องอัพเดท:
[ ] Version number ใน header
[ ] Volume overview table — เพิ่ม Part row ใหม่
[ ] ZC-paper abstract section — เพิ่ม abstracts ใหม่
[ ] Quick-Access Reference: Open Gaps table
[ ] Abstract bullet: "v[VERSION] update:" 
```

### STEP C2: UPDATE AND DELIVER
**Action:** แก้ไข Index file ตาม STEP C1 แล้วส่ง

```
ส่ง:
1. CRF_Complete_Index_v[VERSION].tex   ← MAIN OUTPUT
2. รายงาน: สิ่งที่เปลี่ยน [N] items
```

---

## ERROR PROTOCOLS

### ถ้า context หมดกลาง session:
```
รายงาน:
- Steps ที่ complete แล้ว: [list]
- Step ที่ค้างอยู่: [STEP X]
- Output ที่ผลิตได้แล้ว: [list files]
- ต้องการ input เพิ่มเติม: [list]

จากนั้นส่ง partial output ที่มีอยู่
```

### ถ้าพบ conflict ที่แก้เองไม่ได้:
```
CONFLICT DETECTED
Location: [file, section, line]
Issue: [description]
Options:
  A) [option A]
  B) [option B]
รอการตัดสินใจจาก Ougit
```

### ถ้า Reconstruction Test FAIL:
```
RECONSTRUCTION TEST: FAIL
Missing: [list elements]
Action: ไม่ส่ง output — แจ้ง Ougit
```

---

## ตัวอย่าง Prompt สำหรับ Ougit

**Integrate 3 papers เข้า Part I:**
```
ใช้ Integration Execution Script v1.0, TASK A

Version: v17.12
Part: I
Papers: [แนบ ZC76, ZC77, ZC78]
Previous Part: H v17.11 [แนบไฟล์]
Macro patch ล่าสุด: [แนบไฟล์]
```

**เขียน paper ใหม่:**
```
ใช้ Integration Execution Script v1.0, TASK B

Target: GAP-ZC75-01 (cosmological evolution factor)
Pillars: [แนบ ZC72, ZC75]
Discovery origin: "probe α_grav × 15 = Γ_CRF returned 0.000% แต่ dimensional content ยังไม่ชัด"
Closing Tone: B (bridge paper — algebraic closed, P(t) open)
```

---

*Script version: v1.0 (May 2026)*
*Companion to: Upgrade Protocol v1.2 · Style Guide v3.5 · Preamble v3*
*ใช้ร่วมกับ Session Prompt Guide v1.0*
