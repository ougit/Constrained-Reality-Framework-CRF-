# CRF Document Style Guide LaTeX
*สำหรับ AI ตัวอื่นที่จะสร้าง document ในชุด CRF*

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
\date{March 2026}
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

## 7. Status Table Format

```latex
\begin{center}
\renewcommand{\arraystretch}{1.8}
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

## 8. Status Vocabulary

| คำ | ความหมาย |
|----|----------|
| **Derived** | prove ได้จาก axioms |
| **Hypothesis** | consistent แต่ยังไม่ formal proof |
| **Open** | ยังไม่ได้ derive, gap ที่ต้องแก้ |
| **Watching** | interesting แต่ยังไม่ใช่ CRF claim |
| **Ansatz** | consistent แต่ไม่ได้ derive |
| **Closed** | ปิดแล้วใน session นี้ |

---

## 9. สิ่งที่ห้ามทำ

- ห้าม claim "Derived" ถ้าจริงๆ เป็น Ansatz
- ห้ามเพิ่ม axiom ใหม่โดยไม่มีใน cascade
- ห้ามใช้ bold ใน main text นอกจากใน box title
- ห้ามลืม `\tableofcontents`
- ห้าม compile รอบเดียว

---

## 10. Compile Command

```bash
pdflatex -interaction=nonstopmode filename.tex
pdflatex -interaction=nonstopmode filename.tex
# run สองรอบเสมอ เพื่อ fix cross-references
```

---

## 11. ตัวอย่าง Document สมบูรณ์

ดู CRF_Session5.pdf, CRF_Session6.pdf, CRF_Identity.pdf, CRF_Nirvana.pdf เป็น reference

