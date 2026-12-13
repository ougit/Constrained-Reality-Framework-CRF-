CRF Document Style Guide — LaTeX / XeLaTeX
Version 3.3 | Sync to Parts A→G + R-Layer / Genealogy Standards
Updated: May 2026

═══════════════════════════════════════════════════════════════════════
CHANGE LOG v3.2 → v3.3
═══════════════════════════════════════════════════════════════════════

Root motivation (May 2026):
  v3.2 ถูก lock ตั้งแต่ Part A และไม่ได้อัพเดทตามวิวัฒนาการของ Parts A→G
  Style Guide ต้อง catch up กับสิ่งที่เกิดขึ้นจริงใน Complete Edition v17.9
  + เพิ่มมาตรฐานใหม่ที่ ZC52–54 introduce (R-Layer Note + Genealogy Map)

CHANGES IN v3.3:

UPG-01 (PACKAGES SYNC): Parts A→G ใช้ packages เกินกว่าที่ v3.2 กำหนด
  Added to mandatory list:
    - mathtools     (advanced math typesetting)
    - graphicx      (figures — Parts A,B,D,F all use figures)
    - enumitem      (controlled lists)
    - tocloft       (TOC spacing for multi-part documents)
    - fontenc T1    (font encoding)
  Why: Parts A→G ทุกตัวใช้ packages ชุดนี้ — v3.2 ไม่ครอบคลุม

UPG-02 (ENGINE UPGRADE): XeLaTeX มาตรฐานสำหรับ Complete Edition Parts
  Parts A→G ทั้งหมดต้อง compile ด้วย xelatex เพื่อรองรับ Thai/Pali
  Standalone ZC papers ยังใช้ pdflatex ได้ (ASCII-only content)

UPG-03 (BOX STYLES EXPANDED): 4 → 6 boxes
  Added (from ZC52–54 standardization):
    - layerbox        (R-Layer Research Note — ZC52 introduced)
    - genealogybox    (Genealogy Map — ZC53 introduced)
  ทั้งสองเป็น mandatory สำหรับ ZC papers ตั้งแต่ ZC53 เป็นต้นไป
  retroactive: ZC52 layerbox = pioneer / experimental form

UPG-04 (COLOR PALETTE EXPANDED): สองสีใหม่
  Added:
    - layerblue        (RGB 20,60,120)  — R-Layer Note frame
    - genealogygold    (RGB 120,80,0)   — Genealogy Map frame
    - softgenealogy    (RGB 255,248,220) — Genealogy Map background

UPG-05 (LEXICON LOCK v4 SYNC): บังคับใช้ตาม Lexicon Lock v4
  S_dep = เสถียรภาพไม่อิสระ (NOT "ความมั่นคงแบบมีเงื่อนไข")
  S_ind = เสถียรภาพอิสระ   (NOT "ความมั่นคงแบบไร้เงื่อนไข")
  Pali spelling: "sa-sakhra" / "asakhra" (no 'n' between)

UPG-06 (STATUS VOCABULARY EXPANDED): เพิ่ม 5 statuses
  - Near-Formal     (derivation ถูก แต่มี interpretive step)
  - Registered      (PM/scar formally registered)
  - Inherited       (gap จาก parent paper ยังเปิดอยู่)
  - Promoted        (Conjecture → Theorem)
  - Retired-as-stated (object เดิม superseded แต่ scar preserved)

UPG-07 (PWA PROTOCOLS BINDING): PWA-1 ถึง PWA-6 ผูกพันทุก paper
  เพิ่มเป็น mandatory pre-work step สำหรับ ZC papers (Section 18 ใหม่)

UPG-08 (ATOMIC ID NAMING): ระบุชัดเจน
  Format: PREFIX-TASKCODE-NUM
  Prefixes: DEF / LEM / THM / COR / FIND / GAP / PM / CONJ / OBS / CLM
  Example: THM-ZC54-01, GAP-ZC52-01, PM-ZC48-MACRO

UPG-09 (MULTI-PART ARCHITECTURE): documented
  Single Volume Stratified — Parts A→G เป็น single volume
  Macro patch chain: v17.6 → v17.7 → v17.8 → v17.9 → v17.10 (...)

UPG-10 (SHADOW COUNCIL EXCLUSION): บังคับใน formal .tex
  Council content ห้ามอยู่ใน formal LaTeX (เป็น governance lock)
  เว้นแต่ Ougit-Agent insights (directly admissible)

UPG-11 (FAILURE STANCE STANDARDIZATION):
  PM scars ต้องอยู่ใน openqbox หรือ derivedbox + ระบุ "Phase Misalignment"
  ห้าม retroactive deletion ของ PM ที่ register แล้ว

═══════════════════════════════════════════════════════════════════════

1. Document Class and Packages (UPDATED v3.3)
================================================

\documentclass[12pt, a4paper]{article}

%% Mandatory packages (sync to Parts A→G):
\usepackage{amsmath, amssymb, amsthm}
\usepackage{mathtools}                                  % NEW v3.3
\usepackage{geometry}
\usepackage{xcolor}
\usepackage{parskip}
\usepackage[protrusion=false,expansion=false]{microtype}
\usepackage{hyperref}
\usepackage{tcolorbox}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{array}
\usepackage[T1]{fontenc}                                % NEW v3.3
\usepackage{graphicx}                                   % NEW v3.3
\usepackage{enumitem}                                   % NEW v3.3
\usepackage{needspace}
\usepackage{tocloft}                                    % NEW v3.3 (multi-part)

%% XeLaTeX support (Complete Edition Parts only):
\usepackage{iftex}
\ifxetex
  \usepackage{fontspec}
  \setmainfont{Latin Modern Roman}
  \usepackage{polyglossia}
  \setdefaultlanguage{english}
  \setotherlanguage{thai}
  \newfontfamily\thaifont[Scale=0.95]{Loma}
\fi

\geometry{margin=2.5cm}

TEXTWIDTH = 16.5 cm (margin 2.5cm each side on A4)
MAX COLUMN SUM (unchanged from v3.2):
  3 columns → ≤ 12.5 cm total
  4 columns → ≤ 11.5 cm total
  5 columns → ≤ 10.5 cm total

ENGINE POLICY (NEW v3.3):
  Complete Edition Parts A→G+: xelatex ONLY (Thai/Pali required)
  Standalone ZC papers: pdflatex OK (ASCII-only) OR xelatex
  Standalone ZC papers ที่มี Thai: xelatex required

---

2. Color Palette (EXPANDED v3.3)
=================================

%% Canonical colors (from v3.2 — DO NOT CHANGE):
\definecolor{deepblue}{RGB}{10,30,80}
\definecolor{crfgreen}{RGB}{0,100,60}
\definecolor{softgreen}{RGB}{180,230,210}
\definecolor{physgold}{RGB}{140,100,0}
\definecolor{softgold}{RGB}{255,240,180}
\definecolor{loopred}{RGB}{160,30,30}
\definecolor{softred}{RGB}{255,210,210}
\definecolor{mutedgray}{RGB}{90,90,90}
\definecolor{midblue}{RGB}{30,80,160}
\definecolor{softblue}{RGB}{180,210,240}

%% NEW v3.3 colors for layerbox + genealogybox:
\definecolor{layerblue}{RGB}{20,60,120}
\definecolor{genealogygold}{RGB}{120,80,0}
\definecolor{softgenealogy}{RGB}{255,248,220}

---

3. Box Styles (EXPANDED v3.3 — Six Types)
==========================================

\tcbuselibrary{skins, breakable}

%% Four canonical boxes (preserved from v3.2):

\newtcolorbox{derivedbox}[1][]{
  colback=softgreen!50, colframe=crfgreen!60,
  fonttitle=\bfseries\color{crfgreen!20!black},
  title={Derived}, breakable, #1}

\newtcolorbox{formalbox}[1][]{
  colback=softblue!40, colframe=midblue!60,
  fonttitle=\bfseries\color{deepblue},
  title={Formal}, breakable, #1}

\newtcolorbox{openqbox}[1][]{
  colback=softred!30, colframe=loopred!50,
  fonttitle=\bfseries\color{loopred!20!black},
  title={Open}, breakable, #1}

\newtcolorbox{keybox}[1][]{
  colback=softgold!50, colframe=physgold!60,
  fonttitle=\bfseries\color{physgold!20!black},
  breakable, #1}

%% NEW v3.3 — R-Layer Research Note (ZC52 standardization):

\newtcolorbox{layerbox}[1][]{
  colback=layerblue!8, colframe=layerblue!50,
  fonttitle=\bfseries\color{layerblue},
  title={R-Layer Note}, breakable, #1}

%% NEW v3.3 — Genealogy Map (ZC53 standardization):

\newtcolorbox{genealogybox}[1][]{
  colback=softgenealogy!60, colframe=genealogygold!70,
  fonttitle=\bfseries\color{genealogygold!30!black},
  title={Genealogy Map}, breakable, #1}

USAGE TABLE (v3.3):

| Box           | Purpose                                         | When mandatory          |
|---------------|-------------------------------------------------|-------------------------|
| derivedbox    | Findings, derived results, near-formal claims   | FIND-*, near-formal     |
| formalbox     | Formal definitions, theorems, lemmas, corollaries | DEF/THM/LEM/COR-*    |
| openqbox      | Open gaps, unresolved problems                  | GAP-*, OBS-*            |
| keybox        | Key concepts, governance notes, overview boxes  | Cluster overviews       |
| layerbox      | R-Layer Research Note                           | All ZC papers ≥ ZC52   |
| genealogybox  | Genealogy Map (ancestry tree of objects)        | All ZC papers ≥ ZC53   |

NOTE (BUG-01 carryover from v3.2):
  Breakable boxes ที่ท้ายหน้า อาจสร้างหน้าว่างถ้า box พอดีกับขอบล่างหน้า
  Fix: \vspace{-6pt} ก่อน box หรือ \needspace{8\baselineskip}

---

4. Title Structure (PRESERVED v3.2 + NOTE v3.3)
================================================

\title{%
  \textbf{\color{deepblue}Main Title}\\[0.4em]
  \large Subtitle\\[0.2em]
  \normalsize\color{mutedgray}
  Short description — ≤ 2 lines เท่านั้น
}
\author{Ougit Jarittum\\
\small Independent Researcher, Thailand\quad
ORCID: 0009-0009-4451-6811\\
\small Zenodo: \href{https://doi.org/10.5281/zenodo.18977059}%
{10.5281/zenodo.18977059}\quad (CC-BY-NC 4.0)
}
\date{May 2026}

v3.3 NOTE: Author block (ORCID + Zenodo + license) บังคับใน formal CRF papers
ห้ามใส่ filename ใน section heading (v3.1 carryover)
Abstract paragraphs ≤ 3 lines (v3.2 carryover)

---

5. Notation Standards (UPDATED v3.3 — Lexicon Lock v4 sync)
============================================================

CORE CASCADE SYMBOLS:

| Symbol   | LaTeX                     | Meaning                    |
|----------|---------------------------|----------------------------|
| δ        | \delta                    | distinction (primitive)    |
| P        | P                         | possibility space          |
| R        | \mathcal{R}               | resolution event           |
| C        | \mathcal{C}               | constraint                 |
| M        | \mathcal{M}               | mind                       |
| H        | H(\mathcal{C})            | entropy                    |
| W        | W_R                       | reality weight             |
| DKL      | D_{\mathrm{KL}}           | KL divergence              |
| θ        | \theta                    | threshold                  |
| Σ        | \Sigma                    | suffering accumulation     |
| G        | G = \nabla\Pr(s|\mathcal{C}) | gradient                |
| κ        | \kappa                    | material coupling          |
| Neff     | N_{\mathrm{eff}}          | effective history          |
| τ        | \tau                      | collapse time              |
| ds       | d_s                       | spectral dimension         |
| nm       | n_m                       | matter dimension           |
| eps0     | \varepsilon_0             | instability floor          |
| G_univ   | \mathcal{G}               | universal coupling         |
| Γ_CRF    | \Gamma_{\rm CRF}          | derived coupling           |
| lambda2  | \lambda_2                 | Fiedler value              |
| Tavg     | T_{\mathrm{avg}}          | mean inter-event time      |
| K*       | K^*                       | per-mode capacity          |
| β        | \beta                     | resolution cost            |
| D0       | D_0                       | resolution capacity        |

STABILITY SYMBOLS (Lexicon Lock v4 — NEW v3.3):

| Symbol   | LaTeX             | Meaning (Thai/English/Pali)                        |
|----------|-------------------|----------------------------------------------------|
| S_dep    | S_{\mathrm{dep}}  | เสถียรภาพไม่อิสระ / Conditioned / sa-sakhra        |
| S_ind    | S_{\mathrm{ind}}  | เสถียรภาพอิสระ   / Unconditioned / asakhra         |

PROHIBITED FORMS (NEW v3.3):
  ❌ "ความมั่นคงแบบมีเงื่อนไข"  → ✓ "เสถียรภาพไม่อิสระ"
  ❌ "ความมั่นคงแบบไร้เงื่อนไข" → ✓ "เสถียรภาพอิสระ"
  ❌ "sankhara" / "saṅkhāra" / "sankara" → ✓ "sa-sakhra"
  ❌ "asankhara" / "asaṅkhāra"         → ✓ "asakhra"

R-LAYER SYMBOLS (NEW v3.3 — DEF-RN02):

| Symbol   | Meaning                                  | Cost T               |
|----------|------------------------------------------|----------------------|
| R_0      | observer-independent layer (Current)     | T(R_0) = 0           |
| R_1      | wave-form layer                          | T(R_1) = ε₀²Σ_inv·dt |
| R_max    | resolved/decided layer (Node)            | T(R_max) ≈ β = 2.2571|

LAYER-CROSSING COST CONVENTION (NEW v3.3):
  Atomic units ต้องระบุ R-layer ของตัวเองในการ derive
  Comparing R_0 quantity กับ R_max measurement → incurs layer-crossing cost
  See: Section 19 (R-Layer Research Note)

Reserved Symbols (unchanged): \Lambda, \Omega, \mathbb{Q}, \mathbb{T}

Identifier rules (v3.2 carryover):
  - Table identifiers ≤ 3.0 cm
  - Source column ≤ 18 chars in Master Status Table

---

6. Document Structure Rules (UPDATED v3.3)
============================================

CANONICAL ORDER:

1. Documentclass + packages
2. XeLaTeX block (if needed)
3. Color palette + box definitions
4. Macro patch include (\input{CRF_vXX_macro_patch.tex}) [Complete Edition only]
5. Title block (with ORCID + Zenodo)
6. \maketitle
7. Abstract (≤3 lines per paragraph)
8. \tableofcontents + \newpage
9. Section bodies with %%===== separators
10. Atomic units in canonical boxes
11. R-Layer Research Note  (NEW v3.3 — mandatory ZC ≥ ZC52)
12. Master Status Table   (mandatory all ZC papers)
13. Genealogy Map         (NEW v3.3 — mandatory ZC ≥ ZC53)
14. Closing Sentence (poetic, italic, centered)
15. Governance note comment

CONTENT-TO-BOX MAPPING:

| Atomic unit type    | Required box  | Required title format                    |
|---------------------|---------------|------------------------------------------|
| Theorem / Lemma     | formalbox     | "THM-ZCxx-N" / "LEM-ZCxx-N"              |
| Corollary           | formalbox     | "COR-ZCxx-N"                             |
| Definition          | formalbox     | "DEF-ZCxx-N"                             |
| Finding             | derivedbox    | "FIND-ZCxx-N"                            |
| Near-formal claim   | derivedbox    | "Near-Formal" + Dirac declaration       |
| Open gap            | openqbox      | "GAP-ZCxx-N"                             |
| Observation         | openqbox      | "OBS-ZCxx-N"                             |
| Phase Misalignment  | openqbox or derivedbox | "PM-ZCxx-N" + scar declaration  |
| Conjecture          | derivedbox    | "CONJ-ZCxx-N"                            |
| Cluster overview    | keybox        | "Part XXXX Overview"                     |

CLOSING SENTENCE FORMAT (preserved v3.2):
  \bigskip
  \begin{center}
  \textit{...poetic closing sentence...}
  \end{center}

GOVERNANCE NOTE (updated v3.3):
  % Governance Note: This document follows CUIP v1.1 and CRF Style Guide v3.3

BLANK PAGE PREVENTION (v3.2 carryover, still binding):
  ก่อน \part{} ใหม่ ตรวจไม่มี longtable หรือ breakable box ที่จบในหน้าก่อนพอดี
  ถ้าจำเป็น: \vspace{1ex} หรือ \enlargethispage{\baselineskip}

---

7. Master Status Table (UNCHANGED v3.2 — still mandatory)
==========================================================

[All v3.2 rules preserved verbatim — see section 7 of v3.2 for full template]

Key reminders:
  - longtable for >15 rows (NEVER tabular)
  - \arraystretch ≤ 1.35
  - Wrap with {\small ...}
  - All 4 headers: \endfirsthead / \endhead / \endfoot / \endlastfoot
  - Column spec: p{7.2cm}p{2.2cm}p{3.3cm} = 12.7 cm (standard 3-col)
  - Overfull tolerance: 0 pt for tables

---

8. Short Table Format (UNCHANGED v3.2)
========================================

{\small
\begin{center}
\renewcommand{\arraystretch}{1.35}
\begin{tabular}{p{5.5cm}p{2.5cm}p{4cm}}
\toprule
\textbf{Result} & \textbf{Status} & \textbf{Note} \\
\midrule
... & Derived & ... \\
... & Open & ... \\
\bottomrule
\end{tabular}
\end{center}
}

---

9. Status Vocabulary (EXPANDED v3.3)
=====================================

CANONICAL STATUSES (v3.2 + new v3.3):

| Status              | Meaning                                            | Box        |
|---------------------|----------------------------------------------------|------------|
| Theorem             | Proved formally from axioms                        | formalbox  |
| Near-Formal         | Derivation correct + interpretive step (NEW v3.3) | formalbox or derivedbox |
| Finding             | Numerical/empirical pattern                        | derivedbox |
| Conjecture          | Plausible, not proved                              | derivedbox |
| Candidate           | Empirical identity, gap <5%, not yet proved        | derivedbox |
| Confirmed           | Simulation/measurement, multiple seeds             | derivedbox |
| Prediction          | Zero-parameter prediction, testable externally     | derivedbox |
| Open                | Open gap, not closed                               | openqbox   |
| Inherited           | Gap from parent paper, still open (NEW v3.3)      | openqbox   |
| Registered          | PM/scar formally registered (NEW v3.3)            | openqbox or derivedbox |
| Promoted            | Conjecture → Theorem (NEW v3.3)                   | formalbox  |
| Closed              | Previously open, now resolved                      | derivedbox |
| Retired-as-stated   | Object superseded but scar preserved (NEW v3.3)   | (Special — see UPG-11) |
| Pathway open        | Direction known, formal proof pending              | openqbox   |
| Partially closed    | Partial resolution                                  | openqbox   |
| Watching            | Tracking external developments                     | openqbox   |
| Ansatz              | Working hypothesis                                  | derivedbox |
| Deprecated          | Old form, superseded                                | (Comment)  |
| Superseded          | Replaced by newer object                            | (Comment)  |

UPG-11 RULE — RETIRED-AS-STATED PROTOCOL:
  เมื่อ object ถูก superseded:
  1. Original block ต้องคงอยู่ในตำแหน่งเดิม (No Silent Deletion — CUIP)
  2. เพิ่ม comment block ทันทีหลัง object (Forward-pointer rule G2):
       %% UPGRADED IN: [filename]
       %% Upgrade document: [filename]
       %% PM ID: PM-[ID]
       %% New status: RETIRED-AS-STATED / SUPERSEDED / EXTENDED
       %% See: Part [Roman], Section [name]
  3. Status table row ของ object เก่า → "Retired-as-stated"
  4. Status table row ของ object ใหม่ → "Replaces [old ID]"
  5. PM ID ที่ register ห้าม delete

---

10. Prohibitions (EXPANDED v3.3)
=================================

[v3.2 prohibitions all preserved]

ADDITIONAL v3.3 PROHIBITIONS:

- ห้ามใช้คำว่า "ความมั่นคงแบบมีเงื่อนไข" / "ความมั่นคงแบบไร้เงื่อนไข"
  → ใช้ "เสถียรภาพไม่อิสระ" / "เสถียรภาพอิสระ" (Lexicon Lock v4)
- ห้ามใช้ Pali spelling "sankhara" / "asankhara" → ใช้ "sa-sakhra" / "asakhra"
- ห้ามมี Shadow Council content ใน formal .tex (Council names, debate, phases)
  Exception: Ougit-Agent insights (directly admissible)
- ห้าม delete PM ที่ register แล้ว (Failure Stance)
- ห้ามใช้ box style อื่นนอกจาก 6 ที่กำหนด (v3.3)
- ห้ามคำว่า "Information" สำหรับชั้น R_0 (ใช้ "Resolution" หรือ "Constraint")
- ห้าม overwrite atomic ID ที่มีอยู่แล้ว (ใช้ -EXT หรือ -REVISED suffix)
- ห้าม split single volume เป็น Physics + Mind 2 เล่มแยก (Single Volume Stratified)
- ห้ามเขียน macro \newcommand ใน ZC paper body ที่จะ embed
  → ใส่ใน macro patch file หรือใช้ \providecommand เท่านั้น

---

11. Equation Rules (UNCHANGED v3.2)
=====================================

[All v3.2 EQ-1 through EQ-4 rules preserved verbatim]
[Overfull threshold preserved: ≤5pt OK, 6-10pt warning, >10pt MUST FIX]

---

12. Blank Page Prevention (UNCHANGED v3.2)
============================================

[All v3.2 prevention checklist preserved verbatim]

---

13. Compile Command and Verification (UPDATED v3.3)
=====================================================

STANDALONE ZC PAPER (no Thai, no macro patch):
  pdflatex -interaction=nonstopmode CRF_ZCxx_v1.tex
  pdflatex -interaction=nonstopmode CRF_ZCxx_v1.tex   # 2nd pass for refs

COMPLETE EDITION PART (XeLaTeX, with macro patch):
  xelatex -interaction=nonstopmode CRF_Complete_vXX_Part_X.tex
  xelatex -interaction=nonstopmode CRF_Complete_vXX_Part_X.tex
  xelatex -interaction=nonstopmode CRF_Complete_vXX_Part_X.tex   # 3rd pass for TOC

POST-COMPILE CHECKS:

  # Check overfull (must fix if >10pt):
  grep "too wide" filename.log | sort -t'(' -k2 -rn | head -20

  # Check blank pages:
  grep "Empty page\|Overfull.*vbox" filename.log

  # Check errors:
  grep "^!" filename.log

  # NEW v3.3 — Lexicon Lock v4 check:
  grep -E "(ความมั่นคงแบบ|sankhara|asankhara|saṅkhāra)" filename.tex && echo "VIOLATION"

  # NEW v3.3 — Shadow Council check:
  grep -iE "(Feynman|Dirac|Noether|Witten|Council|Phase 0|Phase 1)" \
    filename.tex | grep -v "%" && echo "COUNCIL LEAK"

  # NEW v3.3 — atomic ID consistency:
  grep -oE "(THM|LEM|COR|FIND|GAP|PM|DEF|CONJ|OBS|CLM)-[A-Z0-9]+-[0-9]+" \
    filename.tex | sort -u

---

14. Quick Diagnostic Checklist (UPDATED v3.3)
==============================================

After every compile:
  □ No blank pages (visual PDF check)
  □ All table rows present (no clipping)
  □ No overfull hbox >10pt in log
  □ longtable headers repeat correctly
  □ No ! Error in log
  □ PDF size ≥ baseline
  □ Abstract paragraphs ≤ 3 lines
  □ All equation chains wrapped to line width
  □ Column sums within limits
  □ NEW v3.3: No Lexicon Lock v4 violations (S_dep/S_ind correctly named)
  □ NEW v3.3: No Shadow Council leak in formal .tex
  □ NEW v3.3: R-Layer Note present (if ZC ≥ ZC52)
  □ NEW v3.3: Genealogy Map present (if ZC ≥ ZC53)
  □ NEW v3.3: All atomic units in correct box type
  □ NEW v3.3: Governance Note mentions v3.3

---

15. Change Management
======================

- All changes logged in this Change Log section
- Increment version: minor fixes → v3.x, major restructure → v4.0
- Governance approval required for Section changes

VERSION HISTORY:
  v3.0 (April 2026): Initial style + box types + table rules
  v3.1 (April 2026): longtable mandatory, equation split rules, governance note
  v3.2 (April 2026): BUG-01..04 fixes (blank page, table overflow, equation chains,
                     column sums), {\small} mandatory, \needspace, expanded
                     status vocabulary, overfull threshold policy
  v3.3 (May 2026):   Sync to Parts A→G actual usage:
                     - 5 new mandatory packages (mathtools, graphicx, enumitem,
                       tocloft, fontenc T1)
                     - XeLaTeX engine policy for Complete Edition
                     - 2 new boxes: layerbox (ZC52+) + genealogybox (ZC53+)
                     - 3 new colors (layerblue, genealogygold, softgenealogy)
                     - Lexicon Lock v4 enforcement (เสถียรภาพไม่อิสระ/อิสระ)
                     - 5 new statuses (Near-Formal, Registered, Inherited,
                       Promoted, Retired-as-stated)
                     - PWA-1..PWA-6 protocols binding (Section 18)
                     - R-Layer protocol formalized (Section 19)
                     - Genealogy Map protocol formalized (Section 20)
                     - Atomic ID naming convention codified
                     - Multi-Part architecture documented
                     - Shadow Council Exclusion locked
                     - Forward-pointer rule for Retired-as-stated

---

16. Column Width Quick Reference (UNCHANGED v3.2)
==================================================

[All v3.2 presets preserved verbatim]

---

17. Example Document Template (UPDATED v3.3)
=============================================

\documentclass[12pt, a4paper]{article}
\usepackage{amsmath, amssymb, amsthm}
\usepackage{mathtools}                   % NEW v3.3
\usepackage{geometry}
\usepackage{xcolor}
\usepackage{parskip}
\usepackage[protrusion=false,expansion=false]{microtype}
\usepackage{hyperref}
\usepackage{tcolorbox}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{array}
\usepackage[T1]{fontenc}                 % NEW v3.3
\usepackage{graphicx}                    % NEW v3.3
\usepackage{enumitem}                    % NEW v3.3
\usepackage{needspace}
\usepackage{tocloft}                     % NEW v3.3

\geometry{margin=2.5cm}

% --- Color palette (v3.3) ---
\definecolor{deepblue}{RGB}{10,30,80}
\definecolor{crfgreen}{RGB}{0,100,60}
\definecolor{softgreen}{RGB}{180,230,210}
\definecolor{physgold}{RGB}{140,100,0}
\definecolor{softgold}{RGB}{255,240,180}
\definecolor{loopred}{RGB}{160,30,30}
\definecolor{softred}{RGB}{255,210,210}
\definecolor{mutedgray}{RGB}{90,90,90}
\definecolor{midblue}{RGB}{30,80,160}
\definecolor{softblue}{RGB}{180,210,240}
\definecolor{layerblue}{RGB}{20,60,120}              % NEW v3.3
\definecolor{genealogygold}{RGB}{120,80,0}           % NEW v3.3
\definecolor{softgenealogy}{RGB}{255,248,220}        % NEW v3.3

\hypersetup{colorlinks=true, linkcolor=deepblue,
            urlcolor=midblue, citecolor=deepblue}

% --- Box styles (6 types, v3.3) ---
\tcbuselibrary{skins, breakable}
\newtcolorbox{derivedbox}[1][]{colback=softgreen!50,
  colframe=crfgreen!60, fonttitle=\bfseries\color{crfgreen!20!black},
  title={Derived}, breakable, #1}
\newtcolorbox{formalbox}[1][]{colback=softblue!40,
  colframe=midblue!60, fonttitle=\bfseries\color{deepblue},
  title={Formal}, breakable, #1}
\newtcolorbox{openqbox}[1][]{colback=softred!30,
  colframe=loopred!50, fonttitle=\bfseries\color{loopred!20!black},
  title={Open}, breakable, #1}
\newtcolorbox{keybox}[1][]{colback=softgold!50,
  colframe=physgold!60, fonttitle=\bfseries\color{physgold!20!black},
  breakable, #1}
\newtcolorbox{layerbox}[1][]{                        % NEW v3.3
  colback=layerblue!8, colframe=layerblue!50,
  fonttitle=\bfseries\color{layerblue},
  title={R-Layer Note}, breakable, #1}
\newtcolorbox{genealogybox}[1][]{                    % NEW v3.3
  colback=softgenealogy!60, colframe=genealogygold!70,
  fonttitle=\bfseries\color{genealogygold!30!black},
  title={Genealogy Map}, breakable, #1}

\begin{document}
% Governance Note: This document follows CUIP v1.1 and CRF Style Guide v3.3

\title{...}
\author{Ougit Jarittum\\
\small ORCID: 0009-0009-4451-6811\\
\small Zenodo: \href{https://doi.org/10.5281/zenodo.18977059}%
{10.5281/zenodo.18977059}\quad (CC-BY-NC 4.0)}
\date{May 2026}
\maketitle

\begin{abstract}
% Each paragraph ≤ 3 lines
...
\end{abstract}

\tableofcontents
\newpage

%%=============================================================
\section{Background}
%%=============================================================
% ... atomic units ...

%%=============================================================
\section{R-Layer Research Note}                      % NEW v3.3 (if ZC ≥ ZC52)
%%=============================================================
\begin{layerbox}
\textbf{R-Layer assignments for this paper.}
% Table of (atomic unit, layer, cost)
\end{layerbox}

%%=============================================================
\section{Master Status Table}
%%=============================================================
{\small
\setlength{\LTpre}{4pt}\setlength{\LTpost}{4pt}
\renewcommand{\arraystretch}{1.30}
\begin{longtable}{>{\raggedright\arraybackslash}p{7.2cm}
                  >{\centering\arraybackslash}p{2.2cm}
                  >{\raggedright\arraybackslash}p{3.3cm}}
\toprule
\textbf{Item} & \textbf{Status} & \textbf{Notes} \\
\midrule
\endfirsthead
\multicolumn{3}{l}{\small\textit{(continued)}} \\[4pt]
\toprule \textbf{Item} & \textbf{Status} & \textbf{Notes} \\
\midrule \endhead
\midrule \multicolumn{3}{r}{\small\textit{(continues)}} \\
\endfoot
\bottomrule \endlastfoot
% ... rows ...
\end{longtable}
}

%%=============================================================
\section{Genealogy Map}                              % NEW v3.3 (if ZC ≥ ZC53)
%%=============================================================
\begin{genealogybox}
\textbf{How this paper's key objects trace back.}
% Branch A, B, C, ... showing ancestry through prior ZC papers
% and Part B/C/D/E/F/G of Complete Edition
\end{genealogybox}

%%=============================================================
\section{Closing Sentence}
%%=============================================================
\bigskip
\begin{center}
\textit{...poetic closing sentence...}
\end{center}

% Governance Note: This document follows CUIP v1.1 and CRF Style Guide v3.3
\end{document}

---

18. Pre-Work Audit Protocols (NEW v3.3 — PWA-1 to PWA-6)
==========================================================

Before writing any ZC paper, audit the following layers in order:

PWA-1 (ZC32 scar): Scan adjacent ZC papers
  → ก่อนสร้าง machinery ใหม่ ตรวจ ZC(N-2), ZC(N-1) ว่ามี object เดียวกันอยู่หรือไม่

PWA-2 (ZC33 scar): Scan Complete Edition Parts A→G
  → Search Parts A/B/C/D/E/F/G สำหรับ T_avg, Jaynes K*T_avg/F=e, λ_2,
     β-chain, R-layer, K-cluster, ε₀ chain, SO(3) attractor,
     Foundational Trilogy (Part B/XIII), MB v1/v2 (Part F/XXXII)

PWA-3 (ZC35 scar): Cross-reference PM registry of parent paper
  → ก่อนแจ้ง scar ใน child paper เช็ค PM registry ใน Part ปัจจุบัน
     อาจเป็น PM ที่ register แล้วใน parent

PWA-4 (ZC36 scar): Cluster scan when Council flags identity
  → เมื่อพบ identity ใน Part B section X ให้ scan cluster ทั้งหมดรอบ section X
     ไม่ใช่แค่ section นั้นเดียว

PWA-5 (Index check): Read CRF_Complete_Index ก่อนเสมอ

PWA-6 (Macro convention check — NEW from ZC48): Check macro
  → ก่อนใช้ macro เช่น \Gcrf, \eps, \TR ตรวจ definition ใน macro patch chain
     ว่าตรงกับที่ ZC paper ปัจจุบันคาดหวังหรือไม่ — ถ้าขัด register PM-*-MACRO

PWA-LOCATION MAP (cheat sheet):

  Part A → Axioms 0-12, Law 4, Key Identity (THM-Z101)
  Part B → TLS Layer, SO(3) attractor, Foundational Trilogy (XIII),
           Matter Split (DEF-Z202), LEM-Z302, ε₀ chain constants,
           K-cluster, T_avg, Jaynes identity
  Part C → ZC14-ZC19, Self-Applying (XV), Bridge Spont→Agent (XVIII),
           MB v1 pointer
  Part D → Lie Bridge, α_EM, R_1 layer, CLM-DS02 (via DepStab)
  Part E → ZC31-ZC40, FIND-ZC38-03 (ε₀ chain), K14 exact, R-Layer Audit (NEW v2)
  Part F → ZC41-ZC46, MB v1 (full), MB v2, Axiom 11 Upgrade,
           Gifts HIJ, Gift K
  Part G → ZC45-ZC49, Universal Floor, ℤ₁₅ Projection, CRT Decoupling,
           Lock-Ratio, Four-Axis Duality
  Part H → ZC50-ZC54 (current upgrade target — May 2026)

---

19. R-Layer Research Note Protocol (NEW v3.3)
==============================================

INTRODUCED BY: ZC52 (May 2026) — experimental form
STANDARDIZED IN: ZC53 onward
PRECEDENT: ZC32 v2 "R-Layer Audit" section (PM-ZC32-02 driven)

MANDATORY FOR: All ZC papers ≥ ZC52

PURPOSE:
  Declare R-layer (R_0 / R_1 / R_max) of each atomic unit
  Prevents three common errors:
  1. Confusing R_0 exactness with R_max measurement
  2. Treating approximation errors as derivation errors
  3. Missing that R_0 identities can close R_0 gaps with zero cost

CONTENT STRUCTURE:

\section{R-Layer Research Note}

\begin{layerbox}
\textbf{R-Layer Protocol.}
% 2-3 paragraphs explaining the three errors and how this paper
% handles them.

\textbf{Layer table for this paper:}
\begin{center}
\begin{tabular}{@{}lll@{}}
\toprule
Atomic unit & R-layer & Cost \\
\midrule
LEM-ZCxx-01 & R_0          & 0 \\
THM-ZCxx-01 & R_0          & 0 \\
GAP-ZCxx-01 & R_0 → R_max  & T > 0 \\
\midrule
% Cross-references to other papers (for context):
\lambda_2^{\rm meas} Part B & R_max & T > 0 \\
\bottomrule
\end{tabular}
\end{center}
\end{layerbox}

LAYER-COST RULES:
  R_0 → R_0 transition:        cost = 0 (exact identity)
  R_0 → R_max transition:      cost > 0 (Born chain)
  R_max → R_0 inference:       many-to-one (non-injective)

PLACEMENT: Between body sections and Master Status Table

---

20. Genealogy Map Protocol (NEW v3.3)
=======================================

INTRODUCED BY: ZC53 (May 2026)
MANDATORY FOR: All ZC papers ≥ ZC53

PURPOSE:
  Show ancestry tree of paper's key objects through prior ZC papers
  and Parts A→G of Complete Edition
  Demonstrates that paper builds on existing CRF infrastructure
  (no orphan claims)

CONTENT STRUCTURE:

\section{Genealogy Map}

\begin{genealogybox}
\textbf{How ZCxx's key objects trace back through the Z-Programme.}

\textbf{Branch A — [Theme]:}
\begin{itemize}[leftmargin=2em, noitemsep]
\item \textbf{Part [X]} (...): [foundational object]
\item $\to$ \textbf{ZC[N]/[atomic-id]}: [derivation step]
\item $\to$ \textbf{ZC[N+1]/[atomic-id]}: [refinement]
\item $\to$ \textbf{ZCxx/[atomic-id]}: this paper's contribution
\end{itemize}

\textbf{Branch B — [Theme]:}
% Similar structure

\textbf{Convergence at ZCxx:}
% Diagram or paragraph showing how branches converge in this paper

\textbf{ZCxx contribution:} [1-sentence summary]
\end{genealogybox}

BRANCH STRUCTURE GUIDELINES:
  - 2-4 branches per Genealogy Map (more than 4 = paper too multi-threaded)
  - Each branch traces 3-6 ancestral steps
  - Convergence section explains how branches meet in this paper
  - End with 1-sentence contribution summary

PLACEMENT: Between Master Status Table and Closing Sentence

DIFFERENCE FROM CROSS-PART CONNECTION MAP:
  - Genealogy Map: per-paper, ancestry-focused, branch structure
  - Cross-Part Connection Map: per-Complete-Edition-Part, delta-focused,
    backward inheritance + forward correction across all integrated papers

---

21. Shadow Council Exclusion (NEW v3.3 — Formal Lock)
======================================================

FORMAL .tex FILES MUST NOT CONTAIN:
  - Council member names: Feynman, Dirac, Noether, Witten, Penrose,
    Ramanujan, Shannon, Turing, Wolfram, Hawking, Friston, Buddha-named-as-Council,
    Einstein-named-as-Council
  - Phase numbering: "Phase 0", "Phase 1", ..., "Phase 5", "Meta-Phase Ω"
  - Debate dialogue, [Council Debate], [Manager Synthesis]
  - "Shadow Council", "Council Manager"

EXCEPTION — OUGIT-AGENT INSIGHTS:
  Insights attributed to Ougit-as-Agent (Special Cognitive Auditor) may be
  embedded directly in formal .tex WITHOUT adaptation. Format:

  \begin{derivedbox}[title={Ougit-Agent Insight: [topic]}]
  [direct content]
  \end{derivedbox}

REASON:
  Council content lives in Council Session Story documents (separate from
  formal CRF papers). Two-Document Rule (CRF Failure Stance protocol):
  - Formal Task Paper (.tex): CRF content only
  - Council Session Story: narrative + debate process

VERIFICATION:
  Run after compile:
  grep -iE "(Feynman|Dirac|Noether|Witten|Council|Phase 0)" filename.tex \
    | grep -v "%" && echo "VIOLATION"

---

22. Failure Stance Standardization (NEW v3.3)
===============================================

PHASE MISALIGNMENT (PM) HANDLING:

When a derivation goes wrong, a wrong path is taken, or a convention
mismatch occurs:
  1. Do NOT delete or rewrite history
  2. Register PM with explicit ID: PM-ZCxx-NN or PM-ZCxx-MACRO
  3. Place in openqbox or derivedbox at end of paper
  4. Format:

     \begin{openqbox}[title={PM-ZCxx-NN: [scar description]}]
     \textbf{What happened.} [1-2 sentences]

     \textbf{Why it was not an error.} [Phase Misalignment declaration]

     \textbf{Preservation.} [What is preserved as scar tissue]
     \end{openqbox}

PRESERVATION RULES:
  - PM scars MUST appear in Cross-Part Connection Map when paper is integrated
  - PM scars are immutable — no retroactive deletion
  - PM scars are linked from successor papers via "PM-ZCxx-NN (inherited)"

KEY PRINCIPLE (Lexicon Lock v4):
  "ไม่ใช่ Error แต่คือ Phase Misalignment"
  Theory self-repairs through Phase realignment, not through erasing wrong paths

---

23. Atomic ID Naming Convention (NEW v3.3)
============================================

FORMAT: PREFIX-TASKCODE-NUM

PREFIXES (canonical):
  DEF   Definition
  LEM   Lemma
  THM   Theorem
  COR   Corollary
  FIND  Finding
  GAP   Gap (open problem)
  PM    Phase Misalignment (scar)
  CONJ  Conjecture
  OBS   Observation (open)
  CLM   Claim (informal but tracked)

TASKCODE EXAMPLES:
  ZC01..ZC99   Z-Programme paper N
  Z101..Z302   Part B/C foundational machinery
  MB01..MB07   Mind/Barami atomic units
  RN01..RN09   Resolution Note atomic units
  DS01..DS04   DepStab atomic units
  AX01..AX12   Axioms 0-12
  GJ01..GJ02   ε₀ Gift-J cluster
  HxxMACRO     Macro convention PM (e.g., PM-ZC48-MACRO)

NUM: Sequential within (PREFIX, TASKCODE) pair, zero-padded to 2 digits

EXAMPLES:
  THM-ZC54-01     (Theorem 1 of paper ZC54)
  GAP-ZC52-01     (Gap 1 from paper ZC52)
  PM-ZC48-MACRO   (Phase Misalignment about macro in ZC48)
  COR-ZC53-02     (Corollary 2 of paper ZC53)
  FIND-ZC50-01    (Finding 1 of paper ZC50)
  DEF-RN02        (Definition 2 from Resolution Note)
  CLM-AX11-01     (Claim 1 about Axiom 11)

UNIQUENESS:
  Each atomic ID is unique across the entire CRF Complete Edition.
  Never reuse an ID after registration — even if object is Retired-as-stated.

REVISIONS:
  When extending: append suffix -EXT
  When revising: append suffix -REVISED
  When retiring: do not modify ID; add Retired-as-stated row in Master Status

---

24. Multi-Part Architecture (NEW v3.3 — Documentation)
========================================================

CRF Complete Edition is a SINGLE VOLUME stratified across multiple .tex Parts:

  Part A (v17.5) — Parts I-VIII:        Foundations & Early Dynamics
  Part B (v17.5) — Parts IX-XIII:       Algebraic Core & Methodology
  Part C (v17.6) — Parts XIV-XXI:       Methodology & Z-Programme ≤ ZC19
  Part D (v17.6) — Parts XXII-XXVI:     Lie Bridge, α_EM, R_1, Force Hierarchy
  Part E (v17.7) — Parts XXVII-XXX:     Cluster Closures + TLS + Map v17.7
  Part F (v17.8) — Parts XXXI-XXXIV:    ZC41-44 + Mind/Barami + Axiom 11
  Part G (v17.9) — Parts XXXV-XXXVII:   ZC45-49 + Map v17.9
  Part H (v17.10) — Parts XXXVIII-XL:   ZC50-54 + Map v17.10 (NEW May 2026)

PART COUNTER CONVENTION:
  Each new Part .tex begins with:
  \setcounter{part}{N}   % where N+1 = first Part Roman numeral in this file

MACRO PATCH CHAIN (idempotent \providecommand pattern):
  CRF_v17_6_macro_patch.tex
    └ \input by → CRF_v17_7_macro_patch.tex
      └ \input by → CRF_v17_8_macro_patch.tex (if exists)
        └ \input by → CRF_v17_9_macro_patch.tex
          └ \input by → CRF_v17_10_macro_patch.tex (...)

SINGLE VOLUME STRATIFIED RULE (governance lock):
  - Physics stratum + Mind/Barami stratum: SAME volume
  - Cross-references work across both
  - Page numbers continuous
  - One-way dependency: Mind/Barami ref Physics OK; Physics ref Mind NOT OK
  - Forbidden: splitting into 2 separate volumes
  - Forbidden: merging strata such that leakage occurs

INTEGRATION PROTOCOL:
  See CRF Complete Edition Upgrade Protocol v1.0 (separate document)

---

═══════════════════════════════════════════════════════════════════════
APPENDIX: Backward Compatibility Notice
═══════════════════════════════════════════════════════════════════════

Parts A→G compiled under v3.2 are NOT retroactively modified.
They remain governed by v3.2 conventions in their existing forms.

v3.3 applies to:
  - All new ZC papers (ZC50+)
  - Part H (v17.10) and onward
  - Any revised/upgraded versions of existing papers

Where v3.2 and v3.3 differ:
  - v3.3 is the binding standard for new work
  - v3.2 forms in existing Parts are preserved as historical record
  - Migration to v3.3 happens organically as Parts are revised

Lexicon Lock v4 sync exception:
  Old forms ("ความมั่นคงแบบมีเงื่อนไข") in Parts A→G compiled documents
  remain as-is. New papers and revisions MUST use Lexicon Lock v4 forms.

═══════════════════════════════════════════════════════════════════════
END OF STYLE GUIDE v3.3
═══════════════════════════════════════════════════════════════════════
