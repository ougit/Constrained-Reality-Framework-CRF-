# Part U Build Checklist — the five things we forget (author item 4)

**Written from source this session, not memory. Each item names where the
format was verified.**

## 4.1 — Content forgotten

Verified inventory before assembly. Part U = 8 papers:

| # | paper | file | pages | status |
|---|---|---|---|---|
| ZC183 | The Sector Bridge and the Uncoupled Identity (v2) | /mnt/project | 16 | in project |
| ZC184 | The Register's Only Reader | /mnt/project | 14 | in project |
| ZC185 | The Angles of Three | /mnt/project | 13 | in project |
| ZC186 | Three Closures and a Shape (**v2 + FC-1 + FC-2**) | outputs | 14 | v1 in project; **v2 must be used** |
| ZC187 | The Engine on the Manifold | outputs | 14 | new |
| ZC188 | The Null of the Instrument | outputs | 12 | new |
| ZC189 | The Stopwatch Law | outputs | 11 | new |
| ZC190 | The Time to Cross the Graph | outputs | 12 | new |

**Trap flagged:** ZC186 exists in two versions. Part U must integrate **v2**
(carrying both Forward Corrections). Using the project's v1 would silently drop
the leptokurtic correction and the family relabel.

**Also to carry (not papers, must not be lost):** the Simulator Status Report;
the three null generators; the α-closure result; the engine-excess result; the
strategic plans; this checklist; the LexiconLock audit.

## 4.2 — External-reader comprehension (language control)

Each ZC187–190 paper carries a **Correspondence Note** section that
disambiguates CRF usage from standard-physics defaults. At Part level these
should be **consolidated into one Part-U front matter box**, because a reader
of the assembled volume meets the vocabulary once, not eight times.

Terms requiring the guard in Part U (collected from the four Correspondence
Notes): *manifold* (a distribution family, not a geometric surface); *null* (a
constructed control, not "zero" and not a null hypothesis); *diameter* (a hop
count, not a length; **explicitly unrelated to d_s**); *noise floor* (a sampling
fact, not a temperature); *first-passage* (not a relaxation constant);
*sweeps per hop* (a measured rate, not a propagation speed); *engine excess*
(a residual after two subtractions, not a new force); *r* and *ψ* (estimated
from the same finite sample they are used to bin).

**Standing hazard to state once, plainly:** three ZC187–190 results move
content *toward* standard physics. The Part must say so in its own voice, or an
external reader will read the arc as CRF claiming Kuramoto's results.

## 4.3 — Cross-Part Connection Map format (verified against Part T)

Part T L4089–4238 uses exactly this order:

1. `\part{Cross-Part Connection Map v17.xx (Part U)}`
2. **`conmapbox`** — "How Part U connects to the rest of the Edition":
   prose, numbered lasting contributions (i)–(iv).
3. **`\subsection*{Backward Inheritance}` + `inheritbox`** — itemised
   "**From Part X (unit):** what is inherited, and what this Part does with it."
4. **`\subsection*{Forward Corrections}` + `correctionbox`** — itemised
   "**claim — VERDICT** (paper, unit): what changed, No-Loss note."
5. **`\subsection*{Phase Misalignments (Scars Preserved)}` + `openqbox`** —
   itemised PM entries, each ending with "*Pattern: …*"
6. `\section*{Part U --- Closing}` with `\addcontentsline`.

**Part U's backward inheritance sources (to draft):** Part A (Axiom 2; EIC
I_eff; Identity 1 D₀ = 1−nε₀), Part B (the floor ε₀), Part N (κ-block),
Part O (GeomLock lineage; ZC123 mechanism clause), Part S (ZC175 a(N,g),
DEF-ZC175-01; ZC176 census), Part T (ZC177 f₁₂ lock; the engine lineage).

## 4.4 — The pattern that only appears on assembly

**Candidate gift, visible only now that the eight sit together:**

Across ZC186→190 the arc ran the *same move* four times without naming it:
each time a residual was attributed to the engine, the correct question turned
out to be *"what does the comparison object owe?"* — and each time the answer
returned content away from the engine:

| paper | the residual | what actually owed it |
|---|---|---|
| ZC187 | "sharper than the manifold" | the **reference family** was wrong (von Mises, not wrapped Cauchy) |
| ZC188 | part of a(N,g) | the **estimator** (finite-sample stopwatch) |
| ZC189 | the null's own growth | the **release condition** (disorder is not zero) |
| ZC190 | the engine excess | the **connectivity** the control had removed |

Four different owners — family, estimator, initial condition, topology — and
in every case the engine was innocent of the part attributed to it. The
generalisation the Part can state (as OBS, not law): **a residual is a claim
about a comparison, and a comparison has four movable parts. Before attributing
a residual to the system, check each part of the comparison.** That is a
methodological finding the standalone papers could not see, and it is Part U's
"gift".

Second, smaller gift: the **instrument layer** (ZC188) and the **release
condition** (ZC187 shape / ZC189 magnitude) are the same disordered start read
two ways — ZC189's Genealogy already notes it, but at Part level it becomes a
structural statement: *letting go from disorder is a specific quantifiable
condition, not the absence of one*, and it closed both a manifold question and
a timing question.

## 4.5 — LexiconLock v4

Read in full this session. **Three findings, separate report**
(`CRF_LexiconLock_Audit_v1.md`): a **DEF-RN06 identifier collision** (receiver
test vs over-weld ban — both live, both cited), a **β discrepancy** (2.2571 vs
2.21211, internally inconsistent with the document's own D₀), and **staleness**
(no vocabulary for the instrument layer; κ missing from the constants table;
Failure Stance needs the frame-doubt amendment). LexiconLock v5 proposed
*after* Part U.

---

## Build order (proposed)

1. Author ratifies the four LexiconLock decisions + PWA-36.
2. Assemble Part U .tex: front matter (consolidated Correspondence Note) →
   three `\part` groupings (ZC183–185 / ZC186–187 / ZC188–190, using ZC186
   **v2**) → Part U Synthesis (with the 4.4 gift) → Cross-Part Connection Map
   in the verified 6-block format → Closing.
3. Zero-error compile (3 passes), .toc grepped (PWA-35).
4. Index → v17.30; Manifest, Bug Register v2.29, PWA note v3.5 updated.
