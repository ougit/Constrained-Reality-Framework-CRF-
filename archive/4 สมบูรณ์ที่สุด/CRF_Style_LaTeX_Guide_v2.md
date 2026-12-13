# CRF Document Style Guide — LaTeX
*Version 2.0 | สำหรับ AI ตัวอื่นที่จะสร้าง document ในชุด CRF*
*Updated: April 2026 — แก้ปัญหา Master Status Table ล้นหน้า*

---

## 1. Document Class และ Packages

```latex
\documentclass[12pt, a4paper]{article}
\usepackage{amsmath, amssymb, amsthm}
\usepackage{geometry}
\usepackage{xcolor}
\usepackage{parskip}
\usepackage{microtype}
\usepackage{hyperref}
\usepackage{tcolorbox}
\usepackage{booktabs}
\usepackage{longtable}   % NEW v2.0 — จำเป็นสำหรับ Master Status Table
\usepackage{array}       % NEW v2.0 — สำหรับ column type ที่ยืดหยุ่น

\geometry{margin=2.5cm}
```

---

## 2. Color Palette (ห้ามเปลี่ยน)

```latex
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
```

---

## 3. Box Styles (4 ชนิดเท่านั้น)

```latex
\tcbuselibrary{skins}

% สำหรับผลที่ derive ได้แล้ว
\newtcolorbox{derivedbox}[1][]{
  colback=softgreen!50, colframe=crfgreen!60,
  fonttitle=\bfseries\color{crfgreen!20!black},
  title={Derived}, #1}

% สำหรับ formal statements / definitions
\newtcolorbox{formalbox}[1][]{
  colback=softblue!40, colframe=midblue!60,
  fonttitle=\bfseries\color{deepblue},
  title={Formal}, #1}

% สำหรับ open questions / gaps
\newtcolorbox{openqbox}[1][]{
  colback=softred!30, colframe=loopred!50,
  fonttitle=\bfseries\color{loopred!20!black},
  title={Open}, #1}

% สำหรับ key concepts / summaries
\newtcolorbox{keybox}[1][]{
  colback=softgold!50, colframe=physgold!60,
  fonttitle=\bfseries\color{physgold!20!black}, #1}
```

---

## 4. Title Structure

```latex
\title{%
  \textbf{\color{deepblue}ชื่อหลัก}\\[0.4em]
  \large ชื่อรอง\\[0.2em]
  \normalsize\color{mutedgray}
  คำบรรยายสั้น
}
\author{Ougit Jarittum}
\date{April 2026}
```

---

## 5. Notation Standards

| Symbol | LaTeX | ความหมาย |
|--------|-------|----------|
| δ | `\delta` | distinction (primitive) |
| P | `P` | possibility space |
| P_shared | `P_{\mathrm{shared}}` | shared possibility space |
| R | `\mathcal{R}` | resolution event |
| C | `\mathcal{C}` | constraint |
| M | `\mathcal{M}` | mind |
| H | `H(\mathcal{C})` | entropy of C |
| W | `W` | awareness |
| D_KL | `D_{\mathrm{KL}}` | KL divergence |
| θ | `\theta` | threshold |
| Σ | `\Sigma` | suffering |
| G | `G = \nabla\Pr(s\|\mathcal{C})` | gradient |
| κ | `\kappa` | material coupling |
| N_eff | `N_{\mathrm{eff}}` | effective history |
| τ | `\tau` | collapse time |

---

## 6. Document Structure Rules

1. ทุก document ต้องมี `\begin{abstract}` ก่อน `\tableofcontents`
2. ทุก section ขึ้นต้นด้วย comment separator `%===...===`
3. ผลที่ derived ใช้ `derivedbox` เสมอ
4. ผลที่เป็น formal definition ใช้ `formalbox`
5. gap / open items ใช้ `openqbox`
6. key concepts ใช้ `keybox`
7. ห้ามใช้ box อื่นนอกจาก 4 ชนิดนี้
8. ประโยคสุดท้ายของทุก document ต้องเป็น:

```latex
\bigskip
\begin{center}
\textit{...poetic closing sentence...}
\end{center}
```

---

## 7. Master Status Table — แก้ไขใหม่ทั้งหมด (v2.0)

### ปัญหาจาก v1 (CRF_Complete_v11)

- ใช้ `tabular` ธรรมดา → table ไม่สามารถแบ่งข้ามหน้าได้
- `\arraystretch{1.8}` สูงเกินไปสำหรับ table ที่มี 30+ แถว
- ผลคือ: หน้าว่าง 1 หน้า + ข้อมูลท้าย table หายไปจากหน้ากระดาษ

### Template ที่ถูกต้อง (ใช้ `longtable`)

```latex
%===================================================
\section{Master Status Table}
%===================================================

{\small  % ลดขนาดตัวอักษรเล็กน้อยเพื่อให้ fit
\setlength{\LTpre}{6pt}
\setlength{\LTpost}{6pt}
\renewcommand{\arraystretch}{1.35}  % ลดจาก 1.8 → 1.35

\begin{longtable}{>{\raggedright\arraybackslash}p{6.5cm}
                  >{\centering\arraybackslash}p{2.8cm}
                  >{\raggedright\arraybackslash}p{4.5cm}}

\toprule
\textbf{Result} & \textbf{Status} & \textbf{Note} \\
\midrule
\endfirsthead   % หัว table สำหรับหน้าแรก

\multicolumn{3}{l}{\small\textit{(continued from previous page)}} \\[4pt]
\toprule
\textbf{Result} & \textbf{Status} & \textbf{Note} \\
\midrule
\endhead        % หัว table สำหรับหน้าต่อๆ ไป

\midrule
\multicolumn{3}{r}{\small\textit{(continued on next page)}} \\
\endfoot        % footer ระหว่างหน้า

\bottomrule
\endlastfoot    % footer หน้าสุดท้าย

% === แถวข้อมูล ===
$\delta$ as Indefinable Primitive & Declared & Session 10 \\
$P = \delta(\emptyset)$ & Derived & Sessions 1--3 \\
% ... เพิ่มแถวต่อไปตามปกติ

\end{longtable}
}  % ปิด \small
```

### กฎสำคัญสำหรับ Status Table

- ใช้ `longtable` เสมอ ห้ามใช้ `tabular` สำหรับ table ที่มีมากกว่า 15 แถว
- `\arraystretch` ต้องไม่เกิน **1.4** สำหรับ table ยาว
- ครอบด้วย `{\small ... }` เพื่อควบคุม font size
- ต้องกำหนด `\endfirsthead`, `\endhead`, `\endfoot`, `\endlastfoot` ครบทุกอัน
- Column width รวมกัน **ไม่เกิน** `\textwidth - 2\tabcolsep` ≈ 13.5 cm (สำหรับ margin 2.5cm)

---

## 8. Short Table Format (≤ 15 แถว)

สำหรับ table สั้นที่ไม่ต้องแบ่งหน้า ยังใช้ format เดิมได้ แต่ลด `\arraystretch`:

```latex
\begin{center}
\renewcommand{\arraystretch}{1.4}  % ลดจาก 1.8
\begin{tabular}{p{5.5cm}p{2.5cm}p{4cm}}
\toprule
\textbf{Result} & \textbf{Status} & \textbf{Note} \\
\midrule
... & Derived & ... \\
... & Open & ... \\
\bottomrule
\end{tabular}
\end{center}
```

---

## 9. Status Vocabulary

| คำ | ความหมาย |
|----|----------|
| **Derived** | prove ได้จาก axioms |
| **Declared** | ประกาศเป็น primitive ไม่ต้อง prove |
| **Theorem** | derived ผ่าน external theorem (เช่น Gleason) |
| **Hypothesis** | consistent แต่ยังไม่ formal proof |
| **Open** | ยังไม่ได้ derive, gap ที่ต้องแก้ |
| **Partially closed** | derive บางส่วน, เหลือ edge case |
| **Pathway open** | มี procedure แต่ยังไม่ numerical match |
| **Watching** | interesting แต่ยังไม่ใช่ CRF claim |
| **Ansatz** | consistent แต่ไม่ได้ derive |
| **Closed** | ปิดแล้วใน session นี้ |

*(เพิ่ม Declared, Theorem, Partially closed, Pathway open จาก v1 — ตรงกับการใช้จริงใน v11)*

---

## 10. สิ่งที่ห้ามทำ

- ห้าม claim "Derived" ถ้าจริงๆ เป็น Ansatz
- ห้ามเพิ่ม axiom ใหม่โดยไม่มีใน cascade
- ห้ามใช้ bold ใน main text นอกจากใน box title
- ห้ามลืม `\tableofcontents`
- ห้าม compile รอบเดียว
- **ห้ามใช้ `tabular` สำหรับ Master Status Table** (ต้องใช้ `longtable`)
- **ห้ามใช้ `\arraystretch` เกิน 1.4 ใน table ยาว**

---

## 11. Compile Command

```bash
pdflatex -interaction=nonstopmode filename.tex
pdflatex -interaction=nonstopmode filename.tex
# run สองรอบเสมอ เพื่อ fix cross-references และ longtable pagination
```

> **หมายเหตุ:** `longtable` ต้องการ compile สองรอบเพื่อคำนวณ page break ให้ถูกต้อง — ซึ่งตรงกับ workflow เดิมพอดี

---

## 12. Quick Diagnostic — ก่อน submit ทุกครั้ง

ตรวจสอบสิ่งเหล่านี้หลัง compile:

1. **ไม่มีหน้าว่างก่อน Master Status Table** — ถ้ามี แสดงว่า table ยังใหญ่เกิน ให้ลด `\arraystretch` อีก หรือลด font เป็น `\footnotesize`
2. **ข้อมูลแถวท้าย table ครบ** — เลื่อนไปหน้าสุดท้ายของ table แล้วตรวจนับแถว
3. **หัว table ซ้ำบนหน้าใหม่** — longtable ควรแสดง "continued from previous page" อัตโนมัติ
4. **Column ไม่ล้น margin** — ตรวจดู overfull \hbox warning ใน log

---

## 13. ตัวอย่าง Document สมบูรณ์

ดู CRF_Session5.pdf, CRF_Session6.pdf, CRF_Identity.pdf, CRF_Nirvana.pdf เป็น reference

---

*v2.0 changes: added `longtable` + `array` packages; replaced Status Table template; reduced `\arraystretch` limit; expanded Status Vocabulary; added Quick Diagnostic checklist.*
