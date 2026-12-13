# CRF Governance Manifest v2.5 — PROPOSED (August 2026)

**v2.4 (RATIFIED, July 2026) is preserved verbatim below. Sections 8 and 9 are appended,
append-only, per the file's own convention (§7 is likewise an append to v2.3).
Nothing in v2.4 or earlier is deleted or altered. Author ratification of §8–§9 is
required before the ACTIVE table in §8.1 supersedes §7.1.**

---

# CRF Governance Manifest v2.4 — RATIFIED (July 2026)

**Status: RATIFIED by the author, July 2026 session (after machine reference
verification, log in §5, and Pre-ZC primary-anchor upgrade, §1-A). Supersedes
v2.2 as the active Manifest. No-Loss: v2.2 is preserved unmodified; nothing in
it is deleted — Rule 8 as written in v2.2 is carried verbatim-in-substance and
extended. Draft lineage retained: DRAFT (v1, anchor-transposition scar) and
DRAFT2 (anchor-repaired) both preserved.**

Scope of this draft: one delta only — the tool-governance block (Taxonomy, Rule 8
Registry extension, Rule 8-bis Promotion Protocol, Reference Policy). All other
v2.2 content carries forward unchanged and is not reproduced here.

Companion action at ratification time (not before): register
**BUG-RULE8-COVERAGE** in the Bug Register — same species as BUG-INDEX-COVERAGE
("the registry stopped being a map"): Rule 8 listed 2 of 6 standing tools while
four others were already canonical-by-usage in the corpus. The draft below is the
repair; the bug entry is the scar that explains why v2.3 exists.

---

## 0. Taxonomy of computational tools (new section, precedes Rule 8)

Every piece of CRF code belongs to exactly one class. The class determines
**where its provenance lives**, not its worth.

| Class | Function | Enters Rule 8 Registry? | Where provenance lives |
|---|---|---|---|
| **Dynamic Engine** | generates simulation dynamics that produce primary results (OBS/DER tiers) | ✅ | Rule 8 row + paper Instrument rows |
| **Identity Engine** | deterministic N→∞ / closed-form evaluation of derived identities | ✅ | Rule 8 row + paper Instrument rows |
| **Canonical Instrument** | confronts derived structure with external data or measures derived quantities; instrument-of-record across papers | ✅ | Rule 8 row + paper Instrument rows |
| **Measurement Wrapper** | defines the canonical measurement path on an engine | ✅ **only if** it is the declared canonical path (e.g. `zc170_tau` family); pure orchestration wrappers do not enter | Rule 8 row (as annotation on its engine's row) |
| **Probe** | tests one pre-committed question (PWA-19) in one paper/arc | ❌ | the paper's own Instrument row (mandatory, e.g. `zc150_drift_probe.py`, `zc151_leaning_probe.py`) |
| **Validator / Guard** | integrity checks, anti-error guards, index generators | ❌ | header of the file it guards, or the governance book it serves |

**Discriminating test (Probe vs Instrument):** cited as instrument-of-record in
**≥ 2 independent papers or arcs** → Instrument (must be registered).
One question, one paper → Probe (stays with its paper).
A Probe that accretes cross-paper usage is **promoted** Probe → Instrument via
Rule 8-bis; this is the historical path V21.4 and MassSector V2 actually walked.

**Note on the wrapper clause:** the v2.2 Rule 8 table already names the
`zc170_tau` wrapper family in the phase-face canonical row. The taxonomy above is
written so that this existing row remains valid: a wrapper that *defines* the
canonical measurement path is registry-eligible; a wrapper that merely automates
runs is not.

---

## 1. Rule 8 — Engine/Instrument Registry (extended; v2.2 rows preserved)

Every reported result must state **which registered tool + which declared mode**
produced it (v2.2 obligation, unchanged). The registry is extended from 2 rows to
6. Rows 1–2 are the v2.2 rows, carried forward. Rows 3–6 are **registration
repairs**: each records a status the corpus witnesses already support
(see §3 Reference Policy — this is registry catching up to history, not
retroactive elevation).

| # | Face / regime | Tool | Class | Level | Mode discipline | Witnesses (file:line, verified this draft) |
|---|---|---|---|---|---|---|
| 1 | phase-face timing (τ_sync, thresholds, order parameter) | **V21.3** + `zc170_tau` wrapper family | Dynamic Engine (+ Measurement Wrapper) | **A** | `mass_law='count'`; sole tool for re-checking ZC123–176 | v2.2 Rule 8 table (Manifest v2_2 L496–508); V21_5 header L6–16 |
| 2 | census / mass-face (Ω distribution, node histories, speciation) | **V21.5** | Dynamic Engine | **A** | `mass_law='coherence'`; always report mass_law (ZC176 inversion) | v2.2 Rule 8 table; V21_5 header L18–25 |
| 3 | charge-face (Q₃, Q₅, χ-map, sideways-door / census arc) | **V21.4 ChargeTracker** | Dynamic Engine (additive overlay on V21.3, base preserved exactly) | **A** (registration repair) | default spontaneous-only; agentive requires declared policy; scope limits per Z2 Closure Path §5.4 (engine *enacts* the jump rule, cannot derive it) | Part N L3503 (FIND-DC02: MI(Q₃;Q₅) ≤ 0.003 bits); Part Q L1631, L1700 (cv≈0.048, N=500, 3 seeds), L4149–4150 (OBS-ZC149-02, E1), L7241/L7274 (OBS-ZC153-01 "canonical V21.4, disorders P not Φ"); Index v17.29 L438, L5138 |
| 4 | N→∞ deterministic identity checks (K-chain, WaveChain, two-timescale ordering) | **TLS v3** | Identity Engine | **A** (registration repair) | seed-free by construction; legitimate only at T-canonical gauge (PWA-23: d_s=3 is an attractor output, not a testable input) | Part O L623 ("TLS v3 gives … bit-identically"); Part T L1386, L1476 (K7′/K8); Index v17.29 L2426, L3272–3279 (Route B) |
| 5 | non-abelian χ-map / Lie bridge (G-partition) | **V22.3** | Dynamic Engine | **A** for its face (successor of record to V21.4's additive χ-map) | RMS observable only (GUARD-04); (g_a,g_b) independent (GUARD-05); scars PM-ZC22-S01 (additive → C^l_jk=0) and PM-ZC22-III-01 (α=−0.13) are **distinct** and both fenced in-header | Index v17.29 L2924 ("simulator V22.3, T-canonical gauge"); V22_3 header L1–50 (guards + version history) |
| 6 | mass-spectrum confrontation vs PDG (ladder / running / boundary-rung) | **MassSector V2** | **Canonical Instrument** (deterministic harness — not a simulation engine; classification per Taxonomy §0) | **A** (registration repair) | κ_R=f(15), n_m=5 fixed-never-tuned; one-free-quantity-per-track; L0 cancels in all ratios (PM-ZC103-01); AIC decides; labels [FIT]/[DERIVED]/[INFER→CHECK]; verdict thresholds pre-committed in code | Part M L5128, L5193, L5259, L5614, L5672, L5887, L6174, L6426, L6690 (instrument-of-record rows across ≥4 papers); V1 lineage Part M L4665–5055 |

**Declared limits, row 6 (registered with the row, per the V21.4 §5.4 precedent):**
1. **Quark-mass scheme mixing** — PDG central values span MS̄(2 GeV) (u,d,s), MS̄(m) (c,b), and the direct top measurement; ln-ratios across schemes carry an undeclared systematic.
2. **No uncertainty propagation** — AIC is computed on unweighted residuals; light-quark fractional errors (~+23/−12% for u) mean small ΔAIC between models must not be read strongly.
3. **Look-elsewhere in `nearest_structural`** — 7 candidate values spanning [1,15]; the 5% verdict threshold is pre-committed (good) but the null probability of a random R landing within 5% of the candidate set is not yet quantified. DEF-RN06-adjacent; the code self-guards ("verify, do not adopt yet") but the null remains owed.

| 7 | face-resolved P-space (per-face Dirichlet resolution; face observables F1/F2/F3) | **V23.0 SectorBridge** | Dynamic Engine (additive on V21.5; flat mode bit-identical, BRIDGE-1) | **A** (ratified July 2026, Rule 8-bis criteria 1–5) | topology + crt_transfer always declared; flat = V21.5 verbatim (BRIDGE-1 kill pre-committed, re-verified per container); DEF-RN06 fence in header carried; V21.5 keeps its row unchanged (baseline/comparand, No-Loss) | CRF_V23_Promotion_C1_Report_v1.md (criteria 1–4, incl. PM-C1-01 scar + disclosed marginal); V23 header (full diff + provenance block); Part S L6106–6199 (bridge targets) |

**Standing v2.2 obligations carried forward unchanged:** V21.3 is not superseded
(baseline + comparand for all prior corpus results); every report states engine
version + mode; any dynamics change = new engine version, never an edit of the
old (No-Loss); DEF-ZC175-01 r₀-conditioning and PWA-30 seed hygiene mandatory on
all stochastic tools (rows 1–3, 5; rows 4 and 6 are deterministic — the seed scar
family is inapplicable to them and this inapplicability is itself declared).

---

## 1-A. Rule 8 Appendix — Pre-ZC Ancestry (informational; not A/B/C)

Tools that predate the ZC numbering but remain **witnesses to closed results**.
They carry no level (they are not maintained, not run, not promotable); they
exist in the registry so that a constant inherited from them is never mistaken
for a constant that arrived from nowhere. Rows are added as they are recovered;
absence from this list means "not yet recovered", never "does not exist"
(No-Loss).

| Tool | Era | Witnesses (what it established / carried) | Re-confirmed at |
|---|---|---|---|
| **NodeLifecycle v3** | pre-ZC | node lifecycle dynamics feeding the geometry-formation line | **Primary:** Part A L2606 (§ Node Lifecycle and Lossy Crystallisation, V20.3), L2947 (\\part Wave Structure/Node Lifecycle/P0-H), L3103 (Node Lifecycle v3: Five Sub-Hypotheses), L397 (HN-01 confirmed). Secondary: Part T L1498, L4184 (HN-03 line) |
| **GeomLock v1 / v2** | pre-ZC | the "GeomLock crystallisation picture" — d_s = 3 as a crystallised dynamical outcome; source names this the *GeomLock lineage* | **Primary:** Part B L1576–1582 (claims table, source CRF_GeomLock: d̄_s=3.031±0.076 Confirmed; shot-noise σ_ds formula Derived; N_lock≈18,750), L1982 (sources line). Secondary (scar context): Part O L518, L564, L627, L647, L776, L881, L1173; Bug Register L894; PWA Note L180 |
| **Isotropic8D** | pre-ZC | isotropic 8-mode baseline; d_s=3 without 3D bias (ablation) | **Primary:** Part B L2275 (§ Isotropic 8D Emergence: d_s=3 Without 3D Bias), L2287 (Primary Result box), L1598–1601 (claims: no-init-bias/no-metric-bias/no-both, Confirmed; SO(3)×Φ selects n_lock=3, Derived). Secondary: Part O L842 (ISO ablation row), L560, L1167; PWA Note L178; Index L79 |
| *(further pre-ZC tools)* | — | to be added on recovery | — |

**Standing caution on this lineage (read with the row above, not instead of it).**
The GeomLock lineage is also the transmission path of the σ_post = 0.358 scar:
the corrupt baseline-row σ cell of the V20.6 ablation table propagated by copy
V20.6 → GeomLock → ZC123 → ZC124 with no consumer re-running it (PWA-17;
"a number is only as alive as its last rerun"). **The two facts must not be
merged.** The V20.6 *headline* result — 3D emergence, bias not load-bearing for
the mean — was re-run and stands; only the σ cell and the claims leaning on it
were corrected (`CRF_V20_6_Erratum_v1`). A corrupt cell in a table does not
corrupt the result the table reports. Any future reading that demotes the
d_s = 3 lineage on account of the σ_post scar is a misreading and is fenced here
in advance.

**Why d_s = 3 is a legitimate constant in downstream tools (TLS v3 and others).**
It is not a free parameter, a gauge choice, or a convenience: it is a closed,
multiply re-confirmed dynamical outcome, established pre-ZC (GeomLock /
NodeLifecycle / Isotropic8D lineage), re-confirmed in ZC123 and V20.6, and
independently locked by cross-domain convergence (the Trinity of 21: matter-side
Z_15 pairing count, Lorentz-side Killing-form entries of so(3,1), and
complexity-weight w_1 all meeting at 21 at d_s = 3 and at no neighbouring
dimension — ZC136 for the two-window identity). All 182 ZC papers and the Z_15
group structure stand on it. A downstream tool that *re-derives* it each run
would be re-opening a closed result; a downstream tool that *inherits* it is
behaving correctly. PWA-23 (falsifying-by-the-unstable) forbids testing
structural claims at d_s ≠ 3, which are dynamically unproducible.

---

## 2. Rule 8-bis — Engine Promotion Protocol (new)

Three levels:

- **A — Canonical.** Frozen. Produces/verifies corpus-tier results. Changing its
  dynamics is prohibited; evolution happens by branching (new version = new tool).
- **B — Experimental.** May try anything (new topology, operators, CRT-native
  structure, shields). Its outputs enter **no** tier above OBS-with-fence until
  promotion.
- **C — Next-Canonical (candidate).** A level-B tool that has formally applied
  for promotion and is under the checklist below.

**Promotion B → A requires all five, then author ratification:**

1. **Bridge reproduction** — reproduce the incumbent canonical's headline numbers
   in the overlapping regime (for the V21 family: ZC176 Fano/CV/feedback under
   both mass_laws) within a pre-committed tolerance.
2. **Instrument audit passed** (PWA-24 at architecture level), including
   r₀-conditioning (DEF-ZC175-01) and seed hygiene (PWA-30) where stochastic.
3. **≥ 1 new capability demonstrated** that the incumbent cannot provide, with
   kill conditions pre-committed (PWA-19) — "cleaner code" alone never qualifies.
4. **Full diff declared** against the incumbent in the file header, at the
   granularity of V21.5's "the ONE line that differs" — the V18→V20.3 scar
   (silent loop severance, undetected until ZC176) is the standing reason this
   clause exists.
5. **Author ratification only** — machine cannot self-promote. A new registry row
   is written; the incumbent is never deleted or silently deprecated (No-Loss);
   it keeps "canonical baseline / historical comparand" status exactly as V21.3
   does today.

**Probe → Instrument promotion:** triggered automatically when the
discriminating test in §0 is met (instrument-of-record in ≥2 independent
papers/arcs); requires only witness anchors + a registry row + author
ratification (no bridge run — the cross-paper record *is* the bridge).

**Retroactive registration clause (author's condition, this draft's rows 3–6):**
a retroactive level-A entry is permitted **only** as a registration repair — the
row must cite corpus witnesses (file:line) demonstrating the tool was already
instrument-of-record for ratified results. Memory is not a witness. Without such
anchors, the tool enters at level B regardless of anyone's recollection.

---

## 3. Reference Policy (new)

1. **Every registry row carries witness anchors** (file:line into the Complete
   Edition Parts, Index, or ratified standalone papers). A row without anchors
   cannot be ratified.
2. **Status changes are evidence-driven, never memory-driven.** "De facto
   canonical" (historical status) and "registered canonical" (documentary
   status) are distinct; the registry's job is to make them agree, with the
   witnesses saying which direction the correction runs.
3. **No-Loss.** Rows are never deleted. A superseded tool's row is annotated,
   not removed. Draft versions of this Manifest are retained after ratification.
4. **Drift is a defect.** When the registry is found lagging the corpus (as in
   this draft), the repair is accompanied by a Bug Register entry
   (BUG-RULE8-COVERAGE for this instance) so the lag itself is scarred, not
   papered over.
5. **Closed-constant clause (new).** Any numeric constant appearing in any
   registered tool must carry a one-line provenance tag at its definition site,
   naming either (a) the closed result it inherits from, with witness, or
   (b) the hypothesis under test that it instantiates. A constant may not appear
   bare. Rationale (PM-V23-01, this session): a constant read *by appearance*
   rather than *by provenance* was misjudged as an unsupported input, when its
   lineage ran back through the pre-ZC GeomLock line. The silence of a
   crystallised constant is a sign of maturity, not of missing evidence — and
   the failure mode is the sibling of PWA-17's copied-number scar: both read a
   number off its surface instead of tracing it.

---

## 4. Scar registered by this draft

**PM-V23-01 (June/July 2026 session, tool-status family).** A constant appearing
in a downstream tool (d_s = 3 in TLS v3) was inferred to be a *fed-in parameter*
because it appeared as a fixed value, without tracing provenance upward. In fact
its lineage runs pre-ZC (GeomLock / NodeLifecycle v3 / Isotropic8D), through
ZC123 and V20.6, and is independently locked cross-domain (Trinity of 21). The
error produced a spurious "missing geometry-face engine" claim and stepped over
the PWA-23 fence written by the same hand in the same file (the V23.0 header)
one paragraph earlier. Repair: this draft's §1-A and Reference Policy item 5.
Corollary registered: *inheritance of a closed result is not an unjustified
input; re-deriving a closed result each run is the actual defect.*
Sibling: PWA-17 (a number is only as alive as its last rerun) — that scar reads
a number off a table without rerunning; this one reads a number off a file
without tracing.

---

## Ratification checklist (author)

- [ ] §0 taxonomy — classes and the wrapper clause acceptable?
- [ ] §1-A Pre-ZC Ancestry — rows correct; further pre-ZC tool names to add?
- [ ] §1-A σ_post caution wording — does it correctly separate the corrupt cell
      from the standing V20.6 result?
- [ ] §1-A d_s = 3 provenance paragraph — Trinity of 21 attribution correct
      (ZC136 for the two-window identity; other anchors to supply)?
- [ ] Rows 3–6 — witness anchors spot-checked against source?
- [ ] Row 6 declared limits — adopt as written / amend?
- [ ] Rule 8-bis five criteria + A/B/C levels — adopt?
- [ ] Retroactive registration clause wording — matches the author's condition?
- [ ] Reference Policy item 5 (closed-constant clause) — adopt?
- [ ] PM-V23-01 — approve as written for Bug Register?
- [ ] Approve BUG-RULE8-COVERAGE entry at ratification time?
- [ ] On ratification: rename to v2.3 (final), fold into the active Manifest,
      retain this DRAFT file, register both scars, update the Manifest version row.


---

## 5. Reference-verification log (machine pass, July 2026 session — appended per Reference Policy §1)

**Verifier:** independent line-extraction against /mnt/project sources (Parts M/N/O/Q/T,
Index v17.29, Bug Register v2.27, PWA v3.4, V21.5/V22.3 headers). Method: `sed -n Np`
on every claimed anchor; `grep -n` relocation where the claimed line missed.

| Row / block | Verdict | Note |
|---|---|---|
| Row 1 (V21.3 + zc170_tau) | **PASS** | Manifest v2.2 L496–508 = Rule 8 table verbatim; V21.5 header L6–16 |
| Row 2 (V21.5 census) | **PASS** | v2.2 table + V21.5 header L18–25 |
| Row 3 (V21.4 ChargeTracker) | **PASS** | all 8 anchors hit: N L3503 (FIND-DC02 MI≤0.003), Q L1631/L1700 (cv≈0.048 N=500 3 seeds), Q L4149–4150 (OBS-ZC149-02), Q L7241/L7274 (OBS-ZC153-01), Index L438/L5138 |
| Row 4 (TLS v3) | **PASS** | O L623 ("TLS v3 gives K12=π/2 … bit-identically" context), T L1386/L1476 (K7′/K8), Index L2426, L3272–3279 (Route B) |
| Row 5 (V22.3) | **PASS** | Index L2924 ("simulator V22.3, T-canonical gauge"); V22.3 header: GUARD-04 L39, GUARD-05 L40, version history L7–27 |
| Row 6 (MassSector V2) | **PASS** | all 9 Part M anchors hit (L5128…L6690, instrument-of-record rows); V1 lineage L4665/L5055 confirmed |
| Pre-ZC: NodeLifecycle v3 | **FAIL → REPAIRED (DRAFT2)** | claimed "Part T L8106; Part O L1498" — Part O contains zero NodeLifecycle mentions; true anchors Part T L1498, L4184 |
| Pre-ZC: GeomLock | **FAIL → REPAIRED (DRAFT2)** | claimed Index/Part N anchors — both files contain zero GeomLock mentions; all seven line numbers (518, 564, 627, 647, 776, [881], 1173) live in **Part O**; Bug Register L894 and PWA L180 were correct |
| Pre-ZC: Isotropic8D | **NO ANCHOR → REPAIRED (DRAFT2)** | draft cited "via V20.6 ablation table" without file:line; true anchors Part O L560/L842/L1167, PWA L178, Index L79 |

**Defect species (for the Bug-Register footer at ratification):** the Pre-ZC witness
cells carried correct *line numbers* attached to wrong *filenames* — a
file-attribution transposition. Same family as PM-V23-01 / PWA-17: an anchor was
written from working memory of "where I saw it" instead of a re-extraction. The
informational-appendix status of §1-A does not exempt it from Reference Policy §1;
DRAFT2 repairs the cells; DRAFT (v1) is preserved unmodified as the scar.

**Registry rows 1–6: all anchors verified. The registry itself is ratification-ready.**


---

## 6. Ratification log (July 2026)

1. Registry rows 1–6: anchors machine-verified (§5), **ratified**.
2. Row 7 (V23.0 SectorBridge, level A): promoted under Rule 8-bis — criteria
   1–4 machine-passed (`CRF_V23_Promotion_C1_Report_v1.md`; PM-C1-01 scar and
   the per-seed 0.646 marginal disclosed to the author before the decision);
   criterion 5 **author ratification given** this session. V21.5 not superseded.
3. Pre-ZC ancestry: anchors upgraded from scar-context (Part O σ-lineage) to
   **primary sources** located by the author and machine-verified against
   Parts A/B (NodeLifecycle → Part A §"Node Lifecycle and Lossy
   Crystallisation"; GeomLock → Part B claims table L1576–1582;
   Isotropic8D → Part B §"Isotropic 8D Emergence" L2275). Scar-context
   anchors retained as secondary (No-Loss).
4. Companion action executed: BUG-RULE8-COVERAGE → RESOLVED
   (Bug Register v2.28 footer).


---

## 7. v2.4 update — Part U integration and the governance batch (July 2026)

Append-only. v2.3 (ratified) preserved verbatim above.

### 7.1 ACTIVE version table (supersedes any older pointer in this file)

| document | ACTIVE | superseded |
|---|---|---|
| Complete Edition | **Parts A–U** (v17.30) | A–T |
| Macro patch | **v17_30** (427 `\providecommand`, 17 boxes; single consolidated file, no `\input` chain) | v17_29 |
| Index | **v17.30** (178 papers · 1210 atomic units · 118 gaps · 46 author-ratified rows) | v17.29 (152 · 923 · 93 · 36) |
| Bug Register | **v2.29** | v2.28, v2.27 |
| PWA Note | **v3.5** (+PWA-36..42, scars #19–#23) | v3.4 |
| LexiconLock | **v4** (v5 scheduled: DEF-RN07 split, β correction, instrument layer, κ) | — |
| Engine of record | **V23.0 SectorBridge, level A** (registry row 7) | V21.5 retained as baseline/comparand |

### 7.2 Rule 8 registry — row 8 (new category)

**Null Generator (non-dynamic instrument).** A tool built by *stripping*
canonical dynamics, whose purpose is to compute what the *instrument* forces so
it can be subtracted. Three entries at v2.4: the wrapped-Cauchy pipeline null,
the mean-field Kuramoto null, and the kNN graph-diameter counter (all ZC188–190).

**Standing obligations for this category:** (i) output may only be *subtracted
from* or *compared to* engine output, never promoted as engine content;
(ii) each header must declare exactly which canonical dynamics it omits;
(iii) a null generator is never an engine and never enters the engine registry
rows. Note `zc172_fast.py` is *not* in this category — it is canonical dynamics
with a stopping rule, and requires a bridge check if used beyond τ_sync.

### 7.3 DEF-RN07 — the over-weld ban (identifier split, ratified)

DEF-RN06 retains its LexiconLock v4 §6 meaning (**Receiver-Independence Test**).
The over-weld ban is now **DEF-RN07**. Convention Bridge Note registered in the
Bug Register (BUG-DEFRN06-COLLISION) and modelled on PM-ZC34-01: in ZC168–190
documents and in Manifest v2.3, "DEF-RN06" in a value-matching context means the
over-weld ban, now DEF-RN07; numerical and normative content unchanged; no
`.tex` rewritten (No-Loss).

### 7.4 Standing rules promoted (from PWA v3.5)

Three arc scars are promoted to standing rules and are binding on all future
work: **PWA-37** (push the theory through your own estimator before blaming the
system), **PWA-38** (an exponent under two decades is not a measurement), and
**PWA-39** (before reading a trend, swap the seed family). **PWA-36** (the
verdict is on the frame, not the phenomenon) is ratified as the arc's
methodological finding. PWA-40/41/42 are ratified as procedure rules.

### 7.5 Rule 7 and the Gap Ratification Pass — enforcement note

Part U's first assembly missed the mandatory Part-level abstract (rule 7) on its
**second recurrence**, and both Part T and Part U shipped or were assembled
without the Gap Ratification Pass that Part S carries. Both are now repaired
(Part T retrofit v17.29-r1, additive; Part U at first ship). **Added to the
closing checklist for every future Part:**

```
[ ] Part-level abstract present, five components (rule 7)
    self-check: grep -c 'Multi-Part Single Volume' Part_X.tex = 1
[ ] Reader's On-Ramp (keybox) after \tableofcontents, before first \part (§U2)
[ ] Gap Ratification Pass = LAST block before \end{document}, anchors extracted
    from the assembled source (never guessed)
[ ] macro patch upgraded and \input; PWA-11 set-diff accounting in its header
[ ] labels namespaced -zcNN; multiply-defined = 0
[ ] Index Instrument Layer regenerated (crf_index_gen_v2.py) and pasted
```

### 7.6 Ratification log (v2.4)

1. Part U (ZC183–190) assembled, Parts LXXXII–LXXXIV; 109 pp; 0/0/0/0/0.
2. Part T retrofit v17.29-r1: Gap Ratification Pass added, terminal position;
   65 pp; 0/0/0/0/0. No prior text modified (No-Loss).
3. Macro patch v17.30 ratified (7 net-new, 0 net-new boxes, accounting in-file).
4. Index Instrument Layer regenerated → `index_registry_blocks_v17_30.tex`.
5. DEF-RN07 split ratified; β correction ratified (2.2571 is an error; canonical
   3ln2/D₀ = 2.2121135; β is a d_s-spectrum); PWA-36 ratified; LexiconLock v5
   scheduled.
6. Null Generator registry category ratified (row 8).
7. Gap transitions for Parts T and U ratified with line anchors; resolves those
   Parts' share of BUG-GAP-VERDICT-UNDERIVABLE.

---

## 8. v2.5 update — Parts V and W integration, and two instrument scars (August 2026)

Append-only. v2.4 (ratified) preserved verbatim above. This section follows the
same shape as §7: an ACTIVE version table that supersedes any older pointer,
registry changes, standing-rule promotions, and a ratification log.

### 8.1 ACTIVE version table (supersedes §7.1 and any older pointer in this file)

| document | ACTIVE | superseded |
|---|---|---|
| Complete Edition | **Parts A–W** (v17.32) | A–U, A–V |
| Macro patch | **v17_32** (449 `\providecommand`; single consolidated file, no `\input` chain) | v17_31 (439), v17_30 (427) |
| Index | **v17.32** (195 papers · 1441 atomic units · 144 gaps · 80 author-ratified rows) | v17.30 (178 · 1210 · 118 · 46) |
| Index generator | **`crf_index_gen_v2_1.py`** (two bugfixes, §8.4) | `crf_index_gen_v2.py` |
| Bug Register | v2.31 → **v2.32 pending** (two new entries, §8.4) | v2.29 |
| PWA Note | **v3.8** (PWA-1..PWA-55) | v3.7, v3.5 |
| LexiconLock | **v5.1**; **amendment v5.2 proposed, not applied** (§8.5) | v4 |
| Engine of record | **V23.0 SectorBridge, level A** (registry row 7), unchanged | V21.5 retained as baseline |

**Box-hoist accounting (Protocol §V2c), cumulative:** Part U hoisted 3
environments (`atomicbox`, `bugbox`, `kblockbox`); Part V hoisted 6
(`atomicbox`, `auditbox`, `corrbox`, `pathbox`, `reachbox`, `stepbox`);
Part W hoisted 2 (`physbox`, `correspbox`). `atomicbox` recurs and is guarded;
first definition wins, No-Loss.

### 8.2 Parts V and W — assembly record

| | Part V | Part W |
|---|---|---|
| ZC range | ZC191–202 (14 documents, 12 papers + ZC195 in three parts) | ZC203–208 (6 papers) |
| Roman parts | LXXXVII–XCII | XCIII–XCVIII |
| `\setcounter{part}` | 86 | 92 |
| pages | 253 | 150 |
| compile | 0/0/0/0/0; 4 overfull >10 pt, all inherited source displays | 0/0/0/0/0; 2 overfull >10 pt, all inherited |
| Gap Ratification rows | 20 | 12 |
| macro patch | v17_31 (+12 net-new) | v17_32 (+10 net-new) |

**Rule 7 / §7.5 closing checklist: both Parts self-checked and pass all six
items.** Part-level abstract present (`grep -c 'Multi-Part Single Volume'` = 1);
Reader's On-Ramp after `\tableofcontents` and before the first `\part`;
Gap Ratification Pass is the terminal block with anchors extracted from the
assembled source; macro patch upgraded, `\input`, PWA-11 set-diff in its
header; labels namespaced, multiply-defined = 0; Index Instrument Layer
regenerated and pasted.

**File-set note (No-Loss).** Seven documents were considered for Part W and six
are typeset. `CRF_ZC205_Addendum_GAP01_v2` is a working **patch** document —
raw Atomic Registry rows and probe scripts for surgical insertion into ZC205,
with no document body. Every one of its results was recomputed for ZC206 v2,
which folds them in and registers the one claim that failed on recount
(PM-ZC206-04). The patch file and its ten probe scripts are preserved in the
Part W source archive and deliberately not typeset: typesetting a patch as a
paper would put raw table rows into the volume.

### 8.3 Part-level findings ratified as Part content (not as new atomic units)

Both are properties of an **assembly**, which no constituent paper could state,
and both are registered in their Part's Synthesis rather than as corpus-level
theorems.

1. **Part V.** The twelve conditions produced by ZC191–202 reduce, on exact
   intersection, to four curves and three tangencies. **Net addition to the
   six-selector registry: zero.** Recorded with the deflationary reading
   attached (four curves through a point is not evidence about the point;
   DEF-RN07, PWA-43).
2. **Part W.** The ascent $\delta_K$ and the descent $D = \mathcal{C}\cap\Delta$,
   built four papers apart, are **adjoint**: $\delta_K(T)\subseteq\mathcal{C}
   \iff T\subseteq D(\mathcal{C})$, zero violations over all contexts at
   $K=2,3,4$. Registered together with **PM-PARTW-01**: every substantive result
   in the arc took the form of a reading direction reversed, and no paper could
   notice, because a paper is written in the direction its derivation runs.

### 8.4 Two instrument scars — the Index generator (Bug Register entries owed)

Both were found while regenerating the Instrument Layer for v17.32, both are
defects **in the generator**, and both were repaired at source rather than by
hand-editing the Index. This is the discipline the Instrument Layer exists to
enforce: *hand-maintenance is precisely what failed*.

**BUG-INDEXGEN-DOUBLEESCAPE.** `tex_escape` replaced `&` with `\&`
unconditionally. Titles harvested from the Index already contain `\&`, so the
result was `\\&` — which `longtable` reads as a **row break**, producing a row
with one column too many and a downstream *Dimension too large* at
`\end{longtable}`. One paper affected (ZC64). Repaired with a negative
lookbehind on a preceding backslash. *Species: escaping an already-escaped
character. Guard: an escaper must be idempotent, and a generator that emits into
a table must be tested on a title containing the table's own separator.*

**BUG-INDEXGEN-LONGTABLE-IN-TCB.** `_one_table` emitted the `longtable` **inside
a `contentsbox`** (a breakable `tcolorbox`). Both the box and the table want to
own page-breaking; as soon as a ledger spanned pages the build raised
*Dimension too large*. The failure was invisible while the ledgers were short
and appeared at 195 papers. Repaired by emitting the heading and the note in the
box and the ledger as a plain `longtable` on the page; row chunking (120 rows)
was added in the same pass as defence in depth. *Species: a container defect
that scales into existence. Guard: a generated table must be compiled at
projected corpus size, not at current size.*

**Verification of the repair.** With both fixes, the v17.32 Index compiles
**0 errors / 0 undefined / 0 multiply-defined / 0 font-shape / 0 missing-char /
0 overfull >10 pt**, 111 pp. The generator of record is now
`crf_index_gen_v2_1.py`; `crf_index_gen_v2.py` is superseded and preserved.

### 8.5 Governance items proposed in this batch but NOT ratified here

Listed so that they are visible and none is silently adopted.

- **LexiconLock amendment v5.2** (the Resolution Fold): DEF-RN06 replaced by a
  two-axis Layer Assignment Test; two further layers $\mathrm{max}R_1$ and
  $\mathrm{max}R_0$ defined ontologically; the Instrument layer demoted from
  layer to **imprint**; the cost column re-glossed as *possibility paid*;
  $\mathrm{max}\beta$ named as a content-empty cell with its position fixed;
  $\mathbb{Z}_{15}$'s number/group split placed. **Patch-ready, not applied.**
  Its own kill conditions are attached; KR-3 has already fired and the affected
  proposal was withdrawn rather than shipped.
- **Erratum note to ZC200** on the group-relativity of its 9-orbit census
  (ZC206 PM-05). Queued since Part V; **still outstanding**.
- **PWA Note additions proposed:** the guard from ZC208 PM-01 (determining a
  function's form and disposing of a convergence are two acts; write them in
  separate paragraphs and make the second name its rule); from PM-06 (a
  convergence between two registered objects has two arms until shown
  otherwise); and from PM-RF-01 (before assigning a layer, ask whose the
  quantity is — the object's or the observer's).
- **Bug Register scope statement:** the zero-free-parameter audit (Phase 2) has
  walked the rank-1 line only. Nothing in ZC203–208 has been through it. This
  is coverage, not a defect, and it should be recorded as such.
- **GAP-ZC207-01 annotation:** ZC208 OBS-01's falsifiable prediction (the
  all-pairs-tight class equals $2d_s^K$, so $K=6$ gives $1458$) attached to the
  gap it tests.

### 8.6 Ratification log (v2.5)

1. Part V (ZC191–202) assembled, Parts LXXXVII–XCII; 253 pp; 0/0/0/0/0.
2. Part W (ZC203–208) assembled, Parts XCIII–XCVIII; 150 pp; 0/0/0/0/0.
3. Macro patch v17_31 (+12) and v17_32 (+10) ratified, accounting in-file.
4. Index Instrument Layer regenerated over the complete Part set A–W →
   `index_registry_blocks_v17_32.tex`; Index → v17.32; 111 pp; 0/0/0/0/0/0.
5. Index generator → `crf_index_gen_v2_1.py`; two bugfixes registered (§8.4).
6. Gap Ratification Passes: 20 rows (Part V) + 12 rows (Part W), anchors
   extracted from the assembled sources.
7. Part-level findings recorded in their Syntheses, not promoted to corpus-level
   atomic units (§8.3).
8. ZC206 v2 and ZC208 v2 are the versions of record; v1 of each preserved.

**Author ratification required for:** §8.1 ACTIVE table; §8.3 as Part content;
§8.4 as Bug Register entries; and each item of §8.5 separately.

---

## 9. v2.5 addendum — writing-standard refresh and the ZC200 erratum (August 2026)

Same batch as §8; separated because these are documents that govern
*future* papers rather than records of past ones.

### 9.1 Style Guide v3.8 → v3.9, Template v5 → v6

**Root motivation, and it is a repeat.** v3.8 was issued because the Style
Guide, Preamble and Template had fallen materially behind ZC183–190 practice.
The same thing happened again over ZC191–208: four structures were used in
every paper from ZC206 v2 onward, were never registered, and were re-declared
locally each time under Extension Freedom. This is the third instance of the
species (BUG-INDEX-COVERAGE, BUG-FORM-TEMPLATE-DRIFT, and v3.8's own root
motivation), and it is now frequent enough to deserve its own standing rule
(§9.3).

| UPG | what it registers | status |
|---|---|---|
| **UPG-36** | **The Step Road** — numbered `\stepbox` units, one move each: sentence title, displayed formula, "In words." paragraph, optional probe output. **Numbering continues across the arc, not per paper.** Order is the order the work was *done*, stops and corrections included. | mandatory-recommended ZC≥206 |
| **UPG-37** | **`\runout` blocks** — verbatim probe output attached to the step that produced it. Paste, do not retype or round. Escaping rule for `_ ^ # &` stated, because it bites every time. | binding wherever a step is probe-verified |
| **UPG-38** | **Probe-rendered figures** — a figure is a rendering of computed output, not an illustration of an idea. Producing script named in the caption; no figure may contain a quantity the probe did not produce; the Instrument paragraph must assert this. | binding |
| **UPG-39** | **Pre-Work Audit** promoted from subsection to `\section`; kill conditions written before the runs, verdicts read once. **A condition that fired is the most valuable line in the paper.** A condition may never be edited after its verdict is known. | mandatory ZC≥206 for any paper running a probe |
| **UPG-40** | **Master Status Table** — the dashboard beside the Registry's ledger, with a mandatory closing "Layer." paragraph. `\longtable`, never `\tabular`, never inside a breakable `tcolorbox`. | mandatory-recommended ZC≥198 |
| **UPG-41** | **Route map** — lane diagram of the arc's own history; solid = order of work, dashed = a later result reaching back. | optional; recommended at arc close |

**Section order for ZC≥206** is restated in full in v3.9 (17 items), and
**FORM-2LAYER now covers five canonical sections** rather than three: the
Direct Derivation Chain, Atomic Registry and R-Layer Note (as in v3.8), plus
the Step Road and the Pre-Work Audit. Compliance means both section order and
internal format of all five, checked against opened source.

**Nothing is removed.** UPG-30 through UPG-35 are carried forward unmodified.
In particular the Direct Derivation Chain (UPG-33) is **not** replaced by the
Step Road (UPG-36); both appear, and they do different jobs — the road is the
work in the order it happened at formula granularity, the chain is one compact
schematic of the central move read after the results are known.

**Template v6** tracks v3.9 one-for-one: a Step Road skeleton with the
continuation line, a kill-conditions + verdicts block, `\longtable` and
"never inside a breakable box" warnings on the Master Status Table, and a
commented route-map figure stub in the Genealogy Map.

**Preamble** is bumped to v3.10 in the same batch for `\stepbox` and `\runout`.

### 9.2 ZC200 erratum — issued

Owed since the Part V batch and outstanding through the v17.31 and v17.32
passes. **Now issued** as `CRF_ZC200_Erratum_v1.tex` (3 pp, 0/0/0/0/0/0),
additive and append-only; ZC200 v2's text is unmodified.

- **Corrected:** the sentence reporting the $70$ middle-level objects as
  falling into $9$ orbits gains a scope qualifier. The group used there,
  $S_3\times\langle\tau\rangle\times\langle\sigma_2\rangle$ of order $24$, is a
  proper subgroup of index $4$ in the carrier's isometry group
  $\mathrm{Isom}(\beta_1)\cong\mathbb{Z}_2\times B_3$ of order $96$
  (THM-ZC206-04). Under the full group the recount is
  $70 = 3+3+12+12+16+24$ — **six orbits, not nine.**
- **Verified in-house** for the erratum: $\tau$ and all three axis
  permutations confirmed as members of the order-$96$ group; the recount
  reproduced by exhaustive enumeration over all $8! = 40{,}320$ blade
  bijections. Exact integer arithmetic, no engine.
- **The paper anticipated it.** ZC200 closes THM-ZC200-01 with the conditional
  that "$9$ orbits" would be a fact about the chosen group rather than about
  the carrier. The erratum answers that conditional; it is a completion, not a
  reversal.
- **Scope check, paper by paper at source:** no theorem in ZC201–ZC208 depends
  on the count. ZC201's signature derivation uses bare $S_3$-isotropy and
  Axiom 3; ZC202/203/205 do not cite it; ZC206–208 cite ZC200 only for
  THM-ZC200-04 and the centre, and the one place the census entered was as the
  *target* of a refused test (NOT-ZC206-01), now carried by the mirror-pair
  count $b$ instead. **No retraction, no re-derivation.**
- **Registers as** PM-ZC200-03 (species: a symmetry group under-counted by
  taking the obvious generators for the whole, with the census reported
  without naming the group in the same sentence).
- **Not verified, recorded with its address:** the likely resolution that
  ZC200's order-$24$ group is $\mathrm{Aut}$ of the *signed* blade group while
  the order-$96$ group is the automorphism group of the unsigned form. Both
  objects are registered; the distinction between them is what was never
  written down.

### 9.3 Standing rule proposed — the governance-drift interval

Three instances of the same species is a pattern, not an accident:

> **Proposed.** At the close of every arc, and before the arc's Part is
> assembled, diff the Style Guide, Preamble and Template against the arc's own
> papers and register any structure used more than twice that has no UPG. A
> structure re-declared locally in three consecutive papers is a governance
> document falling behind, not an author exercising Extension Freedom.

Offered to the Upgrade Protocol rather than the PWA Note: it is an assembly-time
check, of the same kind as the §7.5 closing checklist.

### 9.4 Ratification log (v2.5 addendum)

9. Style Guide → v3.9 (UPG-36…UPG-41; section order for ZC≥206; FORM-2LAYER
   extended to five canonical sections).
10. Paper Template → v6, tracking v3.9 one-for-one.
11. Preamble → v3.10 (`\stepbox`, `\runout`).
12. ZC200 erratum issued; PM-ZC200-03 registered; scope check recorded.
13. Standing rule §9.3 proposed for the Upgrade Protocol.

**Author ratification required for:** each UPG separately; the ZC≥206 section
order; the FORM-2LAYER extension; the erratum's registration as PM-ZC200-03;
and §9.3.

### 9.5 BUG-PREAMBLE-AMSTHM (found during the v3.10 smoke test)

`CRF_ZC_Preamble` line 275 uses `\newtheorem*{remark}{Remark}`, which requires
**`amsthm`**. The file's own "what you still write in your paper" note (lines
90–99) lists `\documentclass` + a `\usepackage` block and names only `fontspec`
and a Latin Modern OTF setup; `amsthm` is not mentioned. A paper that follows
that note literally fails with *Command `\*` already defined* — a message that
points nowhere near the cause.

Not previously visible because every ZC paper from ZC183 onward carries its own
`\usepackage{amsmath,amssymb,amsthm}` line, inherited by copy from a sibling
paper rather than from the Preamble's instructions. The instructions have been
wrong for as long as they have been followed by copying.

**Repair (documentation only, applied in v3.10):** the required-package note now
lists the minimum set — `fontspec`, `geometry`, `amsmath`, `amssymb`,
**`amsthm`**, `booktabs`, `array`, `enumitem`, `graphicx`, `longtable`,
`xcolor[table]`, `tcolorbox` with `skins,breakable`, `hyperref` — and the
Template v6 header carries the same list.

*Species: an instruction file that was never tested by following it. Guard: a
preamble's stated requirements must be verified by compiling a minimal document
that uses only them.* Offered to the Bug Register with §8.4's two generator
scars.

### 9.6 §9.3 executed immediately, and what it found

The standing rule proposed in §9.3 was run against the ZC191–ZC208 arc as soon
as it was written. It is reported here because its result is also its
justification.

**Method.** Parse the local preamble of all 18 standalone papers; extract every
`\newtcolorbox` and every `\newcommand` / `\providecommand`; diff against the
Preamble of record; report anything declared locally in three or more papers;
check for definition conflicts before consolidating.

**Result.**

| | caught | how |
|---|---|---|
| by recall (v3.10) | 2 — `\stepbox`, `\runout` | remembered from UPG-36/37 |
| by the diff (v3.11) | **16** — `reachbox` + 15 macros | the audit |

`reachbox` was declared locally in **18 of 18** papers and had never been
registered anywhere — not in the Preamble, not in the Style Guide's UPG-32 box
vocabulary. The macros: `\Gcal` (18), `\Cl` (15), `\Zfifteen` (13), `\Mf` (11),
`\Rad` (10), `\Ips` (8), `\Pset` (8), `\ctx` (6), `\Lag` (5), `\Neg` (4),
`\Zthree`, `\Zfive`, `\Isom`, `\Diag`, `\Syl` (3 each); `\Sp` and `\LG` at 2
were registered with the family.

**Definition conflicts: none.** Every re-declared macro had an identical body in
every paper, so consolidation carried no risk. That was checked before merging,
not assumed.

**Two caught by memory, sixteen by the diff.** That ratio is the argument for
§9.3 and the reason it is proposed as standing rather than as a one-off: the
structures that drift are precisely the ones that have become invisible through
routine use, and a governance document cannot be brought current by
recollection. `reachbox` had been in continuous use for eighteen consecutive
papers — long enough to be part of the house style — while being, formally,
undeclared.

**Applied:** Preamble → **v3.11** (registration pass, audit table in its own
header so the next pass diffs against a stated baseline); Style Guide gains
**UPG-42**; smoke-tested with all eighteen macros and both boxes, 0 errors.

**Also found and repaired in the same pass:** BUG-PREAMBLE-AMSTHM (§9.5).

### 9.7 Ratification log (v2.5 addendum, continued)

14. §9.3 executed; audit reproducible; results in §9.6.
15. Preamble → v3.11 (`reachbox` + 17 arc macros); smoke test 0/0/0.
16. Style Guide gains UPG-42 (arc notation set and the reach box).
17. BUG-PREAMBLE-AMSTHM repaired; minimum package set now stated and verified.

**Author ratification required for:** UPG-42; Preamble v3.11 as the version of
record; §9.3 as a standing rule of the Upgrade Protocol; and BUG-PREAMBLE-AMSTHM
as a Bug Register entry.
