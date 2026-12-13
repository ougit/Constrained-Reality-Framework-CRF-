CRF Document Style Guide — LaTeX
Version 3.2 | Central Style + Error Prevention + Governance
Updated: April 2026 — v3.2: Blank Page Prevention + Table Overflow Fix + Equation Width Rules

CHANGE LOG v3.1 → v3.2
========================
Root causes identified from CRF_Complete_v15 build (April 2026):

BUG-01 (BLANK PAGES): หน้าว่างที่ p.112, p.121, p.125
  Root cause: longtable + breakable tcolorbox สร้าง internal \clearpage ที่ไม่ได้ตั้งใจ
              เมื่อ table/box ท้ายหน้าพอดี LaTeX จะขึ้นหน้าใหม่และทิ้งหน้าว่างก่อน \part
  Fix applied: เพิ่ม \vspace{-\parskip} หลัง longtable ขนาดใหญ่
               ใช้ \needspace{3\baselineskip} ก่อน section headings ใหม่

BUG-02 (TABLE OVERFLOW): หน้า 126 "Complete Master System Status" ล้นกระดาษ
  Root cause: ใช้ tabular (ธรรมดา) กับ \arraystretch{1.7} สำหรับ table ที่มี >15 rows
              tabular ไม่มี page break → เนื้อหาล้นออกนอกหน้า ถูก clip
  Fix applied: เปลี่ยนเป็น longtable + \small + \arraystretch{1.30}
               เพิ่ม \endfirsthead, \endhead, \endfoot, \endlastfoot headers ครบถ้วน

BUG-03 (OVERFULL HBOX): equation chains ยาวล้นขอบ (198pt, 97pt, 55pt)
  Root cause: display math [\[ ... \]] ใส่ chain equations ยาวในบรรทัดเดียว
              เช่น \delta \to P \to D_KL \to \theta \to ... \to d_s=3 ใน 1 บรรทัด
  Fix applied: แตกเป็น align* หรือ multiple \[ \] blocks
               ใช้ \\ line break ภายใน equation environment

BUG-04 (OVERFULL HBOX): table column overflow (20pt)
  Root cause: column spec p{Xcm} กำหนด width รวมเกิน textwidth (16.5cm สำหรับ margin 2.5cm)
  Fix applied: ผลรวม column widths ≤ 12.5 cm สำหรับ 3 columns, ≤ 11.5 cm สำหรับ 4 columns
               ครอบด้วย {\small ...} เพื่อลด effective width requirement

---

1. Document Class and Packages
================================

\documentclass[12pt, a4paper]{article}
\usepackage{amsmath, amssymb, amsthm}
\usepackage{geometry}
\usepackage{xcolor}
\usepackage{parskip}
\usepackage[protrusion=false,expansion=false]{microtype}
\usepackage{hyperref}
\usepackage{tcolorbox}
\usepackage{booktabs}
\usepackage{longtable}   % Required for ALL tables >15 rows
\usepackage{array}       % Flexible column types
\usepackage{graphicx}    % Figures
\usepackage{enumitem}    % Controlled lists
\usepackage{needspace}   % NEW v3.2: prevent orphan section headings
\geometry{margin=2.5cm}

TEXTWIDTH = 16.5 cm (margin 2.5cm each side on A4)
MAX COLUMN SUM:
  3 columns → ≤ 12.5 cm total
  4 columns → ≤ 11.5 cm total
  5 columns → ≤ 10.5 cm total

v3.1: longtable บังคับใช้สำหรับ table >15 rows และต้องมีครบ 4 headers
v3.1: arraystretch ≤1.35 สำหรับ longtable, ≤1.4 สำหรับ tabular
NEW v3.2: ต้อง import \usepackage{needspace} เสมอ
NEW v3.2: ห้ามใช้ tabular สำหรับ table >15 rows ไม่ว่าจะมีเหตุผลใดก็ตาม

---

2. Color Palette (Canonical — Do Not Change)
=============================================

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

---

3. Box Styles (Exactly 4 Types)
=================================

\tcbuselibrary{skins, breakable}   % NEW v3.2: เพิ่ม breakable เสมอ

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

NOTE v3.2 (BUG-01 prevention):
  breakable boxes ที่ท้ายหน้า อาจสร้างหน้าว่างถ้า box พอดีพอดีกับหน้า
  ถ้าพบหน้าว่าง ให้เพิ่ม \vspace{-6pt} ก่อน box นั้น หรือใช้ \needspace{8\baselineskip}

---

4. Title Structure
===================

\title{%
  \textbf{\color{deepblue}Main Title}\\[0.4em]
  \large Subtitle\\[0.2em]
  \normalsize\color{mutedgray}
  Short description — ≤ 2 lines เท่านั้น
}
\author{Ougit Jarittum}
\date{April 2026}

v3.1: ห้ามใส่ filename (CRF_xxx) ใน section heading
NEW v3.2: abstract paragraphs ≤ 3 lines ต่อ paragraph เพื่อป้องกัน overfull
          ถ้า abstract paragraph ยาวเกิน 200 chars ต้องตัดย่อ

---

5. Notation Standards
======================

| Symbol   | LaTeX                     | Meaning              |
|----------|---------------------------|----------------------|
| δ        | \delta                    | distinction          |
| P        | P                         | possibility space    |
| R        | \mathcal{R}               | resolution event     |
| C        | \mathcal{C}               | constraint           |
| M        | \mathcal{M}               | mind                 |
| H        | H(\mathcal{C})            | entropy              |
| W        | W                         | awareness            |
| DKL      | D_{\mathrm{KL}}           | KL divergence        |
| θ        | \theta                    | threshold            |
| Σ        | \Sigma                    | suffering            |
| G        | G = \nabla\Pr(s|\mathcal{C}) | gradient          |
| κ        | \kappa                    | material coupling    |
| Neff     | N_{\mathrm{eff}}          | effective history    |
| τ        | \tau                      | collapse time        |
| ds       | d_s                       | spectral dimension   |
| eps0     | \varepsilon_0             | instability floor    |
| G_univ   | \mathcal{G}               | universal coupling   |
| lambda2  | \lambda_2                 | Fiedler value        |
| Tavg     | T_{\!\text{avg}}          | mean inter-event time|

Reserved Symbols: \Lambda, \Omega, \mathbb{Q}, \mathbb{T}

v3.1: Identifier ใน table ต้องย่อถ้าเกิน 3.0 cm
NEW v3.2: Source column ใน Master Status Table ให้ใช้ abbreviated names ≤ 18 chars
          เช่น CRF\_MasterSystem\_final → CRF\_MSys\_final

---

6. Document Structure Rules
=============================

1. Abstract ก่อน TOC
2. Section separator comments (%%=====)
3. Derived results → derivedbox
4. Formal definitions → formalbox
5. Open gaps → openqbox
6. Key concepts → keybox
7. Only 4 box types allowed
8. Closing sentence format:

\bigskip
\begin{center}
\textit{...poetic closing sentence...}
\end{center}

9. Governance Note:
% Governance Note: This document follows CUIP v1.1 and CRF Style Guide v3.2

NEW v3.2 (BUG-01 prevention): ก่อน \part{} ใหม่ใน multi-part documents
ให้ตรวจว่าไม่มี longtable หรือ breakable box ที่จบในหน้าก่อนหน้านั้นพอดี
ถ้าจำเป็นให้ใช้:
  \vspace{1ex}   % ดัน content ออกจากขอบล่างหน้า

---

7. Master Status Table (CRITICAL — READ BEFORE BUILDING)
=========================================================

MANDATORY FORMAT (v3.2):

{\small                              % ← ต้องมีเสมอ
\setlength{\LTpre}{4pt}
\setlength{\LTpost}{4pt}
\renewcommand{\arraystretch}{1.30}   % ← ≤1.35 เสมอ
\begin{longtable}{>{\raggedright\arraybackslash}p{7.2cm}
                  >{\centering\arraybackslash}p{2.2cm}
                  >{\raggedright\arraybackslash}p{3.3cm}}
\toprule
\textbf{Result} & \textbf{Status} & \textbf{Source} \\
\midrule
\endfirsthead
\multicolumn{3}{l}{\small\textit{(continued)}} \\[4pt]
\toprule
\textbf{Result} & \textbf{Status} & \textbf{Source} \\
\midrule
\endhead
\midrule
\multicolumn{3}{r}{\small\textit{(continues)}} \\
\endfoot
\bottomrule
\endlastfoot
... rows ...
\end{longtable}
}

RULES (updated v3.2):
- ใช้ longtable สำหรับ >15 rows — ห้ามใช้ tabular ไม่ว่าอะไรก็ตาม (BUG-02)
- \arraystretch ≤ 1.35 เสมอ — ห้าม 1.7 หรือมากกว่า
- ครอบด้วย {\small ...} เสมอ
- ต้องมีครบ 4 headers: \endfirsthead, \endhead, \endfoot, \endlastfoot
- ถ้า >50 rows → split into thematic subtables with \midrule + label rows
- ห้าม duplicate rows
- Overfull tolerance: 0 pt (ไม่ยอมรับ overfull ใดๆ ใน table)
- Source column ≤ 18 chars (ย่อถ้าเกิน)

NEW v3.2 ANTI-PATTERN (BUG-02):
  ❌ WRONG:
    \begin{center}
    \renewcommand{\arraystretch}{1.7}
    \begin{tabular}{p{6cm}p{2.5cm}p{1.5cm}}
    ...many rows...
    \end{tabular}
    \end{center}

  ✓ CORRECT:
    {\small
    \renewcommand{\arraystretch}{1.30}
    \begin{longtable}{...}
    \endfirsthead ... \endlastfoot
    ...rows...
    \end{longtable}
    }

---

8. Short Table Format (≤15 rows)
==================================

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

v3.1: ใช้ column width preset, ผลรวม ≤ 12.5 cm (3 cols), ≤ 11.5 cm (4 cols)
NEW v3.2: ครอบด้วย {\small ...} เสมอแม้ table เล็ก
          column ที่มี math expressions ยาว ให้ใช้ p{Xcm} ไม่ใช่ l หรือ r

---

9. Status Vocabulary
=====================

Derived, Declared, Theorem, Hypothesis, Open, Partially closed,
Pathway open, Watching, Ansatz, Closed, Deprecated, Superseded,
Candidate, Confirmed, Prediction, Analysis, Complete

NEW v3.2: เพิ่ม "Candidate" (empirical identity, gap <5%, not yet proved formally)
          เพิ่ม "Confirmed" (simulation/measurement, multiple seeds)
          เพิ่ม "Prediction" (zero-parameter prediction, testable externally)

---

10. Prohibitions
=================

- No claim "Derived" if actually Ansatz
- No new axioms outside cascade
- No bold in main text except box titles
- No missing \tableofcontents
- No single compile run (always 2 passes)
- No tabular for Master Status Table (use longtable)
- No \arraystretch >1.40 in any table
- No new box styles without governance approval
- No alteration of closing sentence format
- v3.1: ห้ามละ Governance Note, ห้ามลบ section เดิม
- NEW v3.2: ห้ามใส่ equation chain ยาวในบรรทัดเดียวโดยไม่ split (BUG-03)
- NEW v3.2: ห้ามใช้ tabular สำหรับ >15 rows ไม่ว่ากรณีใด (BUG-02)
- NEW v3.2: ห้ามใช้ \arraystretch >1.40 สำหรับ table ใดๆ (BUG-02)
- NEW v3.2: ห้ามเขียน abstract paragraph ที่ยาวกว่า 3 บรรทัด ต่อ item (BUG-03)
- NEW v3.2: ห้าม column sum > 12.5 cm สำหรับ 3-column table (BUG-04)

---

11. Equation Rules (EXPANDED v3.2)
=====================================

v3.1:
- สมการยาวต้องใช้ split environment หรือแยกเป็นหลาย display equations
- ใช้ {\small ...} ครอบสมการที่ยาว
- Kerr metric → ต้องใช้ split + {\small}
- Chain equations → ต้อง split หลายบรรทัด

NEW v3.2 (BUG-03 prevention):

RULE EQ-1: Chain equation ที่มี ≥ 5 arrows (\to) ต้องแตกเป็น 2+ บรรทัด
  ❌ WRONG:
    \[ \delta \to P \to C \to D_{\rm KL} \to \theta \to R \to \Phi \to {\rm SO(3)} \to d_s=3 \]

  ✓ CORRECT:
    \begin{align*}
      \delta \to P \to C \to D_{\rm KL} &\to \theta \to R\\
      &\to \Phi \to {\rm SO(3)} \to d_s=3
    \end{align*}

RULE EQ-2: equation ที่มีทั้ง LHS และ gap annotation (\quad text) ในบรรทัดเดียว
ให้แยก gap annotation ออกเป็นบรรทัดที่สอง หรือลบ \qquad ออก:
  ❌ WRONG:
    \[ \beta = 3\ln 2/D_0 = 2.21211 \qquad (\text{gap }0.0006\%) \qquad \Delta\beta = 1/\ln 2 \quad (\text{exact}) \]

  ✓ CORRECT:
    \[ \beta = \frac{3\ln 2}{D_0} = 2.21211 \quad (\text{gap }0.0006\%) \]
    \[ \Delta\beta = \beta_{\rm geo}-\beta_{\rm pre} = \frac{1}{\ln 2} \quad (\text{exact}) \]

RULE EQ-3: display math ใน tcolorbox/formalbox/derivedbox มี effective width แคบกว่าปกติ
เนื่องจาก box margins ทำให้ textwidth ลดลง ~1 cm
→ ถ้าสมการยาวใกล้ขอบ ต้องใช้ {\small ...} ครอบ หรือใช้ aligned environment

RULE EQ-4: \text{...} ใน math mode ที่มีหลายคำต้องระวัง — LaTeX ไม่ wrap text ใน math mode
→ ถ้า \text{...} ยาวกว่า 20 ตัวอักษร ให้ตัดเป็น 2 \text{} บนสอง alignment rows

OVERFULL THRESHOLD (v3.2):
  ≤ 5pt  = acceptable (minor, ignore)
  6–10pt = warning (document and fix if possible)
  >10pt  = MUST FIX before release

---

12. Blank Page Prevention (NEW v3.2)
======================================

Root cause (BUG-01): LaTeX's internal float/table page-breaking mechanism จะสร้าง
หน้าว่างในกรณีต่อไปนี้:
  (a) longtable ที่จบพอดีกับขอบล่างหน้า → LaTeX เพิ่มหน้าว่างก่อน section ถัดไป
  (b) breakable tcolorbox ที่ break ที่ท้ายหน้า → ทิ้ง vertical space เกิน
  (c) \part{} ที่ตามหลัง longtable โดยตรง

PREVENTION CHECKLIST:
  □ หลัง longtable ขนาดใหญ่ ให้เพิ่ม \vspace{-\parskip} หรือ \vspace{-6pt}
  □ ก่อน \part{} ใหม่ ตรวจว่าหน้าก่อนหน้าไม่มี floating content ค้างอยู่
  □ ถ้าพบหน้าว่าง ให้ใช้ \vspace{Xpt} หรือ \enlargethispage{\baselineskip} ในหน้าก่อนหน้า
  □ ห้ามใช้ \clearpage ระหว่าง parts เว้นแต่จำเป็น

DIAGNOSTIC: ถ้าเห็นหน้าว่างหลัง compile
  1. เปิด .log file และหา "Empty page" หรือดู page count
  2. ตรวจสอบว่า longtable หรือ tcolorbox ใดอยู่ก่อนหน้าว่างนั้น
  3. เพิ่ม \vspace{-\parskip} ทันทีหลัง \end{longtable} หรือ \end{tcolorbox}

---

13. Compile Command and Verification
======================================

# Standard compile (always 2 passes):
pdflatex -interaction=nonstopmode filename.tex
pdflatex -interaction=nonstopmode filename.tex

# Check overfull (must fix if >10pt):
grep "too wide" filename.log | sort -t'(' -k2 -rn | head -20

# Check blank pages:
grep "Empty page\|Overfull.*vbox" filename.log

# Check errors:
grep "^!" filename.log

---

14. Quick Diagnostic Checklist (UPDATED v3.2)
==============================================

After every compile:
  □ No blank pages (check visually in PDF)
  □ All table rows present (no content clipped)
  □ No overfull hbox >10pt in log
  □ longtable headers repeat correctly on new pages
  □ No ! Error in log
  □ PDF size ≥ baseline
  □ Abstract paragraphs not overflowing margins
  □ All equation chains wrapped to ≤ line width
  □ Column sums within limits (3-col ≤12.5cm, 4-col ≤11.5cm)

v3.1: baseline metrics + reverse test ต้องผ่าน
NEW v3.2: blank page check เป็น mandatory step ในทุก compile cycle

---

15. Change Management
======================

- All changes logged in this Change Log section
- Increment version: minor fixes → v3.x, major restructure → v4.0
- Governance approval required for Section changes

VERSION HISTORY:
  v3.0 (April 2026): Initial style + box types + table rules
  v3.1 (April 2026): longtable mandatory, equation split rules, governance note
  v3.2 (April 2026): Blank page prevention (BUG-01), table overflow fix (BUG-02),
                      equation chain width rules (BUG-03), column sum limits (BUG-04),
                      {\small} mandatory for all tables, \needspace package added,
                      expanded status vocabulary, overfull threshold policy

---

16. Column Width Quick Reference (NEW v3.2)
============================================

Textwidth = 16.5 cm (with geometry margin=2.5cm, A4)
Inside tcolorbox: effective textwidth ≈ 15.0 cm

SAFE PRESETS:

2-column tables:
  {p{9cm}p{5cm}}          = 14.0 cm total ✓
  {p{8cm}p{6cm}}          = 14.0 cm total ✓

3-column tables:
  {p{7cm}p{3cm}p{2cm}}    = 12.0 cm total ✓
  {p{6cm}p{4cm}p{2cm}}    = 12.0 cm total ✓
  {p{5.5cm}p{3cm}p{3cm}}  = 11.5 cm total ✓

4-column tables:
  {p{5cm}p{3cm}p{2cm}p{1.5cm}}   = 11.5 cm total ✓
  {p{4cm}p{3cm}p{2cm}p{2cm}}     = 11.0 cm total ✓

5-column tables:
  {p{3.5cm}p{2.5cm}p{2cm}p{2cm}p{1cm}} = 11.0 cm total ✓
  → ครอบด้วย {\small} เสมอ

Master Status Table (longtable, 3-col):
  {>{\raggedright}p{7.2cm}
   >{\centering}p{2.2cm}
   >{\raggedright}p{3.3cm}}       = 12.7 cm ✓ (standard)

---

17. Example Document Template (UPDATED v3.2)
=============================================

\documentclass[12pt, a4paper]{article}
\usepackage{amsmath, amssymb, amsthm}
\usepackage{geometry}
\usepackage{xcolor}
\usepackage{parskip}
\usepackage[protrusion=false,expansion=false]{microtype}
\usepackage{hyperref}
\usepackage{tcolorbox}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{array}
\usepackage{needspace}      % NEW v3.2
\geometry{margin=2.5cm}

% [color definitions here]
% [box definitions with breakable]

\begin{document}
% Governance Note: This document follows CUIP v1.1 and CRF Style Guide v3.2

\title{...}
\author{Ougit Jarittum}
\date{April 2026}
\maketitle

\begin{abstract}
% Keep each paragraph ≤ 3 lines (NEW v3.2)
...
\end{abstract}

\tableofcontents
\newpage

%=== Section Separator ===
\section{Core Definitions}

\begin{formalbox}
Definition: $\delta$ as primitive distinction
\end{formalbox}

%=== Long equation example (NEW v3.2) ===
% CORRECT: split chain into multiple lines
\begin{align*}
  \delta \to P \to C &\to D_{\rm KL} \to \theta\\
  &\to R \to \Phi \to {\rm SO(3)} \to d_s=3
\end{align*}

%=== Master Status Table example ===
\section{Status}
{\small
\setlength{\LTpre}{4pt}
\setlength{\LTpost}{4pt}
\renewcommand{\arraystretch}{1.30}
\begin{longtable}{>{\raggedright\arraybackslash}p{7.2cm}
                  >{\centering\arraybackslash}p{2.2cm}
                  >{\raggedright\arraybackslash}p{3.3cm}}
\toprule
\textbf{Result} & \textbf{Status} & \textbf{Source} \\
\midrule
\endfirsthead
\multicolumn{3}{l}{\small\textit{(continued)}} \\[4pt]
\toprule
\textbf{Result} & \textbf{Status} & \textbf{Source} \\
\midrule
\endhead
\midrule
\multicolumn{3}{r}{\small\textit{(continues)}} \\
\endfoot
\bottomrule
\endlastfoot
$d_s=3$ confirmed & Confirmed & V20.3 \\
\end{longtable}
}

\bigskip
\begin{center}
\textit{...poetic closing sentence...}
\end{center}

% Governance Note: This document follows CUIP v1.1 and CRF Style Guide v3.2
\end{document}
