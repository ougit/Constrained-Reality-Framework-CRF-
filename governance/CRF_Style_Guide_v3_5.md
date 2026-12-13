CRF Document Style Guide — LaTeX / XeLaTeX
Version 3.5 | Discovery Memory Layer + Failure Topology + Closing Tone Diversity
Updated: May 2026

═══════════════════════════════════════════════════════════════════════
CHANGE LOG v3.4 → v3.5
═══════════════════════════════════════════════════════════════════════

Root motivation (May 2026):
  Dual Shadow Council session (CRF Council + GPT Council) identified
  that ZC papers excel at Mathematics Memory (Atomic Registry, proofs)
  and Failure Memory (PM scars) but lack a dedicated home for
  Intuition Memory — the pre-proof observation that cannot be
  reconstructed after the fact.
  v3.5 adds the Discovery Memory Layer and three companion style upgrades.

CHANGES IN v3.5:

UPG-20 (DISCOVERY MEMORY LAYER — NEW):
  Every paper header must include a %% Discovery origin: field.
  Optional promotion to Discovery Note block in Background section.
  Source-only by default; appears in PDF only if promoted.
  See Section 28.

UPG-21 (FAILURE TOPOLOGY PATTERN TYPES — NEW):
  PM scar rows in Master Status Table and Atomic Registry now carry
  a pattern type tag chosen from a canonical 7-type vocabulary.
  Enables cross-paper PM clustering as the programme grows.
  See Section 22 (extended).

UPG-22 (CLOSING TONE DIVERSITY — NEW):
  Three canonical closing tones replace the single poetic template:
    Tone A — Triumphant (gap fully closed)
    Tone B — Contemplative (partial / bridge paper)
    Tone C — Austere (synthesis — equation only, no prose)
  See Section 29 (new).

UPG-23 (REFRAME MARKER — NEW OPTIONAL BLOCK):
  Optional derivedbox after Atomic Registry to mark the moment a
  proof direction changed. Reserve for genuinely surprising reframes
  (ZC34, ZC69, ZC71 precedents).
  See Section 30 (new).

═══════════════════════════════════════════════════════════════════════

CHANGE LOG v3.3 → v3.4
═══════════════════════════════════════════════════════════════════════

Root motivation (May 2026):
  v3.3 ถูก lock หลัง Part H integration และ ZC50-54
  ZC63–71 introduce box types ใหม่, Extended PWA protocols (PWA-7..PWA-9),
  และ additional styles ที่ปรากฏใน ZC paper เก่าๆ ที่ต้องการ recover

CHANGES IN v3.4:

UPG-12 (NEW BOX TYPES — ZC65+):
  Added 3 optional specialist boxes used from ZC65 onward:
    - giftbox       (Gift findings — extraordinary precision identities)
    - nobelbox      (Nobel-table / falsification signatures)
    - predbox       (Predictions — four-tier Tier-1..Tier-4 classifications)
  These are OPTIONAL (not mandatory for all ZC papers).
  Each has specific activation criteria (see Section 3A).

UPG-13 (EXTENDED PWA PROTOCOLS):
  Added PWA-7, PWA-8, PWA-9 to the binding protocol chain:
    PWA-7 (ZC66): Sector-floor audit before any R-layer bridge
    PWA-8 (ZC68): Layer self-consistency audit: spectral vs bridge
    PWA-9 (ZC69): Spectral convention audit (adjacency vs normalized)
  Updated Section 18 to include these three new protocols.

UPG-14 (VARIABLE GLOSSARY SECTION — NEW):
  ZC paper เก่าๆ (เช่น ZC41) ใช้ Variable Glossary เป็น section แยก
  ก่อน body content เพื่อ declare ทุกตัวแปรที่ใช้ในงาน
  เพิ่ม Section 25 ระบุรูปแบบและ guideline ของ Variable Glossary
  Status: OPTIONAL for standalone ZC papers

UPG-15 (PROOF STYLE — NAMED STEPS):
  ZC paper เก่าๆ (ZC40, ZC41) ใช้รูปแบบ named proof steps เช่น
  "Step 1 (Energy conservation constraint)" ใน \textbf{} format
  เพิ่มข้อบังคับนี้ใน Section 11 เป็น EQ-5 (named steps guideline)

UPG-16 (SPECIAL NOTATION STYLE — \sloppy):
  Papers ที่มี multi-line alignment ใน equations หรือ long itemize
  ควรใช้ \sloppy ใน environment หรือ argument ที่เกี่ยวข้อง
  เพิ่มเป็น guidance ใน Section 11

UPG-17 (FALSIFICATION SIGNATURES):
  ZC64 introduce DEF-ZC64-02 (Falsification Signature protocol)
  ZC70 introduce FS-ZC70-01 (Nobel-table FS — sharpest prediction)
  เพิ่ม Section 26 ระบุรูปแบบ Falsification Signature (FS) box pattern

UPG-18 (STATUS EXTENSIONS):
  เพิ่ม 3 statuses ใหม่:
    - Exact        (promoted from Near-Formal when all inputs exact)
    - Upgraded     (object upgraded to stronger version in successor paper)
    - Active FS    (Falsification Signature — actively testable)

UPG-19 (EXTENSION FREEDOM DECLARATION — NEW):
  ประกาศอย่างเป็นทางการว่า: ZC paper writers มีสิทธิ์เพิ่ม box types,
  styles, และ visual elements ที่ไม่ขัดกับ mandatory rules
  เพื่อความสมบูรณ์ของงาน โดยไม่ต้องรอ Style Guide upgrade
  Extension ต้องลงทะเบียนเพื่อให้ Style Guide รับรู้ในรุ่นถัดไป

═══════════════════════════════════════════════════════════════════════

1. Document Class and Packages (UNCHANGED v3.3)
================================================

[All v3.3 rules preserved verbatim — see v3.3 Section 1]

\documentclass[12pt, a4paper]{article}

%% Mandatory packages (sync to Parts A→G):
\usepackage{amsmath, amssymb, amsthm}
\usepackage{mathtools}
\usepackage{geometry}
\usepackage{xcolor}
\usepackage{parskip}
\usepackage[protrusion=false,expansion=false]{microtype}
\usepackage{hyperref}
\usepackage{tcolorbox}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{array}
\usepackage[T1]{fontenc}
\usepackage{graphicx}
\usepackage{enumitem}
\usepackage{needspace}
\usepackage{tocloft}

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
MAX COLUMN SUM (unchanged):
  3 columns → ≤ 12.5 cm total
  4 columns → ≤ 11.5 cm total
  5 columns → ≤ 10.5 cm total

ENGINE POLICY (unchanged v3.3):
  Complete Edition Parts A→G+: xelatex ONLY (Thai/Pali required)
  Standalone ZC papers: pdflatex OK (ASCII-only) OR xelatex
  Standalone ZC papers ที่มี Thai: xelatex required

---

2. Color Palette (EXPANDED v3.4)
=================================

%% Canonical colors (from v3.3 — DO NOT CHANGE):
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
\definecolor{layerblue}{RGB}{20,60,120}
\definecolor{genealogygold}{RGB}{120,80,0}
\definecolor{softgenealogy}{RGB}{255,248,220}

%% NEW v3.4 colors for specialist boxes:
\definecolor{giftgold}{RGB}{160,120,0}       % Gift box frame
\definecolor{giftbg}{RGB}{255,248,200}       % Gift box background
\definecolor{nobelteal}{RGB}{0,80,80}        % Nobel-table box frame
\definecolor{softteal}{RGB}{200,240,240}     % Nobel-table box background
\definecolor{tier1col}{RGB}{0,80,40}         % Prediction box (Tier 1)
\definecolor{tier1bg}{RGB}{210,240,220}      % Prediction box background
\definecolor{tier4col}{RGB}{120,20,20}       % Falsification sig box frame
\definecolor{tier4bg}{RGB}{250,220,215}      % Falsification sig background

---

3. Box Styles (EXPANDED v3.4 — Six Core + Three Optional Specialist)
=====================================================================

\tcbuselibrary{skins, breakable}

%% CORE BOXES — Six types (preserved from v3.3, MANDATORY usage rules unchanged):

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

\newtcolorbox{layerbox}[1][]{
  colback=layerblue!8, colframe=layerblue!50,
  fonttitle=\bfseries\color{layerblue},
  title={R-Layer Note}, breakable, #1}

\newtcolorbox{genealogybox}[1][]{
  colback=softgenealogy!60, colframe=genealogygold!70,
  fonttitle=\bfseries\color{genealogygold!30!black},
  title={Genealogy Map}, breakable, #1}

%% OPTIONAL SPECIALIST BOXES — NEW v3.4:

%% giftbox — for Gift findings (extraordinary precision, structurally surprising)
\newtcolorbox{giftbox}[1][]{
  colback=giftbg, colframe=giftgold!80,
  fonttitle=\bfseries\color{giftgold},
  title={Gift}, breakable, #1}

%% nobelbox — for Nobel-table statements and falsification signatures
\newtcolorbox{nobelbox}[1][]{
  colback=softteal!60, colframe=nobelteal!70,
  fonttitle=\bfseries\color{nobelteal},
  title={Nobel-Table Statement}, breakable, #1}

%% predbox — for formal four-tier Predictions (Tier 1..4)
\newtcolorbox{predbox}[1][]{
  colback=tier1bg, colframe=tier1col!60,
  fonttitle=\bfseries\color{tier1col},
  title={Prediction}, breakable, #1}

%% fsbox — for Falsification Signatures (paired with predbox or nobelbox)
\newtcolorbox{fsbox}[1][]{
  colback=tier4bg, colframe=tier4col!60,
  fonttitle=\bfseries\color{tier4col},
  title={Falsification Signature}, breakable, #1}

NOTE ON OPTIONAL BOXES:
  Optional boxes above may be freely used when content demands them.
  They do NOT replace core boxes — they supplement.
  If used, include in color palette definition block.
  Report to next Style Guide version for formal registration.

---

3A. Optional Box Usage Guide (NEW v3.4)
=========================================

USAGE TABLE — COMPLETE (v3.4):

| Box           | Purpose                                          | When mandatory          |
|---------------|--------------------------------------------------|-------------------------|
| derivedbox    | Findings, derived results, near-formal claims    | FIND-*, near-formal     |
| formalbox     | Formal defs, theorems, lemmas, corollaries       | DEF/THM/LEM/COR-*       |
| openqbox      | Open gaps, unresolved problems, PM scars         | GAP-*, PM-*             |
| keybox        | Key concepts, governance, cluster overviews      | Cluster overviews       |
| layerbox      | R-Layer Research Note                            | All ZC papers ≥ ZC52   |
| genealogybox  | Genealogy Map (ancestry tree)                    | All ZC papers ≥ ZC53   |
| giftbox       | Gift findings: identities with extraordinary     | OPTIONAL — when author  |
|               | numerical precision or structural surprise        | deems finding a "Gift"  |
| nobelbox      | Nobel-table status claims, zero-parameter        | OPTIONAL — activated    |
|               | predictions spanning multiple observables         | when paper reaches      |
|               |                                                  | Nobel-table scope       |
| predbox       | Four-tier predictions (Tier 1..4, DEF-ZC64-01)  | OPTIONAL — prediction   |
|               |                                                  | registry papers         |
| fsbox         | Falsification Signatures (DEF-ZC64-02)           | OPTIONAL — paired with  |
|               |                                                  | predbox or nobelbox     |

ACTIVATION CRITERIA:

giftbox:
  Use when: the numerical coincidence / structural identity is remarkable
  enough to merit the "Gift" label (0.001% precision class, or structurally
  unexpected convergence of independent derivation paths).
  Pattern: FIND-ZCxx-NN with label "(Gift)" in atomic registry.
  First appearance: ZC65/FIND-ZC65-01 (δα/α = (d_s/2)·ε₀·K* at 0.0008%).

nobelbox:
  Use when: paper reaches the level of zero-parameter prediction of two
  or more independent experimental observables simultaneously.
  Pattern: Explicit declaration that result is "Nobel-table claim" with
  supporting derivation chain from δ to observable.
  First appearance: ZC70/FIND-ZC70-02 (Electroweak ratio identity).

predbox / fsbox:
  Use when: paper registers formal numerical predictions with tier classification.
  Predbox for the prediction itself; fsbox immediately follows for the
  falsification condition of that prediction.
  Pattern: PRED-ZCxx-NN (DEF-ZC64-01 four-tier) + FS-ZCxx-NN (DEF-ZC64-02).
  First appearance: ZC64 (Prediction Registry and Falsifiability Protocol).

NOTE ON v3.3 PROHIBITION:
  v3.3 Section 10 said "ห้ามใช้ box style อื่นนอกจาก 6 ที่กำหนด"
  v3.4 AMENDS this prohibition: the 4 optional specialist boxes above
  are now PERMITTED. The prohibition is updated to:
  "ห้ามใช้ box style ที่ไม่อยู่ใน v3.4 canonical list (10 boxes)"
  except under Extension Freedom Declaration (Section 27).

---

4. Title Structure (UNCHANGED v3.3)
=====================================

[All v3.3 rules preserved verbatim]

---

5. Notation Standards (UNCHANGED v3.3)
========================================

[All v3.3 notation preserved verbatim]

Additional canonical symbols registered in ZC64–71:

SECTOR FLOOR SYMBOLS (NEW v3.4 — from ZC66):

| Symbol       | LaTeX                         | Meaning                                  |
|--------------|-------------------------------|------------------------------------------|
| ε_EM         | \varepsilon_{\rm EM}          | EM-sector instability floor              |
| ε_W          | \varepsilon_{\rm W}           | Weak-sector instability floor            |
| ε_univ       | \varepsilon_{\rm univ}        | Universal (bridge-consistent) floor      |
| ε_can        | \varepsilon_{\rm can}         | Canonical TLS floor (historical)         |
| ε_can^SC     | \varepsilon_{\rm can}^{\rm SC}| Self-consistency fixed point             |
| ε_can^TLS    | \varepsilon_{\rm can}^{\rm TLS}| TLS spectral fixed point                |
| C_EM         | C_{\rm EM}                    | EM sector Born-chain weight = 1+x        |
| C_W          | C_{\rm W}                     | Weak sector Born-chain weight = 1+2x     |
| C_ref        | C_{\rm ref}                   | Geometric mean reference weight          |
| x_exact      | x_{\rm exact}                 | n·ε_univ (exact)                         |
| δα/α         | \delta\alpha_{\rm EM}/\alpha_{\rm EM} | EM bridge gap                   |
| δ(sin²θ_W)   | \delta(\sin^2\!\theta_W)      | Weak bridge gap                          |

PREDICTION TIER SYMBOLS (NEW v3.4 — from ZC64):

| Symbol   | Meaning                                                          |
|----------|------------------------------------------------------------------|
| T1       | Tier 1: directly testable against current PDG/CODATA            |
| T2       | Tier 2: simulation-testable at R_0                               |
| T3       | Tier 3: requires R-layer bridge                                   |
| T4       | Tier 4: cosmological / long-range                                |

---

6. Document Structure Rules (UNCHANGED v3.3)
==============================================

[All v3.3 canonical order rules preserved verbatim]

EXTENDED SECTION LIST (v3.4 additions):
  Optional sections that may appear in specialized ZC papers:

  Variable Glossary — OPTIONAL (see Section 25)
    Placement: Between \tableofcontents and first background section
    When to use: papers with ≥ 8 named symbols, or when glossary aids reading

  Pre-Work Audit Record — OPTIONAL but recommended
    Placement: At start of background section, inside formalbox
    When to use: All ZC papers ≥ ZC68 (PWA-7..9 became binding)

  Prediction Registry Table — OPTIONAL (see Section 26)
    Placement: Before Master Status Table or as dedicated section
    When to use: papers producing ≥ 3 numerical predictions

---

7. Master Status Table (UNCHANGED v3.3)
=========================================

[All v3.3 rules preserved verbatim]

Extended status keywords (see Section 9 for full list).

---

8. Short Table Format (UNCHANGED v3.3)
========================================

[All v3.3 rules preserved verbatim]

---

9. Status Vocabulary (EXPANDED v3.4)
======================================

CANONICAL STATUSES (v3.2 + v3.3 + new v3.4):

| Status              | Meaning                                            | Box        |
|---------------------|----------------------------------------------------|------------|
| Theorem             | Proved formally from axioms                        | formalbox  |
| Exact               | All inputs exact; no approximation (NEW v3.4)     | formalbox  |
| Near-Formal         | Derivation correct + interpretive step             | formalbox or derivedbox |
| Finding             | Numerical/empirical pattern                        | derivedbox |
| Conjecture          | Plausible, not proved                              | derivedbox |
| Candidate           | Empirical identity, gap <5%, not yet proved        | derivedbox |
| Confirmed           | Simulation/measurement, multiple seeds             | derivedbox |
| Prediction          | Zero-parameter prediction, testable externally     | predbox or derivedbox |
| Open                | Open gap, not closed                               | openqbox   |
| Inherited           | Gap from parent paper, still open                  | openqbox   |
| Registered          | PM/scar formally registered                        | openqbox or derivedbox |
| Promoted            | Conjecture/Near-Formal → stronger status          | formalbox  |
| Upgraded            | Object upgraded to stronger version (NEW v3.4)    | (successor paper note) |
| Closed              | Previously open, now resolved                      | derivedbox |
| Partial             | Partially resolved (same as Partially closed)      | openqbox   |
| Retired-as-stated   | Object superseded but scar preserved               | (Special) |
| Pathway open        | Direction known, formal proof pending              | openqbox   |
| Partially closed    | Partial resolution                                 | openqbox   |
| Watching            | Tracking external developments                     | openqbox   |
| Ansatz              | Working hypothesis                                 | derivedbox |
| Deprecated          | Old form, superseded                               | (Comment)  |
| Superseded          | Replaced by newer object                           | (Comment)  |
| Active FS           | Falsification Signature — actively testable (NEW v3.4) | fsbox or nobelbox |
| Gift                | Extraordinary precision / structural surprise (NEW v3.4) | giftbox |
| Protocol            | Binding pre-work or governance protocol (NEW v3.4) | derivedbox |

UPGRADED STATUS PROTOCOL (NEW v3.4):
  When a result from paper ZCN is upgraded in paper ZCM (M > N):
  1. In ZCM: note "Upgraded" in atomic registry row for the object
  2. In ZCN (on future revision): add UPGRADED-IN comment:
       %% UPGRADED IN: CRF_ZC[M]_v1.tex via [COR/THM-ZCM-NN]
  3. Master Status Table row in ZCM: "[original ID] — Upgraded → [new status]"
  This is distinct from Promoted (conjecture→theorem) and Retired-as-stated.

EXACT STATUS CRITERIA (NEW v3.4):
  An object is "Exact" (not just Near-Formal or Theorem) when:
  (a) All inputs to the proof are algebraically exact (no TLS, no approximation)
  (b) Any prior near-formal classification has been formally resolved
  (c) The paper explicitly states the promotion with justification
  Example: THM-ZC69-01 (K14) was Near-Formal under ZC40/ZC41,
  promoted to Exact in ZC69 via pure spectral algebraic proof.

---

10. Prohibitions (EXPANDED v3.4)
==================================

[All v3.3 prohibitions preserved verbatim]

AMENDED PROHIBITION (v3.4):
  v3.3: "ห้ามใช้ box style อื่นนอกจาก 6 ที่กำหนด"
  v3.4 AMENDMENT: ห้ามใช้ box style ที่ไม่อยู่ใน 10 canonical boxes
  ที่กำหนดใน v3.4 Section 3 ยกเว้น Extension Freedom Declaration (Section 27)

ADDITIONAL v3.4 PROHIBITIONS:
  - ห้ามใช้คำว่า "approximation error" เมื่อ residual เกิดจาก observation
    precision → ใช้ "observationally bounded" (ZC70/PM-ZC70-01)
  - ห้าม conflate ε_TLS กับ ε_univ โดยไม่ระบุ layer context
    → ต้องระบุ spectral-layer หรือ bridge-layer (PWA-8)
  - ห้าม apply universal ε₀ ใน bridge equation โดยไม่ผ่าน PWA-7
    → sector-floor audit required (ZC66+)
  - ห้าม apply spectral eigenvalue จาก external source โดยไม่ระบุ convention
    → PWA-9: adjacency-based vs normalized Laplacian must be declared

---

11. Equation Rules (EXPANDED v3.4)
=====================================

[All v3.2/v3.3 EQ-1..EQ-4 rules preserved verbatim]

EQ-5 (NEW v3.4) — NAMED PROOF STEPS:
  สำหรับ proof ที่มี ≥ 3 steps ที่แตกต่างกันชัดเจน ควรใช้ named steps format:

  \textbf{Step 1 ([brief name]).}
  [content]

  \textbf{Step 2 ([brief name]).}
  [content]

  ...

  Guideline:
  - Step name ≤ 5 words ใน parentheses
  - ตัวอย่างชื่อ step ที่ดี: "Energy conservation constraint", "φ-architecture
    constraint", "Uniqueness of f = 1/φ", "Algebraic factorisation",
    "Numerical verification"
  - อย่าตั้งชื่อ step ว่า "Step N:" เฉยๆ ถ้ามี logical theme
  - ถ้า proof ≤ 2 steps หรือไม่มี logical themes แยก → ใช้ paragraph format ปกติ

EQ-6 (NEW v3.4) — SLOPPY DECLARATION:
  เมื่อ paper มี long equations, multi-branch chain derivations, หรือ
  \begin{itemize} ที่มี nested math: ใส่ \sloppy ที่ start of \begin{document}
  หรือใน environment ที่ต้องการ เพื่อป้องกัน overfull hbox จาก TeX line-breaking.

  Pattern:
    \begin{document}
    \sloppy
    \maketitle
    ...

  หรือแบบ local:
    {\sloppy
     [content with long math]
    }

  NOTE: \sloppy สามารถทำให้ interword spacing ใหญ่ขึ้น — รับได้สำหรับ CRF papers
  ที่ content ซับซ้อน แต่ไม่ควรใช้กับ chapter ที่มีแต่ prose ธรรมดา

---

12. Blank Page Prevention (UNCHANGED v3.3)
============================================

[All v3.3 prevention checklist preserved verbatim]

---

13. Compile Command and Verification (UPDATED v3.4)
=====================================================

[All v3.3 compile commands preserved verbatim]

POST-COMPILE CHECKS (updated v3.4):

  # Check overfull (must fix if >10pt):
  grep "too wide" filename.log | sort -t'(' -k2 -rn | head -20

  # Check blank pages:
  grep "Empty page\|Overfull.*vbox" filename.log

  # Check errors:
  grep "^!" filename.log

  # Lexicon Lock v4 check:
  grep -E "(ความมั่นคงแบบ|sankhara|asankhara|saṅkhāra)" filename.tex && echo "VIOLATION"

  # Shadow Council check:
  grep -iE "(Feynman|Dirac|Noether|Witten|Council|Phase 0|Phase 1)" \
    filename.tex | grep -v "%" && echo "COUNCIL LEAK"

  # Atomic ID consistency:
  grep -oE "(THM|LEM|COR|FIND|GAP|PM|DEF|CONJ|OBS|CLM)-[A-Z0-9]+-[0-9]+" \
    filename.tex | sort -u

  # NEW v3.4 — Sector floor audit (PWA-7):
  grep -E "(\\\\epscan|\\\\epsTLS)" filename.tex | grep -i "bridge" \
    && echo "PWA-7: Check sector floor assignment"

  # NEW v3.4 — Spectral convention audit (PWA-9):
  grep -E "\\\\lamtwo|lambda_2" filename.tex | grep -v "% DEF-ZC69-01" \
    | head -5 && echo "PWA-9: Verify adjacency-based convention"

---

14. Quick Diagnostic Checklist (UPDATED v3.4)
===============================================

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
  □ No Lexicon Lock v4 violations (S_dep/S_ind correctly named)
  □ No Shadow Council leak in formal .tex
  □ R-Layer Note present (if ZC ≥ ZC52)
  □ Genealogy Map present (if ZC ≥ ZC53)
  □ All atomic units in correct box type
  □ Governance Note mentions correct Style Guide version
  □ NEW v3.4: giftbox used only for FIND labeled as "Gift"
  □ NEW v3.4: nobelbox used only when Nobel-table scope is justified
  □ NEW v3.4: PWA-7 sector-floor check (if paper uses bridge equations)
  □ NEW v3.4: PWA-8 layer self-consistency check (if paper uses ε_TLS or ε_univ)
  □ NEW v3.4: PWA-9 spectral convention declared (if paper uses λ₂)
  □ NEW v3.4: "Exact" status only when all inputs algebraically exact
  □ NEW v3.4: Variable Glossary present (if ≥ 8 symbols or paper ≥ ZC41 style)

---

15. Change Management (UPDATED v3.4)
======================================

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
                     - Lexicon Lock v4 enforcement
                     - 5 new statuses
                     - PWA-1..PWA-6 protocols binding
                     - R-Layer protocol formalized (Section 19)
                     - Genealogy Map protocol formalized (Section 20)
                     - Atomic ID naming convention codified
                     - Multi-Part architecture documented
                     - Shadow Council Exclusion locked
  v3.4 (May 2026):   Sync to ZC63–71 new styles + Extension Freedom Declaration:
                     - 4 optional specialist boxes (giftbox, nobelbox, predbox, fsbox)
                     - 8 new colors for specialist boxes
                     - 3 new statuses (Exact, Upgraded, Active FS, Gift, Protocol)
                     - PWA-7..PWA-9 protocols binding
                     - Variable Glossary section (Section 25, optional)
                     - Named proof steps guideline (EQ-5)
                     - \sloppy declaration guideline (EQ-6)
                     - Falsification Signature format (Section 26)
                     - Extension Freedom Declaration (Section 27)
                     - Amends v3.3 prohibition on non-canonical boxes

---

16. Column Width Quick Reference (UNCHANGED v3.3)
===================================================

[All v3.3 presets preserved verbatim]

---

17. Example Document Template (UPDATED v3.4)
=============================================

\documentclass[12pt, a4paper]{article}
\usepackage{amsmath, amssymb, amsthm}
\usepackage{mathtools}
\usepackage{geometry}
\usepackage{xcolor}
\usepackage{parskip}
\usepackage[protrusion=false,expansion=false]{microtype}
\usepackage{hyperref}
\usepackage{tcolorbox}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{array}
\usepackage[T1]{fontenc}
\usepackage{graphicx}
\usepackage{enumitem}
\usepackage{needspace}
\usepackage{tocloft}

\geometry{margin=2.5cm}

% --- Color palette (v3.4 — add specialist colors as needed) ---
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
\definecolor{layerblue}{RGB}{20,60,120}
\definecolor{genealogygold}{RGB}{120,80,0}
\definecolor{softgenealogy}{RGB}{255,248,220}
%% Add specialist colors below if using giftbox/nobelbox/predbox/fsbox:
% \definecolor{giftgold}{RGB}{160,120,0}
% \definecolor{giftbg}{RGB}{255,248,200}
% \definecolor{nobelteal}{RGB}{0,80,80}
% \definecolor{softteal}{RGB}{200,240,240}
% \definecolor{tier1col}{RGB}{0,80,40}
% \definecolor{tier1bg}{RGB}{210,240,220}
% \definecolor{tier4col}{RGB}{120,20,20}
% \definecolor{tier4bg}{RGB}{250,220,215}

\hypersetup{colorlinks=true, linkcolor=deepblue,
            urlcolor=midblue, citecolor=deepblue}

% --- Box styles (6 core + optional specialists) ---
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
\newtcolorbox{layerbox}[1][]{
  colback=layerblue!8, colframe=layerblue!50,
  fonttitle=\bfseries\color{layerblue},
  title={R-Layer Note}, breakable, #1}
\newtcolorbox{genealogybox}[1][]{
  colback=softgenealogy!60, colframe=genealogygold!70,
  fonttitle=\bfseries\color{genealogygold!30!black},
  title={Genealogy Map}, breakable, #1}
%% Optional specialists (uncomment as needed):
% \newtcolorbox{giftbox}[1][]{colback=giftbg, colframe=giftgold!80,
%   fonttitle=\bfseries\color{giftgold}, title={Gift}, breakable, #1}
% \newtcolorbox{nobelbox}[1][]{colback=softteal!60, colframe=nobelteal!70,
%   fonttitle=\bfseries\color{nobelteal}, title={Nobel-Table Statement}, breakable, #1}
% \newtcolorbox{predbox}[1][]{colback=tier1bg, colframe=tier1col!60,
%   fonttitle=\bfseries\color{tier1col}, title={Prediction}, breakable, #1}
% \newtcolorbox{fsbox}[1][]{colback=tier4bg, colframe=tier4col!60,
%   fonttitle=\bfseries\color{tier4col}, title={Falsification Signature}, breakable, #1}

% --- Theorem environments ---
\newtheorem{theorem}{Theorem}[section]
\newtheorem{lemma}{Lemma}[section]
\newtheorem{corollary}{Corollary}[section]
\newtheorem{definition}{Definition}[section]
\newtheorem{finding}{Finding}[section]
\newtheorem{conjecture}{Conjecture}[section]
\newtheorem*{remark}{Remark}

\begin{document}
\sloppy
% Governance Note: CUIP v1.1, CRF Style Guide v3.4, Gauge Fix Rule v1.0.
% Gauge: T-canonical (d_s = 3 exact, n_m = 5 exact).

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

%% [Optional: Variable Glossary section — see Section 25]

%%=============================================================
\section{Background}
%%=============================================================
%% Pre-Work Audit (optional, recommended ZC ≥ ZC68):
\begin{formalbox}[title={Pre-Work Audit Record --- ZCxx}]
% List PWA checks performed (PWA-1..PWA-9)
\end{formalbox}

% ... atomic units in appropriate boxes ...

%%=============================================================
\section{R-Layer Research Note}        %% mandatory ZC ≥ ZC52
%%=============================================================
\begin{layerbox}[title={R-Layer Assignments for ZCxx}]
% Layer table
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
\section{Genealogy Map}               %% mandatory ZC ≥ ZC53
%%=============================================================
\begin{genealogybox}[title={How ZCxx's Key Objects Trace Back}]
\textbf{Branch A --- [Theme]:}
\begin{itemize}[leftmargin=2em, noitemsep]
\item \textbf{Part [X]}: ...
\item $\to$ \textbf{ZC[N]/[ID]}: ...
\item $\to$ \textbf{ZCxx/[ID]}: this paper.
\end{itemize}
% ... more branches ...
\textbf{Convergence at ZCxx:} [summary]
\end{genealogybox}

%%=============================================================
\section{Closing Sentence}
%%=============================================================
\bigskip
\begin{center}
\textit{...poetic closing sentence...}
\end{center}

% Governance Note: This document follows CUIP v1.1 and CRF Style Guide v3.4.
\end{document}

---

18. Pre-Work Audit Protocols (EXPANDED v3.4 — PWA-1 to PWA-9)
===============================================================

Before writing any ZC paper, audit the following layers in order:

PWA-1 (ZC32 scar): Scan adjacent ZC papers
  → ก่อนสร้าง machinery ใหม่ ตรวจ ZC(N-2), ZC(N-1) ว่ามี object เดียวกันหรือไม่

PWA-2 (ZC33 scar): Scan Complete Edition Parts A→H
  → Search Parts A/B/C/D/E/F/G/H สำหรับ T_avg, Jaynes K*T_avg/F=e, λ_2,
     β-chain, R-layer, K-cluster, ε₀ chain, SO(3) attractor, all floor values

PWA-3 (ZC35 scar): Cross-reference PM registry of parent paper
  → ก่อนแจ้ง scar ใน child paper เช็ค PM registry ใน Part ปัจจุบัน

PWA-4 (ZC36 scar): Cluster scan when Council flags identity
  → เมื่อพบ identity ใน Part B section X ให้ scan cluster ทั้งหมดรอบ section X

PWA-5 (Index check): Read CRF_Complete_Index ก่อนเสมอ

PWA-6 (ZC48 scar — Macro convention check):
  → ก่อนใช้ macro เช่น \Gcrf, \eps, \TR ตรวจ macro patch chain

PWA-7 (ZC66 — Sector-floor audit): NEW v3.4
  Before applying any R-layer bridge formula:
  1. Identify which sector is crossed: EM (Z_5, C_EM=1+x) or Weak (Z_3, C_W=1+2x)
  2. Compute sector-specific floor via LEM-ZC67-01:
     ε_sector = ε_univ·(C_sector/C_ref)^{1/4}
  3. Use ε_sector in bridge, NOT ε_can or ε_univ directly

  Failure mode prevented: PM-ZC66-01 (using universal floor in Weak bridge → 2.1% error)

PWA-8 (ZC68 — Layer self-consistency audit): NEW v3.4
  Before inserting ε₀ into any equation, identify which layer:
  1. Spectral layer (R_0 Fiedler/Wc system) → use ε_TLS = 0.007550
  2. Bridge layer (R_0→R_max crossing)      → use ε_univ = 0.007599
  3. If result is between the two           → check against geometric mean ≈ 0.007574
  4. Any result claiming ε_TLS = ε_univ to <0.1% → register as PM, refer to THM-ZC71-01

  Failure mode prevented: PM-ZC68-01 (treating TLS approximation residual as
  CRF approximation error rather than structural two-layer feature)

PWA-9 (ZC69 — Spectral convention audit): NEW v3.4
  Before applying any spectral eigenvalue from external source:
  1. Identify whether source uses adjacency-based (λ_2 = 2−2cos(2π/p)) or
     normalized Laplacian (λ_2 = 1−cos(2π/p))
  2. Convert to CRF adjacency-based convention (DEF-ZC69-01) before
     substituting into LEM-ZC60-01 or related formulas
  3. Register convention source in atomic unit comment
  4. If convention mismatch found → register as PM-[paper]-SPECTRAL-NN

  Failure mode prevented: PM-ZC69-SPECTRAL-01 (factor-of-2 error giving
  F·φ²=1 instead of 4 when wrong convention used)

PWA-LOCATION MAP (updated v3.4):

  Part A → Axioms 0-12, Law 4, Key Identity (THM-Z101)
  Part B → TLS Layer, SO(3) attractor, Foundational Trilogy (XIII),
           Matter Split, ε₀ chain constants, K-cluster, T_avg, Jaynes identity
  Part C → ZC14-ZC19, Self-Applying, Bridge Spont→Agent, MB v1 pointer
  Part D → Lie Bridge, α_EM, R_1 layer, Force Hierarchy
  Part E → ZC31-ZC40, FIND-ZC38-03 (ε₀ chain), K14 Near-Formal, R-Layer Audit
  Part F → ZC41-ZC46, MB v1, MB v2, Axiom 11 Upgrade, Gifts HIJ, Gift K
  Part G → ZC45-ZC49, Universal Floor, ℤ₁₅ Projection, CRT Decoupling,
           Lock-Ratio, Four-Axis Duality
  Part H → ZC50-ZC54: Wald Correction, Spectral Bridge, Self-Consistency
           ZC55-ZC62: CRT Bijection, Matter Bottleneck, Two-Sector,
                      ε₀-from-axioms chain (final)
  ZC papers: ZC63 (Wald Correction Theorem), ZC64 (Prediction Registry),
             ZC65 (R-Layer Bridge), ZC66 (Sector Floor), ZC67 (Sector Ratio),
             ZC68 (Born-Chain Self-Consistency), ZC69 (K14 Exact),
             ZC70 (Electroweak Gap), ZC71 (Two-Layer Floor Irreducibility)

---

19. R-Layer Research Note Protocol (UNCHANGED v3.3)
=====================================================

[All v3.3 rules preserved verbatim]

EXTENDED NOTE (v3.4):
  From ZC68 onward, the two-layer floor structure must be documented:

  \begin{layerbox}[title={R-Layer Assignments for ZCxx}]
  \textbf{Two-layer floor structure (if relevant):}
  \begin{center}
  {\small\renewcommand{\arraystretch}{1.25}
  \begin{tabular}{@{}llll@{}}
  \toprule
  Floor & Value & Layer & Self-consistency \\
  \midrule
  $\varepsilon_{\rm TLS}$ & $0.007550$ & $R_0$ spectral & Wc/Fiedler \\
  $\varepsilon_{\rm univ}$ & $0.007599$ & $R_0\to R_{\max}$ bridge & bridge eqs \\
  \midrule
  Gap & $+0.66\%$ & \multicolumn{2}{l}{irreducible (THM-ZC71-01)} \\
  \bottomrule
  \end{tabular}
  }
  \end{center}
  If paper uses ε_univ: invoke PWA-8 and note bridge-layer justification.
  If paper uses ε_TLS: invoke PWA-8 and note spectral-layer justification.
  \end{layerbox}

---

20. Genealogy Map Protocol (UNCHANGED v3.3)
=============================================

[All v3.3 rules preserved verbatim]

---

21. Shadow Council Exclusion (UNCHANGED v3.3)
=============================================

[All v3.3 rules preserved verbatim]

---

22. Failure Stance Standardization (EXTENDED v3.5)
====================================================

[All v3.3 rules preserved verbatim]

EXTENSION v3.5 — FAILURE TOPOLOGY PATTERN TYPES:

Every PM scar entry (in Master Status Table Notes column AND in Atomic
Registry description field) must include a pattern type tag selected
from the canonical vocabulary below.

PURPOSE: enables cross-paper PM clustering as the programme grows.
As the number of ZC papers increases, recurring failure patterns become
visible and generate new PWA rules (e.g., PM-ZC66-01 → PWA-7;
PM-ZC69-SPECTRAL-01 → PWA-9; PM-ZC72-01 → PWA-10).

CANONICAL PATTERN TYPES (7):

  "convention mismatch"         — wrong LaTeX/spectral/gauge convention
                                  applied (e.g., normalized vs adjacency
                                  Laplacian; T-gauge vs E-gauge conflated)
  "scope creep"                 — derivation attempted beyond the paper's
                                  stated scope
  "tautology test"              — probe tested a definition rather than
                                  independent physics (gives 0.000% gap
                                  by construction, not by content)
  "sector assignment"           — wrong ε floor assigned to a sector
                                  (PWA-7 context: ε_can used where ε_EM
                                  or ε_W required)
  "gauge drift"                 — T-gauge formula verified against E-gauge
                                  measurement without declaration
  "probe malformed"             — algebraic error in the test itself
                                  (e.g., dimensional mismatch, wrong
                                  variable substituted)
  "approximation misclassified" — near-formal result labeled Exact, or
                                  exact result hedged as near-formal after
                                  all inputs became exact

USAGE IN MASTER STATUS TABLE (Notes column):
  PM-ZCxx-01 (short name) | Scar | convention mismatch; PWA-N registered

USAGE IN ATOMIC REGISTRY (description field):
  PM-ZCxx-01 | scar: one-line description (pattern: convention mismatch) | Scar

IF PATTERN TYPE IS UNCLEAR: use "probe malformed" as default and
  refine when the pattern becomes clear.

CROSS-PAPER CLUSTERING (future):
  When the Complete Edition Index is next updated, Section "Cross-Paper
  PM Registry" will group PMs by pattern type. This enables systematic
  identification of recurring failure modes across the programme.

---

23. Atomic ID Naming Convention (UNCHANGED v3.3)
=================================================

[All v3.3 rules preserved verbatim]

---

24. Multi-Part Architecture (UPDATED v3.4)
===========================================

[All v3.3 rules preserved verbatim]

UPDATED PART LIST (v3.4):
  Part A (v17.5) — Parts I-VIII:           Foundations & Early Dynamics
  Part B (v17.5) — Parts IX-XIII:          Algebraic Core & Methodology
  Part C (v17.6) — Parts XIV-XXI:          Methodology & Z-Programme ≤ ZC19
  Part D (v17.6) — Parts XXII-XXVI:        Lie Bridge, α_EM, R_1, Force Hierarchy
  Part E (v17.7) — Parts XXVII-XXX:        Cluster Closures + TLS + Map v17.7
  Part F (v17.8) — Parts XXXI-XXXIV:       ZC41-44 + Mind/Barami + Axiom 11
  Part G (v17.9) — Parts XXXV-XXXVII:      ZC45-49 + Map v17.9
  Part H (v17.11) — Parts XXXVIII-XLII:    ZC50-62 + ε₀-from-axioms + Map v17.11
  Part I (future) — pending ZC72+ content

MACRO PATCH CHAIN (updated):
  CRF_v17_6_macro_patch.tex
    └ → CRF_v17_7_macro_patch.tex
      └ → CRF_v17_8_macro_patch.tex
        └ → CRF_v17_9_macro_patch.tex
          └ → CRF_v17_10_macro_patch.tex
            └ → CRF_v17_11_macro_patch.tex (current)

---

25. Variable Glossary Protocol (NEW v3.4)
==========================================

STATUS: OPTIONAL for standalone ZC papers
RECOMMENDED WHEN: paper uses ≥ 8 named symbols, or paper follows ZC41-style
                   where definitions are dense and glossary aids readability

INTRODUCED BY: ZC41 (Part F, v17.8) — Variable Glossary first appeared here
               as a 2-table format split across continues

FORMAT:

\section*{Variable Glossary}
\addcontentsline{toc}{section}{Variable Glossary}   %% if you want it in TOC

\begin{center}
{\small\renewcommand{\arraystretch}{1.25}
\begin{tabular}{@{}p{2.5cm}p{3.5cm}p{6.0cm}@{}}
\toprule
\textbf{Symbol} & \textbf{Name} & \textbf{Definition / Source} \\
\midrule
$n = 8$         & Mode count    & $n = 2^{d_s}$ (Key Identity). Canonical, exact. \\
$d_s = 3$       & Spectral dim. & Unique solution to $3d_s=2^{d_s}+1$. Exact. \\
...
\bottomrule
\end{tabular}
}
\end{center}

CONTENT RULES:
  - Column 1 (Symbol): symbol + value if T-canonical
  - Column 2 (Name): short descriptive name ≤ 4 words
  - Column 3 (Definition/Source): derivation origin or Part/ZC reference
  - Row for every non-obvious symbol used in the paper
  - Ordered by: (1) T-canonical cascade symbols first,
                (2) paper-specific symbols,
                (3) derived quantities
  - If table > 12 rows: split into two tables with "(continued)" header

PLACEMENT: Between \tableofcontents and first body section (\newpage after TOC)

DIFFERENCE FROM NOTATION STANDARDS (Section 5):
  - Section 5: canonical symbols for ALL CRF papers (style guide level)
  - Variable Glossary: per-paper declarations of symbols USED IN THIS PAPER

EXAMPLE ENTRIES (drawn from ZC41 v2):
  $\varphi_{\rm var}^{\rm K7'}$ | CRF Phi-var | $1/2 - \sqrt{d_s}/n^2 = 0.47294$; exact (this paper) |
  $\Delta_{\rm Dir}$ | Dirichlet correction | $\varphi_{\rm var}^{\rm Kura} - \varphi_{\rm var}^{\rm K7'} = 0.07394$ |
  $\sigma_\Psi^{\rm K8}$ | K8 variance | $\varepsilon_0(n+2)/\sqrt{2n+3}$; Psi-field variance at $R_0$ |

---

26. Falsification Signature Format (NEW v3.4)
==============================================

Introduced by ZC64/DEF-ZC64-02; formalized to Nobel-table level by ZC70/FIND-ZC70-02.

A Falsification Signature (FS) is a statement of the form:
  "If measurement X differs from CRF prediction Y by >Nσ in conditions C,
   then axiom chain Z is inconsistent — falsification is surgical at level Z."

REQUIREMENTS FOR VALID FS:
  1. Measured quantity X operationally defined (which experiment, which scheme)
  2. CRF prediction Y derived from axioms (not a fit), with derivation chain cited
  3. Threshold N specified (default N=5)
  4. Axiom chain Z identified at atomic-unit level (THM/LEM prefix)
  5. "Does NOT falsify" clause: what the FS leaves intact

BOX FORMAT:

\begin{fsbox}[title={FS-ZCxx-NN: [brief description]}]
\textbf{Condition:} [operational statement with Nσ threshold]

\textbf{Consequence:} [which atomic-unit chain fails]

\textbf{Does NOT falsify:} [explicitly preserved objects]
\end{fsbox}

ALTERNATIVE (if fsbox not used): can embed in nobelbox or formalbox with
  explicit "Falsification Signature" in title.

PAIRING RULE: every fsbox must be preceded by a predbox or nobelbox for the
  same prediction ID (PRED-ZCxx-NN ↔ FS-ZCxx-NN, same NN suffix).

NOBEL-TABLE CRITERION (ZC70 precedent):
  A FS is "Nobel-table" when it:
  (a) Tests a ratio or combination of ≥ 2 independent experimental observables
  (b) Is resistant to correlated systematic errors
  (c) Derives from a zero-free-parameter prediction chain from δ

EXAMPLE (ZC70/FIND-ZC70-02):
  \begin{nobelbox}[title={FIND-ZC70-02: Nobel-Table Falsification Signature}]
  The ratio δα/α : δ(sin²θ_W) = (d_s/2)√((1+x)/(1+2x)) = 1.4590
  from LEM-ZC70-01 (zero free parameters).

  \begin{fsbox}[title={FS-ZC70-01}]
  If ratio departs from 1.4590 by >5σ in scheme-independent observable:
  THM-ZC57-01 (Z15 sector weights) is falsified.
  Does NOT falsify: δ primitive, Axioms 0-10, K14, ε_univ, sin²θ_W formula.
  \end{fsbox}
  \end{nobelbox}

---

27. Extension Freedom Declaration (NEW v3.4)
=============================================

PURPOSE:
  ประกาศอย่างเป็นทางการว่า ZC paper writers สามารถเพิ่มสไตล์, box types,
  และ visual elements ใหม่ในงานของตน โดยไม่ต้องรอ Style Guide version ใหม่

SCOPE:
  Extension Freedom ครอบคลุม:
  - Custom box types ที่ไม่ขัดกับ 10 canonical boxes ของ v3.4
  - Additional color definitions ที่ไม่ override canonical colors
  - Additional notation macros ที่ไม่ conflict กับ canonical symbols (Section 5)
  - Custom section types ที่ไม่ replace mandatory sections
  - Additional table formats ที่ follow column-width rules (Section 16)

CONSTRAINTS (Extension Freedom ไม่ครอบคลุม):
  - ห้าม override หรือ redefine canonical box types (derivedbox, formalbox, etc.)
  - ห้าม violate column-width limits (Section 16)
  - ห้าม violate mandatory section requirements (Section 6)
  - ห้าม violate prohibition list (Section 10)
  - ห้าม violate Atomic ID naming (Section 23)
  - ห้าม violate Failure Stance (Section 22)
  - ห้าม violate Shadow Council Exclusion (Section 21)

REGISTRATION PROCESS:
  When a paper introduces a custom extension:
  1. Document it in the paper's opening comment block:
       %% Custom extension: [box/style name] — [purpose]
  2. On next Style Guide version: extensions used in ≥ 2 papers become canonical
  3. Extensions that become canonical are documented in Change Log with
       "Registered from ZCxx extension" note

PRINCIPLE (Additive, Not Reductive):
  Extension Freedom applies to ADDING style elements, never to reducing them.
  If a mandatory section (R-Layer Note, Genealogy Map, Master Status Table)
  is required, it must appear regardless of custom extensions.

  "เพิ่มได้ ลดไม่ได้" — this is the Extension Freedom principle.

KNOWN EXTENSIONS IN USE (as of ZC71):
  ZC65: giftbox — now canonical in v3.4
  ZC64: predbox + fsbox — now canonical in v3.4
  ZC70: nobelbox — now canonical in v3.4
  ZC64: DEF-ZC64-01 four-tier prediction classification — now Section 26
  ZC63: giftbox pattern pre-dates formal name (used for "The Gift" finding)

---

---

28. Discovery Memory Layer (NEW v3.5)
======================================

PURPOSE:
  Captures intuition memory — the pre-proof observation that initiated
  a paper. Distinct from:
    Mathematics Memory → Atomic Registry (what was proved)
    Failure Memory     → PM scars (what failed and why)
    Intuition Memory   → Discovery Origin field (what was noticed first)

  Intuition memory cannot be reconstructed after the proof is known.
  It must be written before the outcome is certain.
  If session notes exist from that pre-proof moment, use them verbatim.

MANDATORY FIELD (source-only, all ZC papers from ZC76+):
  Every paper header comment block must include:

    %% Discovery origin:
    %%   <<< 1–2 sentences: observation, numerical surprise, or probe
    %%       result that made this paper necessary. Write BEFORE proof
    %%       direction is known. Use session notes verbatim if available. >>>

  This field does NOT appear in the compiled PDF unless promoted.
  It is part of the source audit trail, governed by CUIP No-Loss.

OPTIONAL PROMOTION (PDF-visible):
  If the discovery observation is surprising enough to share with the
  reader, promote to a Discovery Note block in the Background section:

    \begin{derivedbox}[title={Discovery Note}]
    This paper began when <<< 1–2 sentences: the pre-proof observation >>>.
    The proof direction became clear only after <<< what changed/unlocked it >>>.
    \end{derivedbox}

PLACEMENT: immediately after Companion Papers box, before Pre-Work Audit.

WHEN TO PROMOTE (PDF-visible):
  - A numerical surprise that redirected the proof (e.g., 0.007% ratio
    that refused to vanish)
  - A failed probe that opened an unexpected route
  - A bottom-up pattern that preceded the top-down derivation
  DO NOT promote for papers where the origin is simply "close the next
  gap in sequence" — source-only field is sufficient in that case.

KNOWN PRECEDENTS (retroactive harvest candidates):
  ZC34: gap 1.37% noticed before it was recognized as Γ_EM
  ZC69: K7' approximation route abandoned; Z5 spectral route found
  ZC71: 0.66% separation resisted convergence; field disjointness found
  ZC72: probe α_grav × 15 = Γ_CRF returned 0.000% but dimensional
        content was unclear until G^{R_0} vs G_N(t) were separated

HARVEST RULE:
  If historical session notes exist for a paper written before v3.5,
  harvest the relevant observation and add the %% Discovery origin:
  field retroactively to that paper's source. This is encouraged but
  not mandatory for pre-v3.5 papers.

---

29. Closing Tone Diversity (NEW v3.5)
======================================

PURPOSE:
  ZC papers through ZC75 used a single triumphant poetic closing tone
  for all paper types. v3.5 introduces three canonical tones calibrated
  to the paper's result type. (Recommendation from Einstein/Ougit,
  Shadow Council Meta-Phase Ω, May 2026.)

THREE CANONICAL TONES:

TONE A — TRIUMPHANT
  Use when: paper delivers a definitive closure with no structural residual.
  Structure: 3–4 poetic lines + optional key equation in displaystyle.
  Precedents: ZC69 (K14 exact), ZC70 (electroweak gap closed),
              ZC73 (Γ-ladder structure complete), ZC74 (Z15 unique).
  Template:
    \begin{center}
    \textit{%
      <<< Line 1 >>>\\[0.3em]
      <<< Line 2 >>>\\[0.3em]
      <<< Line 3 (optional) >>>\\[0.5em]
      $\displaystyle <<< KEY EQUATION >>>$
    }
    \end{center}

TONE B — CONTEMPLATIVE
  Use when: paper partially closes a gap but the larger question remains,
            or when the paper is a structural bridge to the next paper.
  Structure: 1–2 lines on what was settled + 1 line pointing forward.
  Precedents: ZC72 (vacuum sector R_0 closed; cosmological bridge open),
              ZC75 (algebraic bridge exact; P(t) evolution open).
  Template:
    \begin{center}
    \textit{%
      <<< What was settled in this paper >>>.\\[0.3em]
      The rest belongs to ZC\textit{[n+1]}.
    }
    \end{center}

TONE C — AUSTERE
  Use when: paper is a pure synthesis assembling existing results into
            a new structure, with no new gap opened and no dramatic closure.
            The equation itself is the closing statement.
  Structure: key equation displayed alone — no \textit{}, no poetic prose.
  Precedents: (first use expected in future synthesis papers)
  Template:
    \begin{center}
    \[ <<< CENTRAL EQUATION >>> \]
    \end{center}

SELECTION RULE:
  If uncertain, use Tone A. Tone B and C require a deliberate choice.
  A paper may not mix tones. The closing sentence section contains
  exactly one tone.

---

30. Reframe Marker (NEW v3.5 — OPTIONAL)
==========================================

PURPOSE:
  Marks the moment a proof direction changed in this paper — the shift
  from "we thought X" to "it is actually Y". Distinct from PM scars
  (which record what failed) — the Reframe Marker records the conceptual
  pivot that succeeded.

ACTIVATION CRITERIA (strict):
  Use ONLY when the paper's key move was a genuine reframe that changed
  which proof route was taken. DO NOT use routinely.
  A reframe must pass the test: "would a reader who knew only the result
  miss the key conceptual insight without this marker?"

KNOWN REFRAMES (calibration examples):
  ZC34: "gap 1.37% is not an approximation error — it is Γ_EM"
        (reframe → gap became a prediction, not a defect)
  ZC69: "K14 does not need K7' exact — bypass WaveChain via Z5 geometry"
        (reframe → closed K14 from a direction orthogonal to prior attempts)
  ZC71: "0.66% separation is not a residual to be fixed — it is Q vs
        Q(√5) field disjointness, irreducible by construction"
        (reframe → PM-ZC68-01 confirmed structural, not error)

PLACEMENT: immediately after the Atomic Registry formalbox, before the
  canonical ε Reference Table and R-Layer Note.

FORMAT:

  \begin{derivedbox}[title={Reframe: <<< old framing >>>
    $\to$ <<< new framing >>>}]
  \textbf{Before this paper:} We assumed / believed <<< X >>>.
  \textbf{After this paper:}  The correct framing is <<< Y >>>.
  \textbf{Proof route opened:} <<< which approach this unlocked >>>.
  \textbf{Proof route closed:} <<< which dead end this avoided >>>.
  \end{derivedbox}

FREQUENCY GUIDELINE:
  Most papers should have zero Reframe Markers. A paper with two or more
  reframes is unusual and should be reviewed to ensure each is genuine.
  The marker's value comes from its rarity.

---

═══════════════════════════════════════════════════════════════════════
APPENDIX: Backward Compatibility Notice (UPDATED v3.5)
═══════════════════════════════════════════════════════════════════════

Parts A→G compiled under v3.2/v3.3 are NOT retroactively modified.
They remain governed by v3.2/v3.3 conventions in their existing forms.

v3.4 applies to:
  - All new ZC papers (ZC72+)
  - All revised/upgraded versions of existing papers
  - Part I (future) and onward

Where v3.3 and v3.4 differ:
  - v3.4 is the binding standard for new work
  - v3.3 forms in existing Parts are preserved as historical record
  - v3.3 prohibition on non-canonical boxes is AMENDED by v3.4 Section 3A

Lexicon Lock v4 sync exception (from v3.3):
  Old forms in Parts A→G compiled documents remain as-is.
  New papers and revisions MUST use Lexicon Lock v4 forms.

Extension Freedom (NEW v3.4):
  Papers compiled under v3.3 that used custom boxes (e.g., giftbox in ZC65)
  are retroactively compliant under v3.4 Extension Freedom Declaration.
  Their custom extensions are now canonical.

═══════════════════════════════════════════════════════════════════════
END OF STYLE GUIDE v3.4
═══════════════════════════════════════════════════════════════════════
