# CRF Document Style Guide — LaTeX
*Version 3.0 | Central Style Standard for CRF Documents*
*Updated: April 2026 — Extended Governance Layer*

---

## 1. Document Class and Packages

\documentclass[12pt, a4paper]{article}
\usepackage{amsmath, amssymb, amsthm}
\usepackage{geometry}
\usepackage{xcolor}
\usepackage{parskip}
\usepackage{microtype}
\usepackage{hyperref}
\usepackage{tcolorbox}
\usepackage{booktabs}
\usepackage{longtable}   % Required for Master Status Table
\usepackage{array}       % Flexible column types
\usepackage{graphicx}    % NEW v3.0 — for figures
\usepackage{enumitem}    % NEW v3.0 — for controlled lists

\geometry{margin=2.5cm}

---

## 2. Color Palette (Canonical — Do Not Change)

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

## 3. Box Styles (Exactly 4 Types)

\tcbuselibrary{skins}

\newtcolorbox{derivedbox}[1][]{
  colback=softgreen!50, colframe=crfgreen!60,
  fonttitle=\bfseries\color{crfgreen!20!black},
  title={Derived}, #1}

\newtcolorbox{formalbox}[1][]{
  colback=softblue!40, colframe=midblue!60,
  fonttitle=\bfseries\color{deepblue},
  title={Formal}, #1}

\newtcolorbox{openqbox}[1][]{
  colback=softred!30, colframe=loopred!50,
  fonttitle=\bfseries\color{loopred!20!black},
  title={Open}, #1}

\newtcolorbox{keybox}[1][]{
  colback=softgold!50, colframe=physgold!60,
  fonttitle=\bfseries\color{physgold!20!black}, #1}

% Example usage
\begin{derivedbox}
From $\delta$ we derive $P = \delta(\emptyset)$
\end{derivedbox}

---

## 4. Title Structure

\title{%
  \textbf{\color{deepblue}Main Title}\\[0.4em]
  \large Subtitle\\[0.2em]
  \normalsize\color{mutedgray}
  Short description
}
\author{Ougit Jarittum}
\date{April 2026}

---

## 5. Notation Standards

| Symbol | LaTeX | Meaning |
|--------|-------|---------|
| δ | \delta | distinction (primitive) |
| P | P | possibility space |
| P_shared | P_{\mathrm{shared}} | shared possibility space |
| R | \mathcal{R} | resolution event |
| C | \mathcal{C} | constraint |
| M | \mathcal{M} | mind |
| H | H(\mathcal{C}) | entropy of C |
| W | W | awareness |
| D_KL | D_{\mathrm{KL}} | KL divergence |
| θ | \theta | threshold |
| Σ | \Sigma | suffering |
| G | G = \nabla\Pr(s\|\mathcal{C}) | gradient |
| κ | \kappa | material coupling |
| N_eff | N_{\mathrm{eff}} | effective history |
| τ | \tau | collapse time |

Reserved Symbols (NEW v3.0): \Lambda, \Omega, \mathbb{Q}, \mathbb{T}

---

## 6. Document Structure Rules

1. Every document must have \begin{abstract} before \tableofcontents
2. Each section begins with comment separator %===...===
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

9. Governance Note (NEW v3.0):

% Governance Note: This document follows CRF Style Guide v3.0

---

## 7. Master Status Table

- Use longtable for >15 rows
- \arraystretch ≤ 1.4
- Wrap with {\small ...}
- Must include \endfirsthead, \endhead, \endfoot, \endlastfoot
- NEW v3.0: If >50 rows → split into thematic subtables

---

## 8. Short Table Format (≤15 rows)

\renewcommand{\arraystretch}{1.4}
\begin{tabular}{p{5.5cm}p{2.5cm}p{4cm}}
\toprule
\textbf{Result} & \textbf{Status} & \textbf{Note} \\
\midrule
... & Derived & ... \\
... & Open & ... \\
\bottomrule
\end{tabular}

---

## 9. Status Vocabulary

Derived, Declared, Theorem, Hypothesis, Open, Partially closed, Pathway open, Watching, Ansatz, Closed  
NEW v3.0: Deprecated, Superseded

---

## 10. Prohibitions

- No claim "Derived" if actually Ansatz
- No new axioms outside cascade
- No bold in main text except box titles
- No missing \tableofcontents
- No single compile run
- No tabular for Master Status Table
- No \arraystretch > 1.4 in long tables
- No new box styles without governance approval
- No alteration of closing sentence format

---

## 11. Compile Command

pdflatex -interaction=nonstopmode filename.tex
pdflatex -interaction=nonstopmode filename.tex

---

## 12. Quick Diagnostic

1. No blank page before Master Status Table
2. All rows present at table end
3. Head repeats correctly on new pages
4. No column overflow warnings

NEW v3.0: style_check.py script for automated validation

---

## 13. Change Management (NEW v3.0)

- All changes logged in Change Log
- Increment version number
- Governance approval required
- Minor fixes → v3.x
- Major changes → v4.0

---

## 14. Example Document Template (NEW v3.0)

\documentclass{article}
\input{CRF_Style_v3.tex}

\begin{document}
\title{...}
\author{Ougit Jarittum}
\date{April 2026}
\maketitle

\begin{abstract}
Existing abstract...
New abstract addition...
\end{abstract}

\tableofcontents

%=== Section Separator ===
\section{Core Definitions}

\begin{formalbox}
Definition: $\delta$ as primitive distinction
\end{formalbox}

%=== Section Separator ===
\section{Master Status Table}
... (use longtable template)

\bigskip
\begin{center}
\textit{...poetic closing sentence...}
\end{center}

% Governance Note
% This document follows CRF Style Guide v3.0
\end{document}

---

## 15. References

CRF_Session5.pdf, CRF_Session6.pdf, CRF_Identity.pdf, CRF_Nirvana.pdf  
Governance Layer: Update Protocol, CMIP v1.1, Style Guide v3.0