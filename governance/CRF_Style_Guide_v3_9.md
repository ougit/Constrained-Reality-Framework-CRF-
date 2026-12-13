CRF Document Style Guide — LaTeX / XeLaTeX
Version 3.9 | Stepbox Road + Probe-Rendered Figures + Runout Blocks +
Pre-Work Audit + Master Status Table + Arc Notation Registration
(formalising ZC206v2–ZC208-era practice; UPG-42 added by drift audit)
Updated: August 2026

═══════════════════════════════════════════════════════════════════════
CHANGE LOG v3.8 → v3.9
═══════════════════════════════════════════════════════════════════════

Root motivation (August 2026):
  v3.8 formalised ZC183–ZC190 practice. Since then the ZC191–ZC208 arc
  (Parts V and W) has run on a materially different house standard, and
  this Guide has again fallen behind the corpus it governs — the same
  species as BUG-INDEX-COVERAGE, BUG-FORM-TEMPLATE-DRIFT, and v3.8's own
  root motivation. Three structures in particular were used in every
  paper from ZC206 v2 onward, were never registered, and were re-declared
  locally each time under Extension Freedom (Section 27):

    (a) a numbered STEP ROAD (\stepbox) carrying the derivation as a
        sequence of formula-plus-plain-words units, with verbatim probe
        output attached to the step that produced it;
    (b) FIGURES RENDERED FROM PROBE OUTPUT, with the discipline that no
        figure may contain a quantity its script did not produce;
    (c) a PRE-WORK AUDIT section stating kill conditions before the runs
        and reading their verdicts once.

  A fourth, the MASTER STATUS TABLE, has been used since roughly ZC198 and
  is likewise unregistered. v3.9 registers all four, plus the small
  supporting macro (\runout) that (a) depends on.

  As in v3.8: the macro definitions themselves belong in the Preamble
  (bumped to v3.10 in the same batch); this Guide registers the RULES.

───────────────────────────────────────────────────────────────────────

CHANGES IN v3.9:

UPG-42 (ARC NOTATION SET AND THE REACH BOX — REGISTRATION PASS, produced by
  the §9.3 drift audit rather than by recall):
  Seventeen macros and one box, in continuous use across ZC191–ZC208 and
  re-declared locally in every paper, are registered in Preamble v3.11.

  THE BOX. \reachbox states a PWA-43 Type 3 reach record: two quantities
  agree BY SHARED ROOT rather than as independent witnesses. It is distinct
  from \obsbox (an observation) and from \formalbox (a claim) in exactly
  one respect that must not be blurred: a reach record RAISES NO CLAIM'S
  STATUS. Its content is fixed by PWA-43's own reporting requirement --
  the path table with each path's chain and R-layer joint, how many fewer
  witnesses the corpus now has, and how far the reach extends. A reachbox
  without those three parts is an obsbox wearing the wrong colour.
  Frequency at audit: declared locally in 18 of 18 papers.

  THE NOTATION SET, with frequencies at audit:
    \Gcal 18, \Cl 15, \Zfifteen 13, \Mf 11, \Rad 10, \Ips 8, \Pset 8,
    \ctx 6, \Lag 5, \Neg 4, \Zthree 3, \Zfive 3, \Isom 3, \Diag 3,
    \Syl 3; \Sp 2 and \LG 2 registered with the family though below
    threshold.
  Every one had an IDENTICAL body in every paper; the audit checked for
  definition conflicts and found none, so consolidation carried no risk.

  WHY THIS UPG EXISTS AT ALL, and it is the point:
  v3.10 registered \stepbox and \runout from memory of what the arc had
  been using. The §9.3 audit, run afterwards over all eighteen papers,
  found sixteen more. TWO CAUGHT BY MEMORY, SIXTEEN BY THE DIFF. That
  ratio is the argument for the rule: a governance document cannot be
  brought current by recollection, because the structures that drift are
  precisely the ones that have become invisible through routine use.

  STANDING REQUIREMENT (with §9.3): the audit is reproducible and its
  output belongs in the Preamble's own header, so that the next pass can
  diff against a stated baseline rather than against a reader's memory.

UPG-36 (THE STEP ROAD — NEW SECTION, mandatory-recommended ZC≥206):
  A numbered sequence of \stepbox units, titled
    \section{The road, formula by formula}
  placed immediately after Background and before the Pre-Work Audit.

  ONE STEP = ONE MOVE. Each \stepbox carries, in this order:
    1. a title of the form "Step N --- <what this move does, in plain
       words>" (not "Step N: Lemma 4.2"; the title is a sentence);
    2. a DISPLAYED FORMULA, set with \[ ... \], which is the move;
    3. a paragraph opening literally with "\textbf{In words.}" giving the
       same move in prose a reader can follow without the formula;
    4. optionally, a \runout block (UPG-37) with the probe output that
       produced or verified the step.

  NUMBERING IS CONTINUOUS ACROSS THE ARC, not restarted per paper. ZC206 v2
  runs Steps 1–14, ZC207 continues at Step 15, ZC208 at Step 33. A paper
  opening its road states the continuation in one line ("Step numbering
  continues ZCnnn, whose road ended at Step k."). This is what makes an
  arc readable as one argument; restarting at 1 in each paper hides the
  fact that the papers are one road.

  ORDER IS THE ORDER THE WORK WAS DONE, including detours and stops. A
  step may legitimately read "Step 21 --- stop: the top is not the census"
  or "Step 42b --- but that is only the rank-2 arm". A road that has been
  tidied into logical order after the fact is a different document and
  should say so.

  WHEN TO OMIT: a paper whose central result is a single identity with no
  intermediate moves. State the omission in a comment if the paper is
  ZC206+.
  Precedents: ZC206 v2 §2 (Steps 1–14), ZC207 §2 (15–32), ZC208 §2 (33–48).

UPG-37 (RUNOUT BLOCKS — NEW MACRO AND RULE, binding wherever a step is
  verified by a probe):
  \runout{...} renders verbatim probe output in monospace, small, in the
  chain-slate colour, immediately below the step it belongs to.

  CONTENT RULE: paste what the script printed. Do not retype it, do not
  round it, do not tidy it. A \runout block is a quotation from an
  instrument, and its value is that a reader can match it against the
  script in the archive line for line.

  PLACEMENT: inside the \stepbox, after the "In words." paragraph; also
  admissible inside a formal box when a theorem's verification is short.

  ESCAPING (this bites every time): \runout takes ordinary text, so `_`,
  `^`, `#` and `&` in probe output must be escaped. A generator or a
  paste that forgets this produces "Missing $ inserted" or a silent column
  break. Escape with \textunderscore{}, \textasciicircum{}, \# and \&.

  PROHIBITION: a \runout block may not contain a number the script did not
  print. If a value needs computing for the paper, compute it in the
  script and re-run.

UPG-38 (PROBE-RENDERED FIGURES — NEW SECTION-LEVEL RULE, binding):
  Figures are permitted and encouraged, subject to one discipline:

    A FIGURE IS A RENDERING OF COMPUTED OUTPUT, NOT AN ILLUSTRATION OF AN
    IDEA.

  RULES:
    1. Every figure is produced by a script that reads the probe's output
       (JSON or direct import), and that script ships in the archive.
    2. The caption names the producing script:
       "Rendering of \texttt{zc207\_master\_probe.py}, STEP 11."
    3. No figure may contain a quantity the probe did not produce. A
       diagram of a structure that has not been computed is not a figure,
       it is an assertion with a border.
    4. The Atomic Registry's Instrument paragraph must close with the
       sentence: "All N figures are renderings of these scripts' output;
       no figure contains a quantity the scripts did not produce."
    5. Figures interleave with the road: place each one after the step or
       theorem it renders, never in a plate at the end.

  ON WHETHER FIGURES ARE "ALLOWED": they are, and this is not a departure.
  The corpus has carried figures since ZC127/ZC156/ZC180. What v3.9 adds
  is the provenance rule above, which is what makes a figure auditable
  rather than decorative.

  TYPICAL FIGURE KINDS in this arc, all satisfying the rule: a census
  cascade (counts and criteria, no fitted quantities); an orbit or
  stabiliser spectrum; a structure drawn from an enumerated incidence
  relation; a route map of the arc's own lanes (see UPG-40); a
  predicted-vs-measured bar pair where the prediction was fixed first.

UPG-39 (PRE-WORK AUDIT — NEW SECTION, mandatory ZC≥206 for any paper that
  runs a probe):
  \section{Pre-Work Audit}, placed after the road and before Results,
  containing one \openqbox with two parts:

    (i) KILL CONDITIONS, labelled KO1/KO2/... or KA1/KE1/... , each a
        single sentence of the form "X must hold; otherwise Y is refused."
        These are written BEFORE the runs (PWA-19) and the box says so.
    (ii) "\textbf{Verdicts, read once.}" — one line per condition,
        stating fired or did not fire, and what the firing cost.

  A CONDITION THAT FIRED IS THE MOST VALUABLE LINE IN THE PAPER. Write it
  plainly: "KO8 fired: the inherited element-order profile sums to 48, not
  96." Do not bury a fired condition in a scar and omit it here.

  PROHIBITION: a kill condition may not be added, softened, or reworded
  after its verdict is known. If the condition was wrongly framed, the
  correct action is to record that it fired, register the scar, and write
  a new condition — never to edit the old one.
  Precedents: ZC206 v2 §3 (KO1–KO8, KO8 fired), ZC207 §3 (KE-A–KE-I, KE-I
  fired twice), ZC208 §3 (KA–KH, KC1 fired).

UPG-40 (MASTER STATUS TABLE — NEW SECTION, mandatory-recommended ZC≥198):
  \section{Master Status Table}, placed after the "What is refused" and
  Scars sections and before the Atomic Registry, containing one \keybox
  with a three-column table: Item | Result | Status.

  It differs from the Atomic Registry, and both are required. The Registry
  is the *ledger* — every ID, its full description, its tier. The Master
  Status Table is the *dashboard* — one line per item a reader might want
  the standing of, in reading order rather than ID order, including items
  that have no ID (an open premise, an inherited gap, a refused reading).

  CLOSING PARAGRAPH, mandatory, headed "\textbf{Layer.}": states the
  R-layer, whether an engine was used, the arithmetic regime (exact
  integer / exact rational / floating), and whether any result selects a
  dimension. This is the paragraph an auditor reads first.

  IMPLEMENTATION NOTE: use \longtable, not \tabular. At corpus scale these
  tables cross pages, and a tabular that fits today will overflow silently
  later (Bug Register: BUG-INDEXGEN-LONGTABLE-IN-TCB is the same failure
  one level up).

UPG-41 (ROUTE MAP — NEW OPTIONAL FIGURE TYPE, recommended at arc close and
  mandatory in a Part's Genealogy Map):
  A lane diagram of the arc's own history: one horizontal lane per era
  (published corpus / the working run / this paper), boxes in the order
  the work was done, read along the arrows within each lane; dashed arrows
  for the places a later result reaches back onto an earlier object.

  RULES: solid = order of work; dashed = a reach-back, and each dashed
  arrow carries a short italic label saying what reaches what; the caption
  states that the map is drawn from the same probe output as the paper and
  that no node asserts a result the probe did not produce.

  WHY IT EARNS ITS SPACE: an arc's shape is invisible from inside any one
  paper, and a route map is the cheapest way to make a scar, a withdrawal,
  or a four-paper-late reach-back legible. Precedents: ZC206 v2 Fig. 5,
  ZC208 v2 Fig. 5.

───────────────────────────────────────────────────────────────────────

SECTION ORDER, ZC≥206 (supersedes the v3.8 order for new papers)

   1  Title / author / date
   2  Abstract (theorem-by-theorem, bolded IDs)
   3  Table of contents
   4  Background
        4a  Reader's on-ramp                        (UPG-25)
        4b  Numerical Summary                        keybox
        4c  Correspondence Note                      (UPG-34)
        4d  Discovery Origin                         (UPG-20)
        4e  Carried in, not re-derived               keybox
   5  The road, formula by formula                   (UPG-36) ← NEW
   6  Pre-Work Audit                                 (UPG-39) ← NEW
   7  Results (formalbox per theorem, \physmeaning)
   8  What is refused (notresultbox)
   9  Scars (pmbox)
  10  Master Status Table                            (UPG-40) ← NEW
  11  Atomic Registry
  12  The Direct Derivation Chain                    (UPG-33)
  13  R-Layer Research Note
  14  Numerical Recap
  15  Genealogy Map (+ route map figure, UPG-41)
  16  Provenance and governance                      (UPG-35)
  17  Closing Sentence (English + Thai, Loma)

  FORM-2LAYER still applies and now covers five canonical sections rather
  than three: the Direct Derivation Chain, the Atomic Registry, the
  R-Layer Note (as in v3.8), plus the Step Road and the Pre-Work Audit.
  Compliance means BOTH section order AND the internal format of all five
  — checked against opened source files, never against memory.

───────────────────────────────────────────────────────────────────────

COMPILE STANDARD (unchanged in substance, restated because it is now
routinely met and should stay that way)

  XeLaTeX, three passes, and all six counters at zero:
    errors, undefined references, multiply-defined labels, font-shape
    warnings, missing characters, overfull hboxes above 10 pt.

  An overfull box inherited verbatim from an embedded source is the one
  admissible exception, and it must be named in the assembly checklist
  ("known and inherited: N overfull boxes, all inside embedded source
  displays, carried unmodified under No-Loss").

  The commonest new-paper failures, in order of frequency observed across
  ZC206–208: unescaped `_`/`^`/`#` inside \runout; a long display that
  needs \begin{gathered}; a \tabular that should be \longtable; and a
  breakable tcolorbox containing a longtable (never do this — see UPG-40).

───────────────────────────────────────────────────────────────────────

WHAT IS NOT CHANGED BY v3.9

  Every rule of v3.7 and v3.8 stands. UPG-30 (prose floor), UPG-31 (header
  contrast), UPG-32 (box vocabulary), UPG-33 (Direct Derivation Chain),
  UPG-34 (Correspondence Note) and UPG-35 (Provenance and governance) are
  carried forward unmodified. v3.9 adds sections and one macro; it removes
  nothing and reworks nothing.

  In particular the Direct Derivation Chain (UPG-33) is NOT replaced by
  the Step Road (UPG-36) and both appear in the order above. They do
  different jobs: the road is the work in the order it happened, at
  formula granularity; the chain is one compact schematic of the central
  move, read after the results are known. A paper carrying only the chain
  has not shown its work; a paper carrying only the road has not said what
  the work amounts to.


═══════════════════════════════════════════════════════════════════════
CHANGE LOG v3.7 → v3.8
═══════════════════════════════════════════════════════════════════════

Root motivation (July 2026):
  The Preamble (CRF_ZC_Preamble_v3_1.tex, in-file content now v3.9) and
  the standalone Paper Template (now v5) were found to be materially
  behind actual corpus practice: ZC183 through ZC190 had been using an
  eleven-box vocabulary (discoverybox, chainbox, atomicbox, pmbox, obsbox,
  rlayerbox, hypbox, notresultbox, probebox, gapbox, correctionbox) and
  two new section types (a Direct Derivation Chain, a Provenance and
  Governance closing section) under Extension Freedom (Section 27) —
  re-declared locally in every paper's own header because this Style
  Guide, the Preamble, and the Template had none of them. Two of the four
  upgrades below (UPG-32, UPG-33) were already referenced BY NAME in the
  PWA Note (v3.4) and the Bug Register (PWA-STYLE-01 footer, "Template v4
  / Preamble v3.1 / Style Guide v3.8 compliance") as if this document
  already contained them — it did not. This is the same species as
  BUG-INDEX-COVERAGE and BUG-FORM-TEMPLATE-DRIFT (Bug Register v2.19/v2.20):
  a governance document silently falling behind the corpus it governs.
  v3.8 closes that gap. All box definitions themselves live in the
  Preamble (Section 11, v3.9); this Style Guide update registers the
  RULES for when and how to use them, matching the Preamble/Template
  update one-for-one.

CHANGES IN v3.8:

UPG-32 (EXTENDED BOX VOCABULARY, DARK-BAR STYLE — NEW, box definitions in
  Preamble v3.9 §11; ratified here):
  Eleven specialist boxes are added to the canonical set, all rendered in
  the "dark-bar" convention (fonttitle=\bfseries, coltitle=white on a
  solid colframe bar) rather than the original light-background/!XX!black
  convention of Section 3's ten boxes:
    discoverybox   — rendered Discovery Note (see UPG-20; now the default
                     rendering, not a comment-only field — see the PWA-20
                     caution folded in below)
    chainbox       — houses the Direct Derivation Chain (UPG-33)
    atomicbox      — dark-bar variant of formalbox, reserved for the
                     Atomic Registry section specifically
    pmbox          — dark-bar variant of the PM-scar use of openqbox
    obsbox         — OBS-tier findings (single-corpus, pre-E4, under the
                     over-weld ban, DEF-RN06)
    rlayerbox      — dark-bar variant of layerbox (R-Layer Research Note)
    hypbox         — HYP-tier conjectures, held pending a second
                     independent domain (DEF-RN06)
    notresultbox   — NOT-results: mapped boundaries, a species distinct
                     from a PM scar (see Section 22A below)
    probebox       — instrument-audit / per-test verification content
    gapbox         — dark-bar variant of the GAP use of openqbox
    correctionbox  — a correction/erratum note that does NOT imply a
                     Phase Misalignment failure (see Section 22B below)
  STATUS RULE: for every box above that has a pre-existing "original
  style" counterpart (layerbox/rlayerbox; openqbox-for-GAP/gapbox;
  openqbox-for-PM/pmbox; formalbox-for-registry/atomicbox), BOTH styles
  are legal and satisfy the same structural gate. A paper picks ONE
  convention and holds it for that paper; it must not mix styles for the
  same atomic-unit type within one paper (this is a readability rule, not
  a correctness rule — mixed styles compile fine but read as inconsistent).
  New papers are RECOMMENDED to prefer the dark-bar style, as it is now
  the majority convention in the corpus (ZC183 onward).
  Extension Freedom note: this is an ADDITIVE registration, exactly as
  UPG-12 (ZC65+ specialist boxes) and UPG-31 (giftbox contrast fix) were.
  No existing box (Section 3, ten canonical types) is altered.

UPG-33 (THE DIRECT DERIVATION CHAIN — NEW SECTION, mandatory-recommended
  ZC≥183):
  A single compact schematic, housed in \chainbox, tracing a paper's
  central move in one visual chain:
    target -> [guard / pre-committed kill-condition] -> mechanism/reduction
      -> test(s) -> result
  rendered as a \[ \begin{array}{rcl} ... \end{array} \] block, followed
  by a short "Reading" paragraph (3–6 sentences) stating why the chain
  matters and what the guard protected against.
  PLACEMENT: after the Atomic Registry (and the optional Reframe Marker,
  UPG-23, if present), before the R-Layer Research Note.
  WHEN TO USE: any paper whose central result is a multi-step reduction,
  a lift from one layer to another (e.g. an engine-level observation
  carried down to an algebra-layer theorem — the ZC183→ZC185 pattern), or
  a chain of gap-reshapes across several companion papers.
  WHEN TO OMIT: a paper with a single, simple derivation already fully
  shown in its one atomic-unit box gains nothing from restating it in
  chain form. Do not force this section onto every paper; state briefly
  in a comment why it was omitted if the paper is ZC183+ (so a reader
  does not read the omission as an oversight).
  Precedents: ZC185 §6 ("from a coincidence to one identity"), ZC190 §6
  ("from a leftover slope to a hop count").

UPG-34 (CORRESPONDENCE / NOTATION-DISCIPLINE NOTE — NEW SECTION, OPTIONAL,
  recommended when risk of misreading is present):
  A keybox, placed in Background immediately after the Numerical Summary
  keybox, stating plainly — for each term at risk — what a CRF object IS
  in CRF-native terms and what it is NOT (which external reading must be
  fenced off). This guards against a reader importing a standard-physics,
  spatial, or causal ontology that a CRF term of the same surface name
  does not carry.
  TRIGGER CONDITIONS (use when any apply): the paper's vocabulary overlaps
  a term from mainstream physics or everyday geometry ("graph," "diameter,"
  "frame," "clock," "angle," "selector," "speed") where the CRF meaning is
  structurally different; the paper introduces a network/graph object that
  is not a spatial lattice; the paper's central claim could be weakened by
  a reader assuming causal, metric, or dimensional content that was never
  claimed.
  CONTENT RULE: one short paragraph per risky term (2–4 sentences): what it
  IS, what it is NOT, and (optionally) why the surface-name collision
  arose. Close with one summary sentence on why the distinction matters
  for reading the rest of the paper.
  PROHIBITIONS: no atomic IDs (this is Background-level orientation, akin
  to the Reader's On-Ramp, UPG-25, but narrower and always technical
  rather than Tier-0); no new claims — this section explains vocabulary,
  it does not derive anything.
  Precedents: ZC190 §2 ("Correspondence Note: reading the symbols as CRF,
  not as standard physics" — fencing "graph," "diameter," "k," "sweeps per
  hop" against spatial-lattice, spectral-dimension, and propagation-speed
  misreadings); ZC185 §2 ("Correspondence Note: the objects" — defining
  "partition," "selector," and "reducing an equality" before use).

UPG-35 (PROVENANCE AND GOVERNANCE — NEW CLOSING SECTION):
  An unnumbered section (\section*{Provenance and governance}, added to
  the ToC via \addcontentsline), placed after the Genealogy Map and before
  the Closing Sentence, containing one keybox with four labelled parts:
    Lineage      — one arrow-chained sentence per link: "ZCyy left off at
                   X -> the author observed/directed Y -> the derivation
                   found Z -> ZCxx."
    Governance   — which PWA / governance rules fired and how (not a full
                   Pre-Work Audit restatement — that stays in Background;
                   this is which disciplines were load-bearing for THIS
                   paper's verdict), plus what is queued for the next
                   governance-batch ratification pass (gap-status changes,
                   atomic units awaiting line-anchor ratification).
    Reproduction — how a reader can check the result without re-deriving
                   it (exact hand-computation, script name, seed families).
    Gauge        — the standard T-canonical declaration, plus any
                   exception.
  DISTINCT FROM THE GENEALOGY MAP: the Genealogy Map (Section 20, mandatory
  ZC≥53) is the STRUCTURED TREE of atomic objects (Branch A/B/C, one item
  per bullet). Provenance and Governance is PROSE lineage plus a
  governance/reproduction checklist. The two are complementary, not
  redundant; do not merge them into one box.
  STATUS: recommended for all papers. May be omitted for a very short or
  simple closure where the Genealogy Map already carries the full story —
  state this explicitly in a one-line comment if omitted, so it reads as a
  decision, not a gap (same discipline as PWA-20's "make the box decision
  explicitly" applied to this section).
  Precedents: ZC185, ZC190 (both titled "Provenance and governance",
  identical four-part structure).

CARRIED INTO v3.8 FROM THE PWA NOTE / BUG REGISTER (already-named but
  previously undocumented here):
  - PWA-34 ("open the rule, not the example"): a standalone paper's shape
    is governed by FORM-2LAYER against OPENED SOURCE RULES, not a model
    paper — checking a sibling paper's shape is not a substitute for
    opening this Style Guide and the Governance Manifest. Section 6 (v3.3,
    unchanged) already specifies canonical section order; PWA-34 is the
    binding instruction to verify a new paper's shape against Section 6 +
    this v3.8 update directly, every time, not against the most recent
    sibling's possibly-drifted shape.
  - PWA-35 ("check the .toc, not just the compile"): a zero-error compile
    does not guarantee a canonical section appears in the table of
    contents (a starred \section* without \addcontentsline, or a section
    demoted to a keybox, compiles clean while vanishing from the .toc).
    The Genealogy Map and the new Provenance and Governance section (both
    \section*) MUST use \addcontentsline{toc}{section}{...} for exactly
    this reason (see the template pattern in both). The final structural
    gate for any standalone paper is a grep of the generated .toc for
    every canonical section name, run AFTER a clean compile.

═══════════════════════════════════════════════════════════════════════
CHANGE LOG v3.6 → v3.7
═══════════════════════════════════════════════════════════════════════

Root motivation (June 2026):
  First paper written after the full A–K Communication-Layer upgrade
  (ZC88, The Log-Bridge Theorem). Two issues surfaced in review and are
  now formalised: (1) a long-standing giftbox header that was unreadable
  (gold-on-pale-gold), and (2) the need to lock in the out-of-box prose
  quality that the v3.6 upgrade was built to produce, so later papers do
  not regress to box-only writing. ZC88 v2 is the designated reference.

UPG-30 (PROSE FLOOR — BINDING for the main arc):
  Every new ZC paper (ZC88+) must carry Bridge Prose at its seams that
  passes the §31.3 WHY-test as a MINIMUM, not an aspiration. Concretely:
    - At least one stakes-bearing (not box-narrating) paragraph before
      each major result box in the main derivation arc.
    - At least one "so what / what this lets us do" passage that an
      outsider can read without opening a box.
  ZC88 v2 (LogBridge) is the calibration reference: the unboxed paragraphs
  between the COR box and the FIND box ("the corollary collapses the
  apparent distance … the next question is whether they also share a step
  size") are the floor, not the ceiling. A standalone ZC paper MAY still
  be prose-incomplete at the Edition seams (§31.6 split stands), but the
  WITHIN-paper arc must meet this floor. See Section 31.3 / 31.6.

UPG-31 (HEADER CONTRAST — BINDING for box definitions):
  Every box's fonttitle colour must be legible on that box's colback.
  Light-title-on-light-background (the giftbox bug: \color{giftgold} on
  giftbg) is prohibited. The canonical fix is the !XX!black darkening
  already used by derivedbox/openqbox/keybox/genealogybox — e.g.
  \color{giftgold!20!black}. New specialist boxes added under Extension
  Freedom (Section 27) must satisfy this at definition time.
  Implemented in Preamble v3.6 (giftbox). Audit note: nobelbox, predbox,
  fsbox use raw colours (nobelteal, tier1col, tier4col) that are already
  dark enough on their backgrounds and were left unchanged; if any future
  recolouring lightens them, UPG-31 applies.
  RELATIONSHIP TO UPG-32 (v3.8): UPG-31 fixed ONE existing box (giftbox)
  under the original light-background convention. UPG-32 introduces a
  SECOND, separate convention (dark-bar, coltitle=white) for new boxes
  going forward. Both satisfy "legible title," by different means; UPG-31
  remains binding for any future light-background box, UPG-32 governs the
  eleven boxes it registers.

═══════════════════════════════════════════════════════════════════════
CHANGE LOG v3.5 → v3.6
═══════════════════════════════════════════════════════════════════════

Root motivation (June 2026):
  Shadow Council session (Part K integration review). Ougit's observation,
  long-felt but only now articulated: "มีแต่กล่องมาก แต่ไม่มีอะไรข้างนอก
  ที่ทำให้คนภายนอกเข้าใจ story ของมัน — ภาษาที่เชื่อมให้คนเข้าใจ."
  Audit confirmed it numerically: Part K is ~79% box/table/abstract
  content; the ~21% prose outside the boxes is expert-to-expert
  connective tissue that assumes the reader already knows the ZC corpus.
  The corpus has Mathematics Memory (boxes), Failure Memory (PM scars),
  and Intuition Memory (Discovery, v3.5) — but no Communication Layer:
  no on-ramp for an outsider, no "so what", no master notation key,
  no map-not-reality stance inside the Edition.
  v3.6 adds the Audience & Prose Layer to fix this. It governs the
  writing OUTSIDE the boxes — the part that carries the story.

  Feynman (session): "The boxes are the skeleton. The prose should be
  the muscle. Right now the muscle is just ligament — it connects bones
  but it cannot lift anything." Dirac (dissent, accommodated): "Do not
  inflate the equations with prose. Meaning lines must be OPTIONAL and
  must never enter a proof." Both are honoured below.

CHANGES IN v3.6:

UPG-24 (AUDIENCE TIERS — NEW):
  Every CRF document now has a declared primary reader. Three tiers:
    Tier 0 — Outsider     (no CRF background; needs the story)
    Tier 1 — Practitioner (knows CRF; reads for results)
    Tier 2 — Auditor      (verifies provenance; reads the boxes/IDs)
  The boxes serve Tier 2. The prose outside the boxes must serve Tier 0
  and Tier 1. See Section 31.

UPG-25 (READER'S ON-RAMP — NEW, MANDATORY for Parts; OPTIONAL for ZC):
  Each Complete-Edition Part opens with a short plain-language On-Ramp
  ("If you are just arriving") before the first technical Part-cluster.
  Standalone ZC papers may include a one-paragraph On-Ramp in Background.
  See Section 31.2.

UPG-26 (CONNECTIVE PROSE — "WHY", NOT JUST "WHAT" — NEW):
  Prose between boxes must answer "why does this matter / why is this
  surprising", not merely narrate sequence ("ZC85 did X, then ZC86 did
  Y"). A box states the result; the prose around it states the stakes.
  See Section 31.3.

UPG-27 (PHYSICAL-MEANING LINE — NEW, OPTIONAL):
  A THM/FIND box MAY carry one closing plain-language line via the
  \physmeaning{...} convention ("what this means physically"). OPTIONAL
  by Dirac's constraint; never load-bearing; never part of a proof.
  See Section 31.4.

UPG-28 (MAP-NOT-REALITY STANCE — NEW, MANDATORY at volume level):
  The epistemic stance "CRF is a map, not the territory" (CLM-RN01,
  DEF-RN05; previously only in the Genesis Addendum draft) must appear
  in the Edition front matter and be referenceable from any Part.
  See Section 31.5.

UPG-29 (BRIDGE PROSE — prose leads, boxes follow — v3.6 amendment):
  States the positive target behind UPG-26: a CRF document should read
  as mostly prose punctuated by boxed evidence, not mostly boxes with
  thin connective tissue. Target ~50/50 BY JUDGMENT (direction, not
  quota); reach it by ADDING prose, never by cutting boxes (No-Loss).
  Bridge Prose is primarily an integration-time deliverable (standalone
  first, Edition connects). Extends Extension Freedom (Section 27) to
  NARRATIVE: the integrating AI may add bridge prose on its own judgment,
  provided it overrides no box, derives no new claim, and is marked
  % [BRIDGE-PROSE: ...] in source. Pilot: Part K (ZC83–87).
  See Section 31.7.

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
  UPDATED BY v3.8 / UPG-32: the Discovery Note is now RENDERED BY
  DEFAULT via \discoverybox (dark-bar), rather than left commented out.
  PWA-20 (PWA Note v3.4) records that "comment-only silently reads as
  skip" fired twice in one arc (ZC128.4, ZC128.5) precisely because the
  box was optional-by-default; the fix is to make the promote/omit
  decision explicit on every paper, per box, not to default it away.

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
  NOTE (v3.8): ZC183+ standalones commonly use a fontspec + Latin Modern
  OTF setup (see Preamble v3.9 usage note) even without Thai content —
  this remains a paper-level choice, not a Style Guide requirement.

---

2. Color Palette (EXPANDED v3.4; v3.9 Preamble adds the extended-box
   palette — see Preamble Section 11; not reproduced here since colors
   now live centrally in the Preamble rather than being re-listed per
   Style Guide version)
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

%% v3.9 EXTENDED colors (Preamble Section 11 — see that file for the full
%% set: discindigo/softdisc, chainslate/softchain, atomicplum/softatomic,
%% pmbrown/softpm, obsteal/softobs, hypviolet/softhyp, notred/softnot,
%% probegrey/softprobe, gapamber/softgap, correctgreen/softcorrect).
%% Reproduced in the Preamble, not duplicated here, to avoid the two files
%% drifting out of sync again (the root cause of this v3.8 update).

---

3. Box Styles (EXPANDED v3.4 — Six Core + Three Optional Specialist;
   EXTENDED v3.8 — see Section 3B for the eleven dark-bar boxes)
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
  fonttitle=\bfseries\color{giftgold!20!black},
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
  v3.8 FURTHER AMENDS: the eleven Section 3B boxes are also now permitted,
  bringing the total registered set to 21 (10 canonical + 11 extended).
  The prohibition is updated again to: "ห้ามใช้ box style ที่ไม่อยู่ใน
  v3.8 canonical+extended list (21 boxes)" except under Extension Freedom.

---

3B. Extended Box Vocabulary — Dark-Bar Style (NEW v3.8, UPG-32)
=================================================================

Box definitions themselves are maintained centrally in
CRF_ZC_Preamble_v3_1.tex, Section 11 (in-file content version v3.9), so
that a single edit keeps every standalone paper's \input in sync — this
is the direct fix for the root cause of this v3.8 update (definitions
copy-pasted per-paper, drifting silently). This Style Guide section
registers the RULES; see the Preamble for the literal \newtcolorbox code.

STYLE CONVENTION: fonttitle=\bfseries, coltitle=white, on a solid
colframe title bar — the "dark-bar" convention, distinct from the
!XX!black-on-light convention of Section 3's ten boxes (both legal;
UPG-31 governs the light convention, UPG-32 governs this one).

USAGE TABLE — EXTENDED (v3.8):

| Box           | Purpose                                     | Original-style counterpart |
|---------------|----------------------------------------------|----------------------------|
| discoverybox  | Discovery Note, RENDERED BY DEFAULT          | (was: comment-only field, now superseded per PWA-20) |
| chainbox      | The Direct Derivation Chain (UPG-33)         | none (new section type) |
| atomicbox     | Atomic Registry section specifically         | formalbox (still correct elsewhere) |
| pmbox         | PM-/scar entries                             | openqbox (PM use) |
| obsbox        | OBS-tier findings                            | derivedbox (OBS use) |
| rlayerbox     | R-Layer Research Note                        | layerbox |
| hypbox        | HYP-tier conjectures                         | (new tier; no prior box) |
| notresultbox  | NOT-results (mapped boundaries)              | (new species; see 22A) |
| probebox      | Instrument-audit / verification content      | formalbox (PWA record use) |
| gapbox        | GAP items                                    | openqbox (GAP use) |
| correctionbox | Correction/erratum, NOT a PM scar             | (new species; see 22B) |

RULE (one convention per paper): where a box above has an original-style
counterpart, BOTH satisfy the same structural gate (e.g. either layerbox
or rlayerbox satisfies "R-Layer Research Note present"). A paper picks
ONE style per atomic-unit type and holds it throughout that paper. Mixing
styles for the same unit type within one paper is a readability defect,
not a compile error — flag it in review, do not silently accept it.

RECOMMENDATION: new papers (ZC183+) should default to the dark-bar style,
as it is now the majority corpus convention. Older papers under the
original style are NOT required to be retrofitted (No-Loss; retrofit is
optional and incremental, same principle as the Bridge Prose retrofit
policy of Section 31.7).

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
|--------------|--------------------------------|--------------------------------------------|
| ε_EM         | \varepsilon_{\rm EM}          | EM-sector instability floor              |
| ε_W          | \varepsilon_{\rm W}           | Weak-sector instability floor            |
| ε_univ       | \varepsilon_{\rm univ}        | Universal (bridge-consistent) floor      |
| ε_can        | \varepsilon_{\rm can}         | Canonical TLS floor (historical)         |
| ε_can^SC     | \varepsilon_{\rm can}^{\rm SC}| Self-consistency fixed point             |
| ε_can^TLS    | \varepsilon_{\rm can}^{\rm TLS}| TLS spectral fixed point                |
| C_EM         | C_{\rm EM}                    | EM sector Born-chain weight = 1+x        |
| C_W          | C_{\rm W}                     | Weak sector Born-chain weight = 1+2x     |
| C_ref        | C_{\rm ref}                    | Geometric mean reference weight          |
| x_exact      | x_{\rm exact}                  | n·ε_univ (exact)                         |
| δα/α         | \delta\alpha_{\rm EM}/\alpha_{\rm EM} | EM bridge gap                    |
| δ(sin²θ_W)   | \delta(\sin^2\!\theta_W)      | Weak bridge gap                          |

PREDICTION TIER SYMBOLS (NEW v3.4 — from ZC64):

| Symbol   | Meaning                                                          |
|----------|-------------------------------------------------------------------|
| T1       | Tier 1: directly testable against current PDG/CODATA            |
| T2       | Tier 2: simulation-testable at R_0                               |
| T3       | Tier 3: requires R-layer bridge                                   |
| T4       | Tier 4: cosmological / long-range                                |

---

6. Document Structure Rules (UNCHANGED v3.3; canonical order EXTENDED v3.8)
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

EXTENDED SECTION LIST (v3.8 additions):

  Correspondence Note (UPG-34) — OPTIONAL, recommended
    Placement: In Background, immediately after the Numerical Summary
    keybox, before the "What the target gap required" physics-context
    subsection.
    When to use: see UPG-34 trigger conditions above.

  Discovery Note — now RENDERED BY DEFAULT via \discoverybox
    Placement: unchanged from v3.5 (immediately after Companion Papers
    box, before Pre-Work Audit).
    Change: the promote/omit decision must be made explicitly per paper
    (PWA-20); do not leave the header comment as the only trace.

  The Direct Derivation Chain (UPG-33) — mandatory-recommended ZC≥183
    Placement: after the Atomic Registry (and optional Reframe Marker),
    before the R-Layer Research Note.

  Provenance and Governance (UPG-35) — recommended
    Placement: \section*{}, after the Genealogy Map, before the Closing
    Sentence. Must use \addcontentsline{toc}{section}{Provenance and
    governance} (PWA-35 — check the .toc, not just the compile).

  FULL CANONICAL ORDER, v3.8 (for reference; supersedes no prior rule,
  only adds the three new optional/recommended sections at their fixed
  points):
    Title / Author / Date
    Abstract
    Table of Contents
    Background
      [Reader's On-Ramp, optional]
      Numerical Summary (keybox)
      [Correspondence Note, NEW v3.8, optional]
      Physics context subsections
      Scope Exclusion (keybox)
      Companion Papers (keybox)
      Discovery Note (\discoverybox, rendered-by-default v3.8)
      Pre-Work Audit Record (formalbox)
    Atomic-unit sections (DEF/LEM/THM/COR/FIND/CONJ/GAP/PM/OBS/HYP/
      NOT-result, in that rough order)
    Canonical ε Reference Table (ZC65+)
    Master Status Table
    Atomic Registry
    [Reframe Marker, optional]
    [The Direct Derivation Chain, NEW v3.8, mandatory-recommended ZC≥183]
    R-Layer Research Note (mandatory ZC≥52)
    [Numerical Recap, recommended]
    Genealogy Map (mandatory ZC≥53)
    [Provenance and Governance, NEW v3.8, recommended]
    Closing Sentence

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
|---------------------|------------------------------------------------------|------------|
| Theorem             | Proved formally from axioms                        | formalbox  |
| Exact               | All inputs exact; no approximation (NEW v3.4)     | formalbox  |
| Near-Formal         | Derivation correct + interpretive step             | formalbox or derivedbox |
| Finding             | Numerical/empirical pattern                        | derivedbox |
| Conjecture          | Plausible, not proved                              | derivedbox |
| Candidate           | Empirical identity, gap <5%, not yet proved        | derivedbox |
| Confirmed           | Simulation/measurement, multiple seeds             | derivedbox |
| Prediction          | Zero-parameter prediction, testable externally     | predbox or derivedbox |
| Open                | Open gap, not closed                               | openqbox / gapbox (v3.8) |
| Inherited           | Gap from parent paper, still open                  | openqbox / gapbox (v3.8) |
| Registered          | PM/scar formally registered                        | openqbox or derivedbox / pmbox (v3.8) |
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
| Hypothesis (HYP)    | Held pending a second independent domain, DEF-RN06 (NEW v3.8) | hypbox |
| Not-Result          | Frontier probed and ruled out; mapped boundary, NOT a defect (NEW v3.8) | notresultbox |
| Correction          | Erratum/refusal that does NOT imply a PM failure (NEW v3.8) | correctionbox |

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

10. Prohibitions (EXPANDED v3.4; EXTENDED v3.8)
==================================

[All v3.3 prohibitions preserved verbatim]

AMENDED PROHIBITION (v3.4):
  v3.3: "ห้ามใช้ box style อื่นนอกจาก 6 ที่กำหนด"
  v3.4 AMENDMENT: ห้ามใช้ box style ที่ไม่อยู่ใน 10 canonical boxes
  ที่กำหนดใน v3.4 Section 3 ยกเว้น Extension Freedom Declaration (Section 27)

AMENDED PROHIBITION (v3.8):
  ห้ามใช้ box style ที่ไม่อยู่ใน 21 canonical+extended boxes (10 จาก v3.4
  Section 3 + 11 จาก v3.8 Section 3B) ยกเว้น Extension Freedom Declaration
  (Section 27). ห้าม mix ระหว่าง original-style กับ dark-bar-style สำหรับ
  atomic-unit type เดียวกันภายใน paper เดียว (readability rule — ไม่ใช่
  compile error แต่ต้อง flag ใน review).

ADDITIONAL v3.4 PROHIBITIONS:
  - ห้ามใช้คำว่า "approximation error" เมื่อ residual เกิดจาก observation
    precision → ใช้ "observationally bounded" (ZC70/PM-ZC70-01)
  - ห้าม conflate ε_TLS กับ ε_univ โดยไม่ระบุ layer context
    → ต้องระบุ spectral-layer หรือ bridge-layer (PWA-8)
  - ห้าม apply universal ε₀ ใน bridge equation โดยไม่ผ่าน PWA-7
    → sector-floor audit required (ZC66+)
  - ห้าม apply spectral eigenvalue จาก external source โดยไม่ระบุ convention
    → PWA-9: adjacency-based vs normalized Laplacian must be declared

ADDITIONAL v3.8 PROHIBITIONS:
  - ห้ามปล่อย Discovery Note เป็น comment-only field โดยไม่ตัดสินใจอย่าง
    ชัดเจนว่าจะ render หรือไม่ (PWA-20) — การไม่ตัดสินใจ = default skip,
    ซึ่งเป็นความผิดพลาดที่ถูกบันทึกซ้ำสองครั้ง (ZC128.4, ZC128.5)
  - ห้ามใช้ Correspondence Note (UPG-34) เพื่อ derive หรือ claim สิ่งใหม่ —
    section นี้อธิบาย vocabulary เท่านั้น ไม่ใช่ที่สำหรับผลลัพธ์
  - ห้าม merge Genealogy Map กับ Provenance and Governance เข้าด้วยกัน —
    ทั้งสองเป็นคนละ species (structured tree ของ atomic objects vs. prose
    lineage + governance checklist)
  - ห้ามใช้ \section* สำหรับ section ใดๆ (รวม Provenance and Governance)
    โดยไม่ใส่ \addcontentsline{toc}{section}{...} — PWA-35 บังคับตรวจ .toc
    หลัง compile สะอาด ไม่ใช่แค่ตรวจ error count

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

EQ-7 (NEW v3.8) — THE DIRECT DERIVATION CHAIN ARRAY (UPG-33):
  Use \[ \begin{array}{rcl} ... \end{array} \] inside \chainbox, one
  logical step per row, with a downward or rightward arrow
  (\downarrow, \Longleftrightarrow, \Rightarrow) between rows marking
  the TYPE of step (guard/test, algebraic equivalence, conclusion).
  Keep each row to one line of content; if a row needs more, it belongs
  in the "Reading" paragraph below the array, not in the array itself.
  See Preamble \chainbox and Template v5 Section "The Direct Derivation
  Chain" for the full pattern.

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

  # NEW v3.8 — .toc structural gate (PWA-35): run AFTER a clean compile,
  # not instead of one:
  grep -E "(Genealogy Map|Provenance and governance|R-Layer Research Note|
  Atomic Registry|Master Status Table)" filename.toc \
    || echo "PWA-35: a canonical section is missing from the .toc"

  # NEW v3.8 — Discovery Note render check (PWA-20):
  grep -c "begin{discoverybox}" filename.tex \
    || echo "PWA-20: Discovery Note not rendered — confirm this was a
    deliberate omission, not a default skip"

---

14. Quick Diagnostic Checklist (UPDATED v3.4; EXTENDED v3.8)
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
  □ R-Layer Note present (if ZC ≥ ZC52) — via layerbox OR rlayerbox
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
  □ NEW v3.7 (UPG-30): ≥1 stakes-bearing prose paragraph before each major
    result box in the main arc; ≥1 outsider-readable "so what" passage
    (WHY-test of §31.3 met; ZC88 v2 is the floor)
  □ NEW v3.7 (UPG-31): every box fonttitle legible on its colback
    (no light-on-light; use !XX!black darkening)
  □ NEW v3.8 (UPG-32): every extended box's title legible (coltitle=white
    on a solid dark colframe bar); no style-mixing for one atomic-unit
    type within the paper
  □ NEW v3.8 (UPG-33): Direct Derivation Chain present if the paper's
    central move is a multi-step reduction or a layer-lift (ZC≥183); if
    absent, a one-line comment states why
  □ NEW v3.8 (UPG-34): Correspondence Note present if any trigger
    condition applies (risky vocabulary overlap with standard physics /
    spatial / causal terms)
  □ NEW v3.8 (UPG-35): Provenance and Governance section present (or
    its omission explicitly justified in a comment)
  □ NEW v3.8: Discovery Note promote/omit decision made explicitly
    (grep for \begin{discoverybox}, not just the header comment — PWA-20)
  □ NEW v3.8 (PWA-35): .toc grepped for every canonical section name
    AFTER a clean compile — a starred section without \addcontentsline
    can vanish from the .toc while the PDF still looks complete

---

15. Change Management (UPDATED v3.4; EXTENDED v3.8)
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
  v3.5 (May 2026):   Discovery Memory Layer (UPG-20), Failure Topology
                     Pattern Types (UPG-21), Closing Tone Diversity
                     (UPG-22), Reframe Marker (UPG-23)
  v3.6 (June 2026):  Audience & Prose Layer (UPG-24..29): audience tiers,
                     Reader's On-Ramp, connective "why" prose, physical-
                     meaning line, map-not-reality stance, Bridge Prose
  v3.7 (June 2026):  Prose floor (UPG-30) + header contrast fix (UPG-31,
                     giftbox)
  v3.8 (July 2026):  Registration pass for ZC183–190-era practice:
                     - Extended Box Vocabulary, dark-bar style, 11 boxes
                       (UPG-32; definitions in Preamble v3.9 §11)
                     - The Direct Derivation Chain (UPG-33, new section)
                     - Correspondence / Notation-Discipline Note (UPG-34,
                       new optional Background section)
                     - Provenance and Governance (UPG-35, new closing
                       section, distinct from the Genealogy Map)
                     - Discovery Note now rendered by default (PWA-20
                       folded in as a binding default-avoidance rule)
                     - Canonical section order table updated (Section 6)
                     - Status vocabulary extended: Hypothesis (HYP),
                       Not-Result, Correction (Section 9)
                     - New prohibitions: no un-decided Discovery Note, no
                       new claims inside a Correspondence Note, no merging
                       Genealogy Map with Provenance and Governance, no
                       \section* without \addcontentsline (Section 10)
                     - New equation rule EQ-7 (chain array format)
                     - Quick Diagnostic Checklist extended (Section 14)
                     - PWA-34 ("open the rule, not the example") and
                       PWA-35 ("check the .toc, not just the compile")
                       formally carried into this Style Guide from the
                       PWA Note, where they had been recorded but never
                       cross-referenced here

---

16. Column Width Quick Reference (UNCHANGED v3.3)
===================================================

[All v3.3 presets preserved verbatim]

---

17. Example Document Template (UPDATED v3.4; pointer updated v3.8)
================================================================

  ┌─ SINGLE SOURCE OF TRUTH (v3.8) ─────────────────────────────────┐
  │ The CANONICAL, ready-to-fill ZC paper template is the file       │
  │   CRF_ZC_Paper_Template_v5.tex                                   │
  │ It supersedes CRF_ZC_Paper_Template_v4.tex, _v3.tex, and the      │
  │ older CRF_ZC_Paper_Template.tex (no suffix) — all now historical. │
  │ Start every new ZC paper by copying v5, not by retyping the      │
  │ snippet below. The snippet here is illustrative only and may lag │
  │ the file; if they differ, the v5 FILE wins.                      │
  │ v5 inputs CRF_ZC_Preamble_v3_1 (in-file content v3.9 — adds the  │
  │ eleven extended boxes, Section 11) and carries the audience-tier │
  │ header (UPG-24), optional On-Ramp (UPG-25), the Correspondence   │
  │ Note (UPG-34), a rendered-by-default Discovery Note, the Direct  │
  │ Derivation Chain (UPG-33), and the Provenance and Governance      │
  │ closing section (UPG-35).                                        │
  └──────────────────────────────────────────────────────────────────┘

[The illustrative snippet below is UNCHANGED from v3.4/v3.6 and is
preserved verbatim for historical reference; it predates the v3.8
additions and does not show the Correspondence Note / Direct Derivation
Chain / Provenance and Governance sections. Consult
CRF_ZC_Paper_Template_v5.tex directly for those. No content deleted here
— see the pointer box above for what actually governs new papers now.]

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

18. Pre-Work Audit Protocols (EXPANDED v3.4 — PWA-1 to PWA-9; see PWA
    Note v3.4 for PWA-10 through PWA-35, cross-referenced not
    reproduced here to avoid the two documents drifting apart again)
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

  [PWA-10 through PWA-33 are maintained in CRF_PWA_Scattered_Knowledge_Note
  (currently v3.4), not reproduced here. Two are cross-referenced by name
  in this v3.8 update because they now bind directly on Style Guide
  compliance: PWA-34 ("open the rule, not the example" — verify a new
  paper's shape against THIS document and the Governance Manifest
  directly, not against a sibling paper's possibly-drifted shape) and
  PWA-35 ("check the .toc, not just the compile" — see Section 13/14
  above). Future Style Guide versions should consider whether more of
  the PWA chain belongs here as it grows past PWA-35.]

PWA-LOCATION MAP (updated v3.4):

  Part A → Axioms 0-12, Law 4, Key Identity (THM-Z101)
  Part B → TLS Layer, SO(3) attractor, Foundational Trilogy (XIII),
           Matter Split, ε₀ chain constants, K-cluster, T_avg, Jaynes identity
  Part C → ZC14-ZC19, Self-Applying, Bridge Spont→Agent, MB v1 pointer
  Part D → Lie Bridge, α_EM, R₁ layer, Force Hierarchy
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

19. R-Layer Research Note Protocol (UNCHANGED v3.3; box choice EXTENDED v3.8)
=====================================================================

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

EXTENDED NOTE (v3.8): the box above may be \rlayerbox instead of
\layerbox (dark-bar style, UPG-32); the table content and PWA-8
obligations are identical either way.

---

20. Genealogy Map Protocol (UNCHANGED v3.3)
=============================================

[All v3.3 rules preserved verbatim]

NOTE (v3.8): the Genealogy Map remains the structured Branch A/B/C tree
of atomic objects. It is now paired, but not merged, with the Provenance
and Governance section (Section 22C below) — see UPG-35.

---

21. Shadow Council Exclusion (UNCHANGED v3.3)
=============================================

[All v3.3 rules preserved verbatim]

---

22. Failure Stance Standardization (EXTENDED v3.5; v3.8 adds 22A/22B/22C)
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
  When the Complete Edition Index is next updated, Section "Cross-Part
  PM Registry" will group PMs by pattern type. This enables systematic
  identification of recurring failure modes across the programme.

22A. NOT-Results — A Distinct Species from a PM Scar (NEW v3.8)
------------------------------------------------------------------
A NOT-result is a frontier that was PROBED AND RULED OUT. It is not a
defect (a PM scar records something that went wrong and why it was not
an error; a NOT-result records something that was correctly tested and
came back negative). Consequences of the distinction:
  - A NOT-result opens/closes no GAP and promotes/retracts no atomic
    unit — it maps a boundary of the framework, full stop.
  - A NOT-result MUST state its kill condition (set in advance, before
    the test) and the routes tried, so the negative is reproducible
    rather than re-discovered by a later session.
  - Use \notresultbox (v3.8, dark-bar) or a dedicated subsection under
    the original openqbox/derivedbox convention — either is legal,
    same rule as the rest of Section 3B.
  - Maintain a running NOT-Result Register in the governing Bug &
    Hazard Register (already standing practice, formalised here).
  Precedent: NOT-ZC107-01 (CKM mixing not reproduced by ℤ₁₅ structure,
  three independent routes tested and rejected); NOT-ZC132-01 ("the
  space, not the inventory" — bound entanglement geometrically possible
  but δ-unreachable).

22B. Corrections — A Distinct Species from a PM Scar (NEW v3.8)
------------------------------------------------------------------
A Correction/erratum note does NOT imply a Phase Misalignment failure.
Use it when a paper refuses to adopt a measured constant (per DEF-RN06's
over-weld ban) or issues a version-bump fix that is not itself a scar —
e.g. "the coefficient is measured at X but not adopted because the lever
arm is too short" (ZC190's "What Is Refused" pattern) or a superseded-
theorem retention note (PWA-11). Use \correctionbox (v3.8, dark-bar).
Do not use a Correction where a PM scar is the honest description —
the test is whether something went wrong (PM) or whether a correct
measurement is being deliberately withheld from promotion (Correction).

22C. Provenance and Governance vs. the Genealogy Map (NEW v3.8, UPG-35)
------------------------------------------------------------------
See Section 6 for placement and Section 10 for the prohibition on
merging these two. In brief: the Genealogy Map answers "which atomic
objects, in which papers, feed this one" as a structured tree. Provenance
and Governance answers "how did this paper come to be written, which
governance rules fired, and how would a reader reproduce it" as prose.
A reader auditing objects wants the Map; a reader auditing METHODOLOGY
wants Provenance and Governance. Both are Tier-2 (Auditor) material in
the audience-tier sense (UPG-24), but they serve different audit
questions.

---

23. Atomic ID Naming Convention (UNCHANGED v3.3)
=================================================

[All v3.3 rules preserved verbatim]

NOTE (v3.8): NOT-results use the prefix NOT- (already standing corpus
practice, e.g. NOT-ZC107-01, NOT-ZC132-01, NOT-ZC141-01); Hypotheses use
HYP- (e.g. HYP-ZC133-01). Both prefixes are hereby formally added to the
Atomic ID vocabulary alongside DEF/CONJ/OBS/FIND/GAP/PM/THM/LEM/COR.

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

  [NOTE v3.8: this table is preserved verbatim from v3.4 for historical
  reference. The corpus has since integrated Parts J through T (see
  CRF_Complete_Index, current v17.29) — consult the Index's Master
  Navigation Table for the current Part list rather than this section,
  which is not maintained in step with Index releases.]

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

DIFFERENCE FROM THE CORRESPONDENCE NOTE (Section 6, UPG-34, NEW v3.8):
  - Variable Glossary: WHAT each symbol IS (a lookup table, no prose)
  - Correspondence Note: WHAT a term IS and IS NOT relative to an
    external/standard-physics reading (prose, fencing misreadings)
  A paper may use both; they answer different questions and neither
  substitutes for the other.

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
  - Custom box types ที่ไม่ขัดกับ 21 canonical+extended boxes ของ v3.8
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

KNOWN EXTENSIONS IN USE (as of v3.8):
  ZC65: giftbox — now canonical in v3.4
  ZC64: predbox + fsbox — now canonical in v3.4
  ZC70: nobelbox — now canonical in v3.4
  ZC64: DEF-ZC64-01 four-tier prediction classification — now Section 26
  ZC63: giftbox pattern pre-dates formal name (used for "The Gift" finding)
  ZC183+: discoverybox, chainbox, atomicbox, pmbox, obsbox, rlayerbox,
    hypbox, notresultbox, probebox, gapbox, correctionbox — used in
    ≥ 2 papers each (ZC183 through ZC190 and beyond); NOW CANONICAL in
    v3.8 (Section 3B, UPG-32), definitions registered centrally in
    Preamble v3.9 §11 per this Extension Freedom process working exactly
    as designed.

---

28. Discovery Memory Layer (NEW v3.5; DEFAULT RENDERING CHANGED v3.8)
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

RENDERING (CHANGED v3.8, UPG-32/PWA-20): the Discovery Note is now
  RENDERED BY DEFAULT via \discoverybox, not left as an optional
  commented-out block. PWA-20 (PWA Note v3.4) recorded that leaving the
  box optional caused it to be silently skipped twice in one arc
  (ZC128.4, ZC128.5) even though both papers' discovery origins clearly
  qualified for promotion. The rule going forward: every paper makes the
  promote/omit decision EXPLICITLY. If a paper's origin genuinely is
  "close the next gap in sequence" with nothing surprising, DELETE the
  box and say so in a one-line comment — do not leave a boilerplate box
  in either state without a decision having been made.

  \begin{discoverybox}[title={Discovery Note}]
  This paper began when <<< 1–2 sentences: the pre-proof observation >>>.
  The proof direction became clear only after <<< what changed/unlocked it >>>.
  \end{discoverybox}

PLACEMENT: immediately after Companion Papers box, before Pre-Work Audit.

WHEN TO PROMOTE (PDF-visible):
  - A numerical surprise that redirected the proof (e.g., 0.007% ratio
    that refused to vanish)
  - A failed probe that opened an unexpected route
  - A bottom-up pattern that preceded the top-down derivation
  - (v3.8) An author observation that seeded the paper's whole question,
    even outside a formal probe context (ZC185/ZC190 precedent)
  DO NOT promote for papers where the origin is simply "close the next
  gap in sequence" — but even then, DELETE the box and note why, rather
  than leaving the decision undocumented.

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
              ZC75 (algebraic bridge exact; P(t) evolution open),
              ZC185/ZC190 (a specific residual closed while naming
              exactly what is deferred or refused).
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
  canonical ε Reference Table and R-Layer Note. (v3.8: if this paper
  ALSO has a Direct Derivation Chain, UPG-33, the Reframe Marker comes
  first, then the Chain — the reframe is the pivot, the chain is the
  route taken after it.)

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

31. Audience & Prose Layer (NEW v3.6 — the writing outside the boxes)
======================================================================

PURPOSE:
  Sections 1–30 govern the boxes — the skeleton of every CRF document.
  Section 31 governs everything OUTSIDE the boxes: the connective prose,
  the on-ramps, the meaning lines, the story. This is the layer that
  decides whether a reader who is not already inside the CRF corpus can
  understand what they are looking at. Until v3.6 this layer was
  ungoverned, and the result was a corpus that is rigorous for auditors
  but opaque to everyone else.

  Governing principle: A box answers WHAT. The prose answers WHY and SO
  WHAT. If a paragraph outside a box only restates the sequence of boxes,
  it is doing the box's job, not the prose's job — rewrite it.

31.1  AUDIENCE TIERS (UPG-24)
------------------------------
  Three readers. Every document declares its PRIMARY tier; it should
  still leave a door open for the tier below.

  Tier 0 — OUTSIDER
    Has no CRF background. Does not know what δ, ε_univ, or Z_15 are.
    Needs: the story — what is CRF trying to do, why should anyone care,
    what does THIS document add. Served by: On-Ramp (31.2), Front Matter.

  Tier 1 — PRACTITIONER
    Knows CRF; reads for results and how they connect. Needs: connective
    prose that states the stakes (31.3), meaning lines (31.4), and (v3.8)
    the Correspondence Note (31.8) when vocabulary risks misreading.

  Tier 2 — AUDITOR
    Verifies provenance line-by-line. Needs: the boxes, Atomic Registry,
    PM scars, DO-NOT-RECONCILE markers, and (v3.8) the Direct Derivation
    Chain (31.9) and Provenance and Governance section (31.10).

  DECLARATION (in header comment of every Part and ZC paper):
    %% Primary audience tier: [0 / 1 / 2]
    %% On-ramp for tier below: [yes / n.a.]

  Default primary tiers:
    - Complete-Edition Part .......... Tier 1 (on-ramp to Tier 0 = yes)
    - Standalone ZC paper ............ Tier 1 (on-ramp optional)
    - Index .......................... Tier 1 + Tier 2
    - Front Matter (NEW) ............. Tier 0

31.2  READER'S ON-RAMP (UPG-25)
--------------------------------
  A short plain-language passage that lets a reader who just arrived
  orient before the technical content begins.

  MANDATORY for: every Complete-Edition Part (placed immediately after
    \tableofcontents \newpage, before the first \part{cluster}).
  OPTIONAL for: standalone ZC papers (one paragraph in Background).

  CONTENT RULES (an On-Ramp must do all four, in plain language):
    (a) One sentence: what CRF is, for a reader who knows nothing.
        Canonical form (reuse, do not re-invent): "CRF attempts to derive
        the constants and force structure of physics from a single
        primitive called Distinction (δ)."
    (b) One-two sentences: what THIS Part/paper adds to that programme.
    (c) The minimum vocabulary needed to read on (3–6 terms max), each
        glossed in one clause. Point to the Master Notation Key for more.
    (d) One sentence on stance: this is a map under construction, not a
        claim of final truth (link to Map-Not-Reality, 31.5).

  PROHIBITIONS:
    - No atomic IDs (THM-/FIND-/GAP-) in an On-Ramp. IDs are Tier 2.
    - No unglossed symbols. If ε_SC appears, it is glossed in-line.
    - No more than ~12 lines. The On-Ramp is a door, not a room.

  FORMAT (use keybox so it reads as orientation, not a result):

    \begin{keybox}[title={If you are just arriving --- Part [X] in plain
      language}]
    \sloppy
    <<< (a) what CRF is >>> <<< (b) what this Part adds >>>

    \textbf{Minimum vocabulary:}
    \textit{δ (Distinction)} --- <<< one clause >>>;\;
    \textit{ε floors} --- <<< one clause >>>;\;
    <<< 1–4 more >>>.
    Full symbol list: Master Notation Key (front matter).

    <<< (d) map-not-reality sentence; see front matter >>>.
    \end{keybox}

31.3  CONNECTIVE PROSE — "WHY", NOT JUST "WHAT" (UPG-26)
--------------------------------------------------------
  The prose BETWEEN boxes is where the story lives. Its job is to make a
  Tier-1 reader feel the stakes of the next box before they read it.

  THE TEST (apply to every inter-box paragraph):
    Strip out every atomic ID and every symbol. Does a sentence of
    actual meaning remain? If what remains is only "X was done, then Y
    was done", the paragraph has failed — it narrated the boxes instead
    of motivating them. Rewrite to answer at least one of:
      - Why was this open / why did it resist earlier attempts?
      - Why is the result surprising or non-obvious?
      - What does it let us do that we could not do before?

  GOOD (states the stakes):
    "ZC65's bridge was derived for the one deconfined sector, where the
    coupling grows. The Strong sector is the opposite case — it confines,
    its rung is negative. The honest question was whether a result proved
    on the easy side survives a sign flip; if it did not, the whole floor
    lattice would be EM-only."

  WEAK (narrates the boxes — forbidden as the ONLY prose):
    "ZC81 deferred the Strong running bridge. ZC86 closes it with
    THM-ZC86-01. See COR-ZC85-01."

  Narration of sequence is allowed as a SECOND sentence, after the stakes
  are stated. It may not stand alone.

  CALIBRATION: aim for at least one stakes-bearing sentence per box in
  the main derivation arc. Connective prose need not be long — two good
  sentences beat a paragraph of ligament.

31.4  PHYSICAL-MEANING LINE (UPG-27 — OPTIONAL)
------------------------------------------------
  A single plain-language line a THM/FIND box MAY carry, saying what the
  result means physically — for the Tier-1 reader who can follow the math
  but wants the picture.

  STRICT CONSTRAINTS (Dirac's conditions, binding):
    - OPTIONAL. Most boxes will not have one. Reserve for results whose
      physical meaning is not obvious from the statement.
    - Exactly ONE line. Plain language. No new symbols.
    - NEVER load-bearing: removing it must not affect the proof or any
      downstream result. It is a reading aid, not a claim.
    - NEVER inside the proof. Placed as the box's final line, after the
      statement/proof, prefixed so it is visibly not part of the argument.

  CONVENTION (define once in preamble; see Integration Script):
    \providecommand{\physmeaning}[1]{\par\smallskip
      {\small\itshape Physical reading: #1}}

  EXAMPLE (FIND-ZC83-01):
    ... \sqrt{\varepsilon_{\rm EM}\varepsilon_{\rm W}}=\varepsilon_{\rm univ}.
    \physmeaning{the universal bridge floor is the exact geometric mean
      of the two sector floors it sits between --- not an average chosen
      to fit, but forced by the same exponent structure that orders them.}

31.5  MAP-NOT-REALITY STANCE (UPG-28 — MANDATORY at volume level)
-----------------------------------------------------------------
  CRF describes a constructed map of physics from δ. It does not claim to
  BE physics. This stance (CLM-RN01, DEF-RN05) protects the work from
  being read as a claim of final/absolute truth, and it is honest about
  what a derivation-from-a-primitive can and cannot establish.

  Until v3.6 this lived only in the Genesis Addendum draft. v3.6 requires
  it in the Edition front matter (one short, public-facing statement),
  referenceable from any Part's On-Ramp.

  CANONICAL STATEMENT (front matter; reuse verbatim, do not paraphrase
  away the qualifier — Lexicon discipline):
    "CRF is a map, not the territory. It is an attempt to derive the
    structure of physics from a single primitive (Distinction, δ). Where
    a CRF quantity matches an observed constant, that is evidence the map
    is well-drawn in that region — not proof that δ is the substance of
    reality. The framework is offered as a falsifiable construction:
    every prediction carries the conditions under which it would fail."

  PLACEMENT:
    - Front Matter: full statement (Tier 0).
    - Part On-Ramp: one-sentence pointer to it (31.2d).
    - Public-facing summaries: must include it; must not be dropped for
      brevity (it is the honesty clause, not decoration).

31.6  BRIDGE PROSE — prose leads, boxes follow (UPG-29 — v3.6 amendment)
------------------------------------------------------------------------
PURPOSE:
  31.3 fixed the WORST failure (prose that only narrates the boxes).
  31.7 states the POSITIVE target it was reaching for. A good physics
  paper is mostly prose with a few boxed results, not mostly boxes with a
  little connective tissue. The CRF corpus grew the other way --- the
  governance machinery rewards producing correct boxes and is silent on
  prose, so prose was quietly squeezed out until a typical Part was
  ~80% box / ~20% prose. 31.7 corrects the imbalance WITHOUT discarding
  the boxes (which are CRF's beyond-standard strength).

  Root articulation (Ougit, June 2026): "เรามีกล่องเยอะแล้ว แต่ไม่มี
  คำอธิบายที่อยู่นอกกล่องเพื่อสื่อสารให้คนนอกเข้าใจว่าเราทำอะไร เกิดอะไรขึ้น."
  The boxes answer WHAT. Bridge Prose is the writing OUTSIDE the boxes
  that answers WHY / WHAT HAPPENED / WHAT IT MEANS, in continuous prose a
  newcomer can read straight through.

THE TARGET RATIO (~50/50 BY JUDGMENT, not by count):
  Aim to move from ~80/20 toward roughly half prose, half boxes/tables —
  but this is a direction, not a quota. The real test is downstream of any
  number:
    "Can an outsider read the prose straight through and understand what
     was done and why, WITHOUT opening a single box? And can an auditor
     still open the boxes for the verifiable core?"
  If both are true, the ratio has found its own level. Synthesis clusters
  will sit lower on prose; narrative results (e.g. a time bridge) higher.
  Do NOT delete boxes to hit a ratio (violates No-Loss). Reach the balance
  by ADDING prose, not by cutting the verifiable core.

WHAT BRIDGE PROSE IS:
  Continuous, unboxed, academic-but-readable paragraphs placed at the
  seams of a paper — before a cluster's first technical box, between major
  boxes, and at hand-offs between papers in a Complete-Edition Part. It
  carries the story; the boxes punctuate it with evidence. Tone: the prose
  of a strong journal paper (Einstein 1905, BCS, Maldacena) — precise,
  flowing, no jargon a first-time reader cannot follow, no atomic IDs, no
  raw display equations. Numbers may appear inline when they carry the
  point ("gaps of less than a tenth of a percent").

PLACEMENT (where the seams are):
  - Immediately after a cluster \part heading / paper embed marker, BEFORE
    the abstract or first box: a 2–4 paragraph on-ramp into THIS paper's
    story (distinct from the Part-level Reader's On-Ramp of 31.2, which is
    Tier-0 orientation for the whole Part).
  - Between major result boxes where a reader needs the "why" before the
    "what".
  - At paper-to-paper hand-offs inside a Part, closing one thread and
    opening the next.

THE STANDALONE-vs-EDITION SPLIT (important):
  A standalone ZC paper MAY be incomplete in its prose — that is allowed.
  The Complete Edition is where the seams are sealed. Per the existing
  CRF principle "standalone first, Edition connects": Bridge Prose is
  primarily an INTEGRATION-TIME deliverable. The integrator (human or AI)
  adds the prose that makes the papers read as one story when they are
  brought together.

EXTENSION FREEDOM FOR NARRATIVE (extends Section 27):
  Section 27 (Extension Freedom Declaration) granted writers the right to
  ADD box types without waiting for a Style-Guide upgrade. v3.6 extends
  the same freedom to NARRATIVE: when the integrating AI sees that a paper
  lacks the prose a reader needs — a missing bridge, an unexplained leap,
  a result with no stated stakes — it MAY add Bridge Prose on its own
  judgment, without prior rule approval, PROVIDED:
    (1) it does not alter, contradict, or override any box (the box
        remains the source of truth; if prose and box disagree, the box
        wins and the prose is the bug);
    (2) it introduces NO new claim, number, or result not already
        established in a box (Bridge Prose EXPLAINS, it does not DERIVE);
    (3) it is marked in source so it is auditable (see marker below).

SOURCE MARKER (mandatory, for auditability / No-Loss):
  Every integration-added prose block carries a LaTeX comment marker on
  the line above it:
    % [BRIDGE-PROSE: integration-added, Extension Freedom narrative, v3.6 §31.6]
  This lets any later reader distinguish standalone-origin prose from
  Edition-integration prose, and lets a provenance scan find every added
  block. Removing the marker is a No-Loss violation.

THE "WHY" TEST STILL APPLIES:
  Bridge Prose must pass the 31.3 test (strip IDs and symbols; meaning
  must remain). It must not become decorative padding. Two strong
  paragraphs beat a page of atmosphere.

CALIBRATION EXAMPLE (Part K, the pilot):
  Part K (ZC83–87) is the first Part with full Bridge Prose. Each of its
  five papers opens with a 3-paragraph unboxed bridge at the embed seam,
  no box removed, every block marked. It is the reference pattern for
  retrofitting Parts A–J later. (Retrofit is incremental and optional;
  not retroactively mandatory — see Backward Compatibility.)

31.8  CORRESPONDENCE / NOTATION-DISCIPLINE NOTE (NEW v3.8, UPG-34)
------------------------------------------------------------------
PURPOSE:
  Serves Tier 1 specifically. A CRF paper's vocabulary frequently reuses
  a surface term from mainstream physics or everyday geometry ("graph,"
  "diameter," "clock," "frame," "angle," "selector") for a structurally
  different CRF object. Without an explicit fence, a Tier-1 reader
  (who knows enough physics to have a prior for the term) will import
  the external meaning and misread the result — sometimes in a way that
  makes the CRF claim look stronger or weaker than it is.

CONTENT RULE:
  One short paragraph per risky term: what it IS (CRF-native), what it
  is NOT (the external reading to fence off), optionally why the surface
  collision arose. Close with one sentence on why the distinction matters
  for the rest of the paper. See Section 6 (v3.8) for placement.

PROHIBITIONS:
  No atomic IDs. No new claims — this section explains vocabulary, full
  stop; if a paragraph here starts deriving something, it belongs in the
  body instead.

PRECEDENTS: ZC190 §2 (fencing "graph"/"diameter" against a spatial
  lattice, "k" against a physical constant, "sweeps per hop" against a
  propagation speed); ZC185 §2 (fencing "selector" against causal
  independence, "reducing an equality" as a defined term of art).

31.9  THE DIRECT DERIVATION CHAIN (NEW v3.8, UPG-33)
------------------------------------------------------------------
See Section 6 (placement) and EQ-7 (Section 11 of the equation rules) for
the full specification. In brief: this is a Tier-2 (Auditor) convenience
that compresses a multi-step reduction or layer-lift into one visual
chain, so a reader checking provenance does not have to reconstruct the
logical order from prose. It is a SUMMARY of the derivation already
given in full elsewhere in the paper — it introduces no new content.

31.10  PROVENANCE AND GOVERNANCE (NEW v3.8, UPG-35)
------------------------------------------------------------------
See Section 6 (placement), Section 22C (relationship to the Genealogy
Map). Serves Tier 2 specifically: not "which objects" (the Map's job)
but "how was this written, which rules held, how do I check it myself."

---

31.11.5  VISUAL RHYTHM — LIGHT/DARK ALTERNATION (NEW, same pass)
------------------------------------------------------------------
PRINCIPLE: box colour is a semantic lock ACROSS THE WHOLE CORPUS (red =
Open/Gap, blue = Formal, etc., in every paper from ZC50 to ZC190+) — it
is not, and must never become, a function of a box's page position
within one paper. A gradient or alternation scheme applied by re-tinting
EXISTING box types would break the one property that makes the colour
system valuable: a reader recognises a box's kind at a glance, in any
paper, without reading the title.

CONSEQUENCE FOR NEW SECTIONS: when a genuinely NEW section type is
registered (as UPG-34 and UPG-35 were, this pass), it has no prior
colour lock — this is the ONE moment a colour choice is free, and it
should be spent deliberately: pick a colour that creates light/dark
CONTRAST against whatever box sits immediately before and after it in
the canonical section order (Section 6), rather than reusing \keybox by
default. Two boxes are registered this way:
  correspbox — Correspondence Note (UPG-34). Placed between two gold
    \keybox instances in Background (Numerical Summary before,
    Companion Papers after); given a cool dark-bar slate tone
    (correspslate/softcorresp) specifically so the run reads
    light-dark-light rather than light-light-light.
  provbox    — Provenance and Governance (UPG-35). Placed immediately
    after the gold \genealogybox; given a warm dark-bar rust tone
    (provrust/softprov) specifically so the pairing reads light-dark
    rather than light-light going into the Closing Sentence.
Both are defined in Preamble Section 11 (addendum). USE THESE, not
\keybox, for these two specific sections going forward — this is now
the canonical choice, not an example among options, precisely because
an un-audited default (defaulting every orientation box to \keybox) is
what produced the monotony in the first place.

THE RULE, GENERALISED: before registering any future new section type,
check what box (by colour, not name) sits immediately before and after
it in the canonical order, and choose a colour that contrasts with both
if a suitable existing colour choice is not forced by the section's own
semantics (e.g. a GAP-adjacent new section might reasonably want to
avoid red regardless of neighbours, to not be mistaken for a Gap). This
is a one-time decision at registration; once shipped, the colour is
locked like every other box (No-Loss / CRF-Specific Lock apply from that
point on, same as any other box).

31.11  WHAT v3.6–v3.8 DO NOT CHANGE (closing note for Section 31)
-------------------------------------------------------------
  - No box style changes beyond what is explicitly logged (Sections 1–30
    for v3.0–v3.5; Section 3B/UPG-32 for v3.8's eleven additions).
  - No retroactive rewrite of Parts A–T. The Communication Layer
    (On-Ramp, Bridge Prose, \physmeaning, Map-Not-Reality, and now the
    Correspondence Note / Direct Derivation Chain / Provenance and
    Governance) is added going forward and may be retrofitted
    Part-by-Part or paper-by-paper. Existing content is preserved
    (No-Loss).
  - Bridge Prose and the v3.8 additions ADD to a paper; they never remove
    a box to change a ratio. ~50/50 is reached by addition only.
  - The boxes remain the source of truth for Tier 2. The prose layer
    never overrides a box; if prose and box disagree, the box wins and
    the prose is the bug.

---

═══════════════════════════════════════════════════════════════════════
APPENDIX: Backward Compatibility Notice (UPDATED v3.8)
═══════════════════════════════════════════════════════════════════════

Parts A→G compiled under v3.2/v3.3 are NOT retroactively modified.
They remain governed by v3.2/v3.3 conventions in their existing forms.

v3.4/v3.5 apply to all new ZC papers (ZC72+), revisions, and Part I+.

v3.6 (Audience & Prose Layer) applies to:
  - All new Complete-Edition Parts (On-Ramp mandatory; Bridge Prose
    expected at seams, ~50/50 by judgment).
  - All new and revised ZC papers (audience-tier declaration; On-Ramp
    optional; connective-prose test binding for the main arc). A
    standalone ZC paper MAY be prose-incomplete; the Edition seals seams.
  - The Edition Front Matter (Map-Not-Reality + Master Notation Key).
  - Retrofit is OPTIONAL and incremental; Part K is the designated pilot
    for both On-Ramp and Bridge Prose.
  - v3.6 adds NO new mandatory box; \physmeaning is optional; Bridge
    Prose adds only (never cuts a box — No-Loss).
  - Extension Freedom (Section 27) is extended to narrative: integration-
    added Bridge Prose is permitted on AI judgment, marked
    % [BRIDGE-PROSE: ...], overriding no box and deriving no new claim.

v3.7 (Prose Floor + Header Contrast) applies to all new ZC papers
  (ZC88+); UPG-30's floor is binding for the main arc, UPG-31's contrast
  fix is binding for all box definitions going forward.

v3.8 (Extended Box Vocabulary + Derivation Chain + Correspondence Note +
  Provenance/Governance) applies to:
  - All new ZC papers (ZC183+, and any paper written after this version's
    ratification), with the eleven Section 3B boxes, UPG-33/34/35
    sections, and the revised Discovery Note default all RECOMMENDED
    (several are "mandatory-recommended", meaning: use unless a one-line
    comment states why the paper's shape does not need it).
  - No new mandatory box in the strict CRF-Specific-Lock sense (the ten
    original canonical boxes remain the only ones with hard mandatory
    status: layerbox/rlayerbox for R-Layer, genealogybox for Genealogy
    Map — everything else in Section 3B is optional-but-recommended).
  - Existing papers (pre-ZC183) are NOT required to retrofit; retrofit is
    optional and incremental, same principle as Bridge Prose (31.6/31.7).
  - This is a pure registration pass: nothing in v3.1–v3.7 is altered,
    weakened, or superseded. Every rule, box, and status from prior
    versions remains in force exactly as written.

Where v3.5, v3.6, v3.7, and v3.8 differ:
  - v3.8 is the binding standard for box vocabulary and the three new
    section types, for new work.
  - v3.5/v3.6/v3.7 forms in existing Parts are preserved as historical
    record.

Lexicon Lock v4 sync exception (from v3.3): unchanged.
Extension Freedom (v3.4): unchanged, and its process is explicitly
  vindicated by this v3.8 update (see Section 27, "Known Extensions in
  Use").

═══════════════════════════════════════════════════════════════════════
END OF STYLE GUIDE v3.8
═══════════════════════════════════════════════════════════════════════
