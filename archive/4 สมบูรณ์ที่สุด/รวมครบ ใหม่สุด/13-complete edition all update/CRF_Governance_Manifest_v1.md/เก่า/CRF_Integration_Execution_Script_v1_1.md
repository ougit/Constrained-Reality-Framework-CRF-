# CRF Integration Execution Script v1.1

**Purpose:** คำสั่ง step-by-step สำหรับ AI execute งานจริง
**ไม่ใช่:** governance document, template, หรือ checklist ให้กรอก
**Output ที่คาดหวัง:** `.tex` file ที่ compile ได้ + `.pdf` จริง (ทั้งคู่ในงานเดียวกัน)

> **CRITICAL — AI ต้องทำทั้งสองอย่างในงานเดียว:**
> 1. สร้าง `.tex` ที่ถูกต้อง
> 2. Compile เป็น `.pdf` ใน sandbox ด้วย xelatex (3 passes) แล้วส่งทั้งคู่
>
> ถ้า sandbox ไม่มี xelatex หรือ compile ไม่ได้ด้วยเหตุใดก็ตาม →
> **แจ้ง Ougit ทันทีก่อนเริ่มงาน** อย่าเริ่มแล้วค่อยบอกตอนส่ง

---

## HOW TO USE THIS SCRIPT

Ougit บอก AI แค่:
```
ใช้ Integration Execution Script v1.1
งาน: [TASK ด้านล่าง]
แนบ: [files]
```

AI execute steps ตามลำดับ รายงานผลทุก step แล้วส่ง output จริง

---

## ก่อนเริ่มทุก TASK: PRE-FLIGHT CHECK

```
[ ] xelatex มีใน sandbox? → ถ้าไม่มี แจ้ง Ougit ทันที หยุด
[ ] ไฟล์ที่ต้องใช้มีครบ? → ถ้าขาดไฟล์ใด แจ้ง Ougit ทันที หยุด
    ไฟล์ที่ต้องมี:
    - CRF_ZC_Preamble_v3.tex  (REQUIRED — ห้ามสร้างเอง)
    - CRF_v[PREV]_macro_patch.tex
    - ZC papers ที่จะ integrate
[ ] เอกสาร governance ที่ cite มีจริงใน project/upload?
    → ถ้าไม่มี แจ้ง Ougit ทันที หยุด รอ upload
```

**กฎเหล็ก:** ถ้า Preamble v3 ไม่มี ห้ามสร้างเอง ห้าม substitute ด้วยเอกสารอื่น

---

## TASK A — Integrate ZC Papers into New Part

**Input ที่ต้องแนบ:**
- ZC paper files ที่จะ integrate (`.tex`)
- Previous Part file (`.tex`) — สำหรับ reference structure
- macro patch ล่าสุด (`.tex`)
- `CRF_ZC_Preamble_v3.tex` — **บังคับ**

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
\iftutex
  \usepackage{morewrites}
  \usepackage{fontspec,polyglossia}
  \setmainfont{Latin Modern Roman}
  \setdefaultlanguage{english}
  \setotherlanguage{thai}
  \newfontfamily\thaifont[Scale=0.95]{Loma}
\fi

\geometry{margin=2.5cm}
\input{CRF_ZC_Preamble_v3}           %% MUST — ห้ามสร้าง box/color เอง
\input{CRF_v[VERSION]_macro_patch}   %% macro chain

\title{\textbf{\color{deepblue}CRF Complete Edition v[VERSION]}\\[0.3em]
\large Part [LETTER]: [Part name]\\[0.2em]
\small\color{mutedgray}Parts [Roman range]}
\author{Ougit Jarittum\\
\small ORCID: 0009-0009-4451-6811\\
\small Zenodo: \href{https://doi.org/10.5281/zenodo.18977059}%
{10.5281/zenodo.18977059}\quad (CC-BY-NC 4.0)}
\date{[Month] 2026 --- v[VERSION]}

\setcounter{part}{[N]}  %% ต่อจาก Part เดิม

\begin{document}
\sloppy
% Governance Note: Style Guide v3.5, Protocol v1.2, Gauge Fix T-canonical.

\maketitle
\tableofcontents
\newpage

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
Generated [Month] 2026.
\end{center}

\end{document}
```

**OUTPUT:** โครงสร้างไฟล์พร้อม preamble จริง (ไม่ใช่ skeleton ว่าง)
**ข้อบังคับ:** `\input{CRF_ZC_Preamble_v3}` ต้องอยู่ก่อน `\begin{document}` เสมอ — ห้ามนิยาม box/color/theorem เอง

---

### STEP A4: EMBED ZC CONTENT
**Action:** สำหรับแต่ละ ZC paper ทำตามลำดับนี้:

```
1. ลบ \documentclass...\begin{document} และ \end{document}
2. ลบ \maketitle และ \tableofcontents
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

### STEP A6: COMPILE CHECK (syntax scan)
**Action:** ตรวจสอบ syntax ก่อน compile จริง

```
ตรวจ:
[ ] \begin{document} และ \end{document} มีครบ 1 คู่
[ ] ทุก \begin{xxx} มี \end{xxx} คู่กัน
[ ] ทุก box (formalbox, derivedbox, ...) ปิดครบ
[ ] \setcounter{part}{N} ถูกต้องและอยู่ก่อน \begin{document}
[ ] \input{CRF_ZC_Preamble_v3} อยู่ใน preamble
[ ] \input{CRF_v[VERSION]_macro_patch} อยู่ใน preamble
[ ] ไม่มี \newcommand ซ้ำกับ Preamble v3
[ ] ไม่มี Council content (Feynman, Noether ในฐานะ character, etc.)
[ ] ทุก providecommand ใน macro patch ใช้ \providecommand (ไม่ใช่ \newcommand)
```

**OUTPUT:** รายงาน PASS/FAIL พร้อมระบุ line ที่มีปัญหา (ถ้า FAIL → แก้ก่อน compile)

---

### STEP A7: COMPILE
**Action:** Compile `.tex` เป็น `.pdf` ใน sandbox

```bash
xelatex CRF_Complete_v[VERSION]_Part_[LETTER].tex
xelatex CRF_Complete_v[VERSION]_Part_[LETTER].tex
xelatex CRF_Complete_v[VERSION]_Part_[LETTER].tex
```

ตรวจ log:
```
[ ] 0 errors
[ ] 0 undefined references
[ ] overfull hbox > 10pt → แก้ (ถ้ามี)
[ ] PDF มีจำนวนหน้าสมเหตุสมผล
```

ถ้า compile error → แก้ไขต้นเหตุ แล้ว compile ใหม่
**ห้ามส่งงานถ้ายัง error**

---

### STEP A8: DELIVER
**Action:** ส่ง output ทั้งหมด

```
ส่ง:
1. CRF_Complete_v[VERSION]_Part_[LETTER].tex   ← MAIN (source)
2. CRF_Complete_v[VERSION]_Part_[LETTER].pdf   ← MAIN (compiled)
3. CRF_v[VERSION]_macro_patch.tex              ← macro file
4. รายงานสั้น:
   - Papers integrated: [N]
   - Pages: [N]
   - New atomic units: [list IDs]
   - Gaps closed: [list IDs]
   - Macros added: [list]
   - Compile: 0 errors / 0 undefined / [N] overfull (all ≤5pt)
```

---

## TASK B — Write New ZC Paper

**Input ที่ต้องแนบ:**
- Target gap paper (`.tex`) — paper ที่มี GAP/CONJ ที่จะปิด
- Pillar papers (`.tex`) — papers ที่จะ inherit
- `CRF_ZC_Preamble_v3.tex` — **บังคับ**
- `CRF_ZC_Paper_Template_v3.tex` — **บังคับ**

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
**Action:** ตรวจก่อน compile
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
**OUTPUT:** PASS → proceed to compile / FAIL → แก้แล้วรายงาน

---

### STEP B4: COMPILE
**Action:** Compile `.tex` เป็น `.pdf` ใน sandbox

```bash
xelatex CRF_ZC[XX]_[ShortTitle]_v1.tex
xelatex CRF_ZC[XX]_[ShortTitle]_v1.tex
xelatex CRF_ZC[XX]_[ShortTitle]_v1.tex
```

ตรวจ log: 0 errors / 0 undefined / overfull ≤5pt

---

### STEP B5: DELIVER
```
ส่ง:
1. CRF_ZC[XX]_[ShortTitle]_v1.tex   ← source
2. CRF_ZC[XX]_[ShortTitle]_v1.pdf   ← compiled
3. รายงานสั้น:
   - Target: GAP/CONJ-[ID] → [CLOSED/PARTIALLY CLOSED]
   - New atomic units: [list IDs + status]
   - New gaps opened: [list]
   - Pages: [N]
   - Compile: 0 errors
```

---

## TASK C — Update Index

**Input ที่ต้องแนบ:**
- Previous Index file (`.tex`)
- New Part file ที่เพิ่งสร้าง
- `CRF_ZC_Preamble_v3.tex` — **บังคับ**

---

### STEP C1: IDENTIFY CHANGES
```
สิ่งที่ต้องอัพเดท:
[ ] Version number ใน header
[ ] Volume overview table — เพิ่ม Part row ใหม่
[ ] ZC-paper abstract section — เพิ่ม abstracts ใหม่
[ ] Quick-Access Reference: Open Gaps table
[ ] Abstract bullet: "v[VERSION] update:"
[ ] Footer date
```

### STEP C2: COMPILE AND DELIVER
**Action:** แก้ไข Index file ตาม STEP C1 แล้ว compile

```bash
xelatex CRF_Complete_Index_v[VERSION].tex
xelatex CRF_Complete_Index_v[VERSION].tex
```

```
ส่ง:
1. CRF_Complete_Index_v[VERSION].tex   ← source
2. CRF_Complete_Index_v[VERSION].pdf   ← compiled
3. รายงาน: สิ่งที่เปลี่ยน [N] items / Pages: [N]
```

---

## ERROR PROTOCOLS

### ถ้า xelatex ไม่มีใน sandbox:
```
ERROR: xelatex not available in this sandbox
Action: แจ้ง Ougit ทันที — หยุด ไม่เริ่มงาน
ไม่ส่ง .tex อย่างเดียวโดยไม่แจ้งล่วงหน้า
```

### ถ้าไฟล์ที่ต้องใช้ขาด (เช่น Preamble v3):
```
ERROR: ไฟล์ [ชื่อ] ไม่มีใน project/upload
Action: แจ้ง Ougit ทันที — หยุด รอ upload
ห้ามสร้างทดแทนเอง ห้าม substitute
```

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

### ถ้า compile error:
```
COMPILE ERROR
File: [filename]
Error: [error message + line number]
Action: แก้ไขแล้ว compile ใหม่ รายงานผล
ห้ามส่งงานถ้ายัง error อยู่
```

---

## ตัวอย่าง Prompt สำหรับ Ougit

**Integrate papers เข้า Part ใหม่:**
```
ใช้ Integration Execution Script v1.1, TASK A

Version: v17.13
Part: J
Papers: [แนบ ZC76, ZC77, ...]
Previous Part: I v17.12 [แนบไฟล์]
Macro patch ล่าสุด: [แนบไฟล์]
Preamble: [แนบ CRF_ZC_Preamble_v3.tex]
```

**เขียน paper ใหม่:**
```
ใช้ Integration Execution Script v1.1, TASK B

Target: GAP-ZC75-01 (cosmological evolution factor)
Pillars: [แนบ ZC72, ZC75]
Preamble: [แนบ CRF_ZC_Preamble_v3.tex]
Template: [แนบ CRF_ZC_Paper_Template_v3.tex]
Discovery origin: "probe α_grav × 15 = Γ_CRF returned 0.000% แต่ dimensional content ยังไม่ชัด"
Closing Tone: B
```

---

*Script version: v1.1 (June 2026)*
*Changes from v1.0: Pre-flight check added; PDF delivery made mandatory; compile steps explicit (A7→A8, B4→B5, C2); error protocols added for missing files and xelatex; \iftutex replaces \ifxetex in template (morewrites support).*
*Companion to: Upgrade Protocol v1.2 · Style Guide v3.5 · Preamble v3*
*ใช้ร่วมกับ Session Prompt Guide v1.0*
