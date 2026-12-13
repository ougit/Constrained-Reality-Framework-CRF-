# CRF PWA Warning Note: ความรู้กระจัดกระจายใน Complete Edition

**วันที่สร้าง:** May 2026 · **ปรับปรุงล่าสุด:** July 2026 (v3.2)  
**สร้างจาก:** Pattern ที่พบซ้ำๆ ใน ZC32, ZC33, ZC44, ZC46 sessions  
**สถานะ:** Active — ให้อ่านก่อนเริ่ม ZC task ทุกครั้ง  
**v3.8 (August 2026):** +PWA-50 (identity before connection — fix a new object in its own terms before naming any older one; write the link as a typed map, not a name substitution), +PWA-51 (kernel registration — a forgetful map registers source / target / extension class, never a subtraction), +PWA-52 (name after count — name a census from what it counts, not from the question that produced it), +PWA-53 (scope-tagged absence — never report "0 hits" without stating the search scope), +PWA-54 (shared-blind-spot — a whole toolset can be blind through one common projection), +PWA-55 (incidence before cardinality — compare two objects' internal partitions before reading a shared total as a correspondence). +scars #30–#33. Cuts with ZC202 v2 / ZC203 / ZC204 / ZC205 / ZC206 and the ZC205 Addendum.
**v3.7 (July 2026):** +PWA-47 (fence after the attempt, and record the attempt), +PWA-48 (an assembly is what reveals an absence — ask the completeness question in the paper that builds the shape), +PWA-49 (address the gap — a gap that cannot state its address is silent, not open), +scars #28–#29. Cuts with ZC192 v2 / ZC195.0 / ZC195.1 / ZC195.2.
**v3.6 (July 2026):** +PWA-43 (convergence taxonomy; ratified ZC194) via the uploaded append block, +PWA-44 (lossy-kill: write the solution set before recording a death), +PWA-45 (era discipline: read the latest carrier, weight the prior by importance — a prior, not a gate), +PWA-46 (attractor-not-lottery: a crystallised outcome is not a selection among live rivals), +scars #24–#27. Cuts with Index v17.30 / Bug Register v2.29 / LexiconLock v5 / K35 Closure Record v1.
**v3 (June 2026):** +PWA-23 (falsifying-by-the-unstable — lesson ที่ค้าง ยังไม่เคย commit ลงไฟล์ก่อนหน้านี้), +PWA-24 (probe-malformed, fired twice ZC141/142), +PWA-OBS-GOV-01 (destroy/generate split ที่ระดับ governance, ย้ายจาก Bug Register มาบ้านจริง), +PWA-STYLE-01 (PM-STYLE-ZC141/142), +scars #10/#11. คู่กับ Index v17.24 / Bug Register v2.19.

---

## ปัญหา: CRF มี machinery ที่กระจายอยู่ใน Parts ต่างๆ

Session ที่ผ่านมาพบซ้ำๆ ว่า:
- สร้าง object ใหม่ทั้งที่ object นั้นมีอยู่แล้วในอีก Part
- claim uniqueness โดยไม่ check joint conditions ที่ Part อื่นกำหนด
- ใช้ formula ที่ simplified version ของ formula ที่ถูกต้องใน Part อื่น

---

## รายการ Objects ที่กระจาย — เช็คก่อนสร้างใหม่

### 🔴 HIGH RISK: เจอ scar tissue จากการไม่เช็ค

| Object | Parts ที่อยู่ | Scar ที่เกิดขึ้น |
|--------|------------|----------------|
| **ε₀ derivation** | Part B (TLS), Part E (FIND-ZC38-03), Part F (ZC45) | ZC38 probe ใช้ Wald chain; ZC45 probe พบ 0.16% gap ระหว่าง canonical กับ chain formula |
| **n_m = 2d_s-1 vs 2^d_s-d_s** | Part B (LEM-Z302), Part C (THM-Z301) | ZC46 probe P4 fail เพราะใช้ formula ผิด — ที่ d_s=3 ให้ผลเท่ากัน แต่ที่ d_s อื่นต่างกัน |
| **Key Identity uniqueness** | Part B (THM-Z101), Part B (THM-FormStr) | ZC46 probe P1 fail เพราะ Key Identity มีสองคำตอบ (d_s=1 ด้วย) — ต้องใช้ FormStructure ด้วย |
| **CLM-DS02** (S_dep ⟹ □δ) | Part B/XIII (DepStab paper) | ZC45 — ไม่รู้ว่า Foundational Trilogy อยู่ใน Part B มาตั้งแต่ v17.0 |
| **DEF-MB01-07** (MB v1) | Part F (XXXII) แต่ pointer อยู่ Part C (XV) | ZC44 session: บอกว่า MB v1 ไม่มีใน Complete Edition — จริงๆ อยู่แล้ว |
| **SO(3) attractor** | Part B (V20.5/V20.6 simulation) | ZC46 — พบหลังจาก probe แล้วเท่านั้น ไม่ได้ search ก่อน |
| **FIND-ZC38-03** | Part E (ZC38, Part XXIX) | ZC45 — foundational chain มีอยู่แล้วก่อน ZC45 สร้างขึ้น |
| **ε₀,Agent cites Law 4** | Part F (CLM-AX11-01 eq.s10d) | ZC45 — smoking gun อยู่ใน Axiom 11 Upgrade ไม่ใช่ MB papers |
| **R = d_s·n_m/n** | ZC44 (FIND-ZC44-01), Part C (FIND-ZC18-B03) | ZC44 — สี่ representations มีอยู่แล้วใน ZC18-B section |
| **Casimir deficit** | Part B (SO(3) section), NotebookLM | ZC46 probe — ไม่มีใน formal papers เป็น atomic unit |

---

## Location Map: ของสำคัญอยู่ที่ไหน

```
Part A  → Axioms 0-12, Law 4, Key Identity (THM-Z101)
Part B  → TLS Layer, SO(3) attractor, Foundational Trilogy (Part XIII),
          Matter Split (DEF-Z202), LEM-Z302, ε₀ chain constants
Part C  → Z-Programme ZC14-ZC19, Part XV (Self-Applying), 
          Part XVIII (Bridge Spont→Agent), MB v1 pointer
Part D  → Lie Bridge, α_EM, R₁ layer, CLM-DS02 (via DepStab)
Part E  → ZC31-ZC40, FIND-ZC38-03 (ε₀ chain), K14 exact
Part F  → ZC41-ZC46, MB v1 (full), MB v2, Axiom 11 Upgrade,
          Gifts HIJ, Gift K
```

---

## Protocol เพิ่มเติมสำหรับ ZC task

### ก่อนเขียน paper ใหม่:

**Step 0 (ใหม่ — PWA-6 candidate):**
> ถ้า paper ใช้ constants หรือ formula เกี่ยวกับ:
> - ε₀ / derivation chain → search "FIND-ZC38-03" และ "Law 4 embodied"
> - d_s uniqueness → search "FormStructure" + "Key Identity" BOTH
> - n_m formula → ระวัง: LEM-Z302 ใช้ n_m=2d_s-1, Matter Split ใช้ n_m=n-d_s = 2^d_s-d_s (ที่ d_s=3 เท่ากัน แต่อื่นต่างกัน)
> - SO(3) attractor → search "V20.5" "V20.6" "isotropic 8D" ใน Part B
> - S_dep → DepStab paper อยู่ใน Part B/XIII ไม่ใช่ Part D เพียงอย่างเดียว
> - MB units → v1 อยู่ Part F XXXII, v2 อยู่ Part F XXXII, pointer อยู่ Part C XV

**Step 1 (PWA-3 existing):** อ่าน CRF_Complete_Index ก่อนเสมอ

**Step 2 (PWA-4 existing):** scan PM registry ของ parent papers ก่อน flag child paper

---

## NotebookLM Role

NotebookLM มีข้อมูล CRF รวมทั้งของเก่า (v1-v16) ที่ไม่ได้อยู่ใน `/mnt/project/`
ใช้ได้ดีสำหรับ:
- ดึง intuition / physical picture ที่อาจหายไปจาก current formal papers
- ตรวจสอบ "น่าจะมีอยู่แล้ว" ก่อน search
- เตือนว่ามี machinery ที่ยังไม่ได้ integrate

**แต่ระวัง:**
- NotebookLM อาจ synthesize / interpolate — ต้องตรวจสอบกับ project files เสมอ
- Objects ที่ NotebookLM mention อาจเป็น interpretation ไม่ใช่ formal atomic unit
- ถ้า NotebookLM บอกว่ามี → search project ก่อน accept

**Filtering record ตัวอย่างจริง (C3 grounding session, June 2026)** — กรณีศึกษาว่า
filter ทำงานยังไง เมื่อ run NotebookLM กับ claim ชุดหนึ่งแล้ว verify ทุกข้อกับ
source: "Entropy Double = K3+K12" → **VERIFIED** (Part B); "อยู่ใน Part XII" →
plausible; attributed "ZC18" → **GARBLED** (K3 อยู่ Part B Master System ไม่ใช่
ZC18); "straddle √3 symmetrically" → **NOT IN CORPUS** (เป็น contribution ของ
session เอง ไม่ใช่ proof ที่มีอยู่); "K3 gap 0.011%" → **GARBLED** (จริง 0.003%);
"δH≈κ²/ln2 ใน ZC57/67, Part H" → **NOT FOUND** (Parts H/I ไม่มี H_a เลย). สรุป:
1 verified, 2 garbled, 2 not-found, **+1 unprompted gift** (K33 cross-gauge, ดู
GIFT-C3-01). บทเรียน: NotebookLM ผิดได้ทั้ง attribution (ZC18) และตัวเลข (0.011 vs
0.003) และ "ภาษา derivation" บางอันไม่มีใน corpus เลย — **ไม่มีอะไรจากข้อความ
NotebookLM เข้า record โดยตรง; ของที่ verified เข้าผ่าน corpus location ของมันเอง.**

---

---

## PWA chain extension — PWA-14, PWA-15, and the toolchain triplet (June 2026)

*Added when Part N (ZC107–122) was integrated. PWA-7 through PWA-13 are held
in the upstream handoff chain (v17.8–v17.16); the entries below are the ones
exercised and proposed across the ZC99→ZC122 sessions and are recorded here so
the operational note is self-contained from PWA-14 onward.*

### PWA-14 — Verify the quantity a theorem runs on, before extracting from it

**Origin.** PM-ZC99-EXTRACT-01: ZC99 v1 fit `(n_m−1)·c`, not the cost `c`
itself, inflating κ_R by a factor of 4. The error was not in the theorem but
in *which quantity* the extraction read off it.

**Rule.** Before pulling a constant out of a theorem, confirm the exact
quantity the theorem is a statement about. A theorem about a *per-rung* cost
and a theorem about a *total* cost differ by a factor of the rung count; the
formula will happily return either.

**Status in Part N.** Triggered and **decisive** repeatedly: it caught the
B(t)-vs-lift distinction in ZC107, the K_d counting subtlety in ZC113, and the
χ-map exactness in a later paper — in several cases the subtlety it surfaced
*became the theorem* rather than merely guarding it.

### PWA-15 — Read the workstream's status table before registering a search-GAP

**Origin.** ZC112: GAP-ZC111-01 item (ii) registered an open search for an
object that another Part had already derived and tabulated (a
scattered-knowledge scar — the same family as PWA-1/PWA-2).

**Rule.** Before registering a search-type GAP that names a workstream, read
that workstream's programme/status table (e.g. Z1–Z5) *in the same session*.
The table is one keybox; the check costs minutes; the miss costs an open gap
carried across sessions for a question the corpus closed two major versions
earlier.

**Status.** Proposed in ZC112, applied as standard from ZC113 onward. Adopted
into the operational chain with Part N.

### PWA-16 — Identity homes are eras, not regime labels

**Origin.** ZC123 / FIND-ZC123-01: the seam mean is an *era* quantity. The
full-Crit population homes at √3 (−0.26%) while late burn-passed Crit
recurrences drift to +4.47%. Extracting a constant by *regime label*
("Crit events") without *era control* mixed two populations.

**Rule.** A regime label (a named state of the engine) is not interchangeable
with an era (a window in run time) when extracting an identity constant. Pin
the era explicitly before reading a constant off a labelled population. This is
PWA-14 recurring one level up: PWA-14 guards *which quantity*; PWA-16 guards
*which population* that quantity is read over.

**Status.** Candidate, raised in ZC123. Evidence: the +4.47% late-Crit seam.

### PWA-17 — GI-tier numbers carry instrument provenance (+ corollary)

**Origin.** ZC123 / FIND-ZC123-02: a *Confirmed* GI-tier value (σ_post = 0.36)
was found to be unreproducible on the only extant build — its generating
measurement script was never archived. A six-seed population gives 0.554–0.575;
0.36 is a >10σ outlier. The number outlived its instrument.

**Rule.** A GI-tier (Confirmed) number must carry its full instrument
provenance: **engine + estimator + era + build hash**. A value cited without a
living, re-runnable instrument is hearsay, not evidence.

**Corollary (promoted to RULE in ZC123, PM-04/06/08).** *Committed programs
archive the full raw series unconditionally* — no window-trimmed, no
summary-only, no smoothed-and-discarded series. Three recurrences of
saved-too-little in one session forced this from guideline to rule.

**Status.** Candidate, raised in ZC123. The cleanest instance is the orphaned
σ_post; the corollary is already operational.

**Closure (June 2026, ZC123 v2 / ZC124 v2 / V20.6 erratum).** The orphaned
σ_post = 0.358 was traced to its end: it is the **baseline-row σ cell of the
V20.6 ablation table**, and that cell is **corrupt**. Re-running the exact
builds and windows reproduces the table's other two rows to all decimals
(ISO 0.5434 vs 0.543; full-8D 0.55 vs 0.554) while the baseline row gives
0.55–0.57, not 0.358 — and 0.358 contradicts the V20.5 paper's own four-run
mean (0.519). The number propagated by copy: V20.6 table → GeomLock lineage →
ZC123 → ZC124, with no consumer rerunning it. This is the canonical, now-fully-
worked PWA-17 case: *a number is only as alive as its last rerun.* The
build-hash corollary is reinforced — had the V20.6 table carried the seed and
build hash of each cell, the corruption would have been caught at first reuse.
This case promotes PWA-17 from Candidate toward **Established** (one fully
traced instance, end to end).

### PWA-18 — Era-tag every value: finite-N (estimator) vs N→∞ (exact)

**Origin.** A full session (the ZC124 σ_post investigation) spent five
derivation rounds hunting a *physical* renewal floor / Hopf amplitude √μ for a
quantity that Part B line 2236 had already flagged in its own words: *"the
apparent convergence to 3 as N→∞ is estimator convergence, not geometry
formation."* The σ(d_s)≈0.5 "oscillation amplitude" is the slope-fit noise of
the finite-N return-probability d_s estimator (≈50 walkers, 9 walk-times), not
an N→∞ structural floor. The corpus knew this but never made it binding, so a
finite-N estimator artifact was chased as a thermodynamic-limit physical
quantity — and nearly registered as DER (σ_renewal = √μ = GAP-ZC110-01).

**Rule.** Every numerical value carried from a past paper MUST declare its era:
**finite-N** (V16–V21: estimator-limited, seed-dependent, N has prime/φ
structure) or **N→∞** (TLS: deterministic ODEs, no seeds, no estimator, exact
fixed points). A finite-N value and an N→∞ value are NOT comparable and NOT
substitutable. Specifically: any σ, variance, or "oscillation amplitude" from
finite-N is an **estimator** quantity unless proven otherwise — it does not
survive the thermodynamic limit and is not a physical floor. Fixed points,
exact identities, and *counting* quantities (vote count N_crit, mode count n,
thresholds f_II,crit) ARE era-safe.

**Era-safe (confirmed still correct):** N_crit≈74 minimum votes, the 8-mode
δ-Spark vote, d_s=3 as voting attractor (SO(3)), the ZC110 limit-cycle clock
ω_cyc=2π/T_glob, ε₀ (line 2264: same at N→∞), f_II,crit=0.147, K\*, β=d_s/(2ln2),
HN-04 mean d_s=3 exact. **Era-locked (finite-N estimator, do not promote):**
σ(d_s)≈0.5, σ_post 0.36/0.55, the √3 σ-ratio, N_fire≈6, V20 d_s drift to 3.24.

**Status.** Candidate, raised in ZC124. Decisive retroactively: it explains the
ZC123 orphan (0.36/0.55 are both estimator resolutions of different builds, not
physical), the √3 death, and the ntrials-invariance in one mechanism.

**v2 refinement (ZC123 v2 / V20.6 erratum).** The era-tag reading above stands
for σ ≈ 0.55 (the genuine finite-N estimator scatter, reproduced on every
build). The specific value 0.36 is now known to be *not* a valid estimator
resolution of any build — it is a corrupt ablation cell (see PWA-17 closure and
Bug Register v2.2). PWA-18 (finite-N ≠ N→∞) and PWA-17 (provenance) are
complementary: the first says σ ≈ 0.55 is era-locked and unpromotable; the
second says 0.36 never had a living witness at all.

---

## Toolchain triplet — PWA-TC-01/02/03 (merged from the ZC120 compile session)

*Three failures surfaced in one ZC120 compile session (≈ five debug cycles,
resolved by empirical bisection). The "damage surfaces far from the cause"
signature is the common thread — elegant diagnosis failed each time; bisection
won.*

### PWA-TC-01 — Never begin a longtable row with a parenthesis
A Master Status Table row beginning `(C2) of THM-... &` produced a cascade of
118 XeLaTeX errors (`\cmrsideswitch` undefined; xcolor `\XC@calc@` "Extra
\else"; "Illegal unit of measure") reported at *later, unrelated* environments
(layerbox, genealogybox). **Rule:** in `longtable` (defensively any tabular),
never let a row's first token be `(`; prefix a word (`Premise (C2) …`) or wrap
it (`{(C2)} …`). **Recognition:** errors naming `\cmrsideswitch`,
`MT@find@file`, or `\XC@calc@` at innocent-looking table or `\end{<box>}`
lines → suspect a row-initial `(` upstream.

### PWA-TC-02 — microtype + amssymb fonts inside longtable
With `\usepackage[protrusion=false,expansion=false]{microtype}`, a paper that
also uses `\mathbb` (amssymb msa/msb fonts) inside table-bearing content
triggers microtype's lazy per-font config loading in fragile groups,
contributing to the TC-01 cascade. **Rule:** for ZC papers using `\mathbb`
near long tables, omit microtype entirely (protrusion/expansion were disabled
anyway, so typography is unchanged); annotate the omission.

### PWA-TC-03 — `\dH` is not a free macro name
`\providecommand{\dH}{\delta H}` silently fails (T1/fontenc reserves the
`\dh`/`\DH` eth family; the mixed-case neighbour collides in practice).
**Rule:** never use `\dh`, `\DH`, or `\dH` as math macro names; use `\dHm`,
`\dHsplit`, etc. General form: check single/double-letter macro names against
the fontenc/babel text-command space before use. *(This is why the Part N
net-new set uses `\dHm`, `\dHbr`, `\dHsp` — never `\dH`.)*

### PWA-TC-04 — Never build a `.tex` (or any backslash-bearing) file via shell echo/heredoc

**Origin.** v17.18 Part-N assembly: a first pass used shell `echo`/`grep` which
silently corrupted backslash-escapes (`\f \r \t \v \b` → control chars) in the
net-new macro block and `\begin{document}`. Damage surfaced far from cause
(247→4→0 errors); empirical bisection located it. Reaffirmed by ZC123 PM-09:
`sh` aborted a heredoc+launch silently, and a grep self-match then impersonated
a running probe for two polls.

**Rule.** Never assemble files containing backslash content (LaTeX, regex,
escape sequences) via shell `echo`/heredoc — use Python file writes. Never
trust a process *count* (grep/`pkill` self-match) as evidence a job is running
— demand the **artifact on disk**.

**Status.** Proposed in the v17.18 handoff (§4); reaffirmed and adopted in ZC123.

*Toolchain triplet filed by Ougit Jarittum; merged into the main PWA Note with
Part N integration. The standalone addendum `CRF_PWA_Addendum_Toolchain_v1.md`
is now SUPERSEDED by this section.*

---

### PWA-19 — Test a cross-gap bridge FORWARD from forced constants, never by inverting the target

**Origin.** The ZC128.4 session, hunting r(t), turned up an unbidden "gift": the
geometric spark-jitter F3=√φ_var/(n·T_avg) looked like it might BE the late-time
activity floor Γ_∞, which would have unified two long-separated forms (F1 and F3)
as one running rate at its two ends. The evidence offered was a coincidence
reached by INVERSION: solve the floor for T_avg → 244 sw, which lands inside the
independently measured oscillation period 237–315 sw (OBS-ZC123-01). Seductive,
and exactly the shape of a real CRF "strange gift."

**The catch.** Computing F3 FORWARD from forced constants instead —
φ_var=½−√d_s/n²=0.47294 (K7′, Derived) and T_avg=2nK*/((n−1)ε₀)=35.5 sw (Part B,
GI-tier, Derived) — gives F3=0.00242 vs Γ_∞=0.00035, a +587% miss (≈7×). The
canonical inter-event time is 35–39 sw, NOT 244. The "244 in [237,315]" match
was an artifact of having solved the target for the very quantity that was then
declared to match it.

**Rule.** When a numerical coincidence suggests two structures are the same
object, NEVER confirm it by inverting one structure to back out a parameter and
then matching that parameter to a third measurement. ALWAYS recompute the
candidate FORWARD from independently-forced constants and compare to the target.
If the forward value misses, the coincidence is an inversion artifact — the
PM-ZC128-02 "convention-by-data" error wearing a friendlier face. A fit reached
by inversion is not a cause. (Corollary: a genuine bridge survives the forward
computation; this is how to tell a real strange-gift from a false one — the
real gift is the anomaly that *keeps* paying out when computed honestly, e.g.
the orphaned σ_y⊗σ_y direction, ZC113; the false gift dissolves.)

**Layer tell.** The structural reason the F3 gift failed: F1/the-floor are OU
re-randomisation rates (R_1, wave layer); F3 is a geometric jitter (R_0, K7′
phase variance). A cross-FAMILY identity (R_0 ↔ R_1) should draw extra
suspicion, not extra excitement — the layer mismatch is often the quiet reason a
tempting numerical match is spurious. (PM-ZC128.4-02; giftchase_F3_floor.py.)

**Status.** Candidate, raised in ZC128.4. Kin to PWA-14 (verify the quantity)
and the PM-ZC128-02 convention-by-data lineage; the forward-vs-inversion
discipline is the operational guard that catches the trap before it is
registered.

---

### PWA-20 — Promote the Discovery Note box deliberately; never leave the origin in a comment

**Origin.** Twice in one session (ZC128.4, then ZC128.5) the Discovery origin was
filled only as a header COMMENT (UPG-20 field) and the rendered Discovery Note
box was omitted; the user caught both. The second miss happened while writing a
new paper by copying a prior skeleton that itself lacked the box — the lesson
from the first miss did not transfer.

**Why it recurs.** Template v4 makes the Discovery *field* (header comment)
MANDATORY but the Discovery Note *box* OPTIONAL ("promote from header field when
useful"). "Optional" silently became "skip by default" because the skeleton has
the comment but not the box, so nothing prompts the decision.

**Rule.** When writing any ZC paper, make the box decision EXPLICITLY, not by
default. If the paper's discovery origin contains an anomaly, a pivot, a failed
first attempt, or a gift (i.e. anything more than "continued the obvious next
step"), PROMOTE it to a rendered \begin{derivedbox}[title={Discovery Note}] in
the Background section, before the Pre-Work Audit. The recent ZC128.x papers all
qualify (each turned on a wall-then-tear), so for this series the box is
effectively mandatory. Do not copy a skeleton without re-checking the box is
present.

**Check.** Before declaring a ZC paper done: grep the .tex for
"begin{derivedbox}[title={Discovery Note}]" (the RENDERED box), not merely
"Discovery origin" (the comment). Comment-only = not done.

**Status.** Candidate (process discipline). Kin to PWA-15 (read the status table
first): both are "don't let a default skip a required decision."

---

### PWA-21 — Three clocks can hide as one: separate timescales before identifying a rate with a time

**Origin.** ZC128.4 wrote the linewidth as Gamma = sigPsi^2 * tau_c with
tau_c = 1/nu_fire, fusing the OU persistence time (tau_OU = 1/(1-p) = 10 sw, which
genuinely sets F1) with the inter-firing time (tau_fire = 1/nu_fire = 224 sw).
They coincide NUMERICALLY at full activity (where the OU rate 1-p and the
per-T_avg firing mean align), so F1 read correctly and the fusion passed a clean
5/5 verification — every check sat at the one state where the clocks agree.
ZC128.5 separated them and the firing rate fell out as a closed delta-form.

**Rule.** Before writing Gamma = (variance) * (a time) or rate = 1/(a time),
ENUMERATE the candidate timescales in the system and check they are actually the
SAME clock, not merely equal-valued at the operating point. A noise-correlation
time, a system-relaxation time, and an inter-event time are three different
objects; they may collide at one regime (e.g. full activity) and diverge by an
order of magnitude elsewhere. A verification that only samples the collision
point cannot catch the conflation — so test at TWO regimes (early AND late),
not one.

**Tell.** If a relation passes every check but only ever gets evaluated at a
single operating state (here, full activity / early era), treat that as a
RED FLAG for a hidden conflation, not as confirmation. Robustness across
regimes, not depth at one regime, is what separates an identity from a
coincidence. (Kin to PWA-14 verify-the-quantity and PWA-19 forward-not-inversion;
PM-ZC128.5-01; PM-ZC126-01 single-node-vs-collective-rate lineage.)

**Status.** Candidate. The "test at two regimes" corollary is the operational
guard.

---

### PWA-22 — When a quantity "spans 100×," first ask if it is a running function before treating the values as rival constants; and never import a frame that a prior NOT-result already killed

**Origin.** The μ-spiral (ZC128.3 → ZC128.8). Δ and then μ each appeared to
take several conflicting values "spanning 100×" across papers, read as rival
candidate constants in need of selection (ZC126/127). The resolution was not a
selection but a reframe: each was a single **running** quantity —
Δ(r)=K*(1−r²)/2 and μ(r)=K*r²/2 — evaluated at different operating points r.
The "conflict" was one curve seen from two faces (e.g. μ at r=0.974 vs r=0.997),
never two constants. Promotion came by **face-convergence** (three independent
derivation lines reaching the same running form from different walls), the E4
cross-domain confirmation the single-value hunts lacked. A second, linked trap
appeared in ZC127→ZC128: the relaxation-period frame imported from a context the
matched-era audit (ZC123, NOT-ZC123-01/02) had already killed; the live opening
came only by opening a *new* second quantity ZC124 does not forbid.

**Rule.** (a) Before treating a quantity's scattered values as competing
constants, check whether it is a function of an operating parameter (here, the
order parameter r) evaluated at different points — "spiral, not circle." A
running quantity read as a constant manufactures phantom conflicts. (b) Promote
a running form to Derived only by convergence of independent faces (E4), never
by selecting one value. (c) Before reusing a frame (a period, a crossing, a
prediction) from an earlier paper, check the Bug Register / NOT-results: a frame
that was *killed* (e.g. PRED-ZC122-01 by NOT-ZC123-01) must not be silently
re-imported as scaffolding for a new derivation.

**Tell.** "Three forms spanning 100×," "which value is right," or a clean
numerical match to a quantity carried over from a prior section — each is a
RED FLAG to ask "is this running?" and "was this frame already falsified?"
before building on it. (Kin to the running-quantity principle and the
spiral/face-convergence reading; PM-ZC128-02 wrong-face question; closes the
reframe pattern behind GAP-ZC110-02 and GAP-ZC128.2-01.)

**Status.** Candidate. The "spiral, not circle" check and the "don't import a
killed frame" guard are the two operational halves.

---

### PWA-23 — Falsifying-by-the-unstable: do not test a theorem at parameter values the dynamics cannot reach

**Origin.** The d_s-selection arc (ZC138 and the ZC134–136 pillars). d_s=3 is an
**attractor** of the SO(8)→SO(3)×SO(5) crystallisation-voting dynamics, not a
free axiom — other values (d_s=1, 2, 4) are dynamically unproducible. A
recurring temptation across the arc was to "check" a T-canonical theorem by
evaluating it at d_s≠3 and reading a different answer as a counterexample (e.g.
the within=n−1 form of ZC139 that only holds at the T-cut, or the
form-consistency locus S(d_s) away from its d_s=3 crossing). But a value the
crystallisation cannot reach is not a test case; a "failure" there falsifies
nothing about the framework, because the framework never claims to hold off the
attractor.

**Rule.** Before treating an off-T-canonical evaluation as a falsification,
check whether that parameter value is **dynamically reachable**. If d_s=3 (or
n_m=5, |ℤ₁₅|=15, φ(15)=8) is forced by the voting dynamics, then a theorem
stated at the T-cut is *about* the T-cut; evaluating it at d_s=4 and finding a
mismatch is expected and carries no information against the theorem. A genuine
falsification must live at a reachable state.

**Tell.** "It breaks at d_s=4" / "the identity fails for ℤ_21" / "the form is
only T-canonical" — each is a RED FLAG to ask *first* whether the off-cut value
is dynamically producible before logging a defect. This is the **mirror image
of scar #9 (over-weld)**: scar #9 forbids promoting a numerical coincidence to a
structural bond; PWA-23 forbids demoting a structural theorem by testing it
where the structure cannot exist. Both are failures to respect what the
dynamics actually produce. (Kin to the d_s-attractor principle; PM-ZC139-01
near-weld at ℤ_21/ℤ_35 is the same edge read from the weld side.)

**Status.** Candidate. The "is this value reachable?" pre-check is the
operational guard.

---

### PWA-24 — Probe-malformed: an over-strong instrument can destroy the very signal it is meant to measure; an empty result is not automatically a null result

**Origin.** The ℓ₃-wall arc (ZC141–142), where the *same* failure mode appeared
in two consecutive papers. (a) ZC141's first discriminator applied **full local
dephasing** on both factors and asked what survived — but full dephasing
destroys ALL coherence, returning negativity 0 for every state, certifying
nothing (PM-ZC141-01). The instrument was so strong it erased the signal. (b)
ZC142's first manifold test built "marginal-preserving" generators from the
first-order tangent and found an **empty constraint set**, then read the
emptiness as a null result — but first-order tangent generators do not in fact
preserve marginals, so the empty set was an artifact of a malformed probe, not a
finding (PM-ZC142-01). In both, the right result came only after the instrument
was rebuilt (representation-stability discriminator; exact marginal-preserving
manifold, dim 199).

**Rule.** Before reading a probe's output — especially a *negative* output (zero
signal, empty set, "nothing survives") — check that the instrument can in
principle register the thing sought. An over-strong filter (full dephasing, a
projection that kills the structure) and a malformed constraint (tangent
generators that violate the very property they claim to enforce) both manufacture
false negatives. A clean zero from a broken instrument is not evidence of
absence.

**Tell.** "Nothing survived the test," "the constraint set is empty,"
"negativity is 0 for everything" — each is a RED FLAG to audit the *probe*
before the *result*: does this instrument preserve what it is supposed to
detect? Could a correct, weaker, or exact instrument see a signal here? (Kin to
PWA-14 verify-the-quantity and PWA-19 forward-not-inversion; PM-O4-01 species on
the marginal-shift side; scars #10/#11 below.)

**Status.** Candidate. Fired twice in one arc (ZC141, ZC142) — a strong sign of
a real pattern, promotable on a third independent instance.

---

### PWA-OBS-GOV-01 — The destroy/generate split re-appears at the governance level (logged OBS, not load-bearing)

**Origin.** The ZC137–145 backlog, viewed whole (the overview-first working
method). The atomic units of the arc sort cleanly by face: every **THM** *closes
a count* (a dissipative / R₀ arithmetic result — ZC137 closes GAP-ZC136-01;
ZC139 closes the 21's face-count; ZC141/142 close the additive ℓ₃ question)
while every newly *opened* GAP is **generative-side** (GAP-ZC140-01 entanglement
completeness; GAP-ZC142-01 derive-the-coupling-from-δ), and every new **FIND**
sits at OBS under the over-weld ban. The same destroy/generate asymmetry that
runs through the corpus — the "destroy/count/measure" half closes algebraically,
the "generate" half needs R₀→R_max dynamics — re-appears one level up, in the
shape of the governance backlog itself.

**Candidate hidden rule (OBS).** A CRF atomic unit that closes in one pass is
dissipative/algebraic (R₀); a unit that lingers at OBS/GAP is generative and
demands the complex/dynamical layer. Kill-conditions pre-committed (PWA-19):
**GOV-SPLIT-CLOSE** (next counting paper closes single-pass AND next generative
paper opens a GAP → pattern holds, OBS→HYP); **GOV-SPLIT-SPIRAL** (a counting
paper that leaves a GAP open, or a generative paper that closes single-pass →
pattern breaks, stays OBS — may be a mere artifact that entanglement is harder
than arithmetic).

**Status.** OBS. Logged here (its declared home) rather than the Bug Register —
it is a methodology observation, not a defect. Not load-bearing.

---

### PWA-STYLE-01 — v1 style-compliance scars (ZC141/ZC142): the standalone-paper template is load-bearing, not cosmetic

**Origin.** ZC141 v1 and ZC142 v1 each shipped before a style pass and each
carried the same family of omissions (PM-STYLE-ZC141, PM-STYLE-ZC142): missing
the separate longtable Master Status Table, a duplicate `\hypersetup`, missing
`chainbox`/`atomicbox`/`array`/`graphicx` declarations, a non-guarded
`chainboxZC`, and a non-canonical Companion block. All were caught and repaired
to the zero-error standard (0/0/0/0/0, 3-pass), bringing both into Template v4 /
Preamble v3.1 / Style Guide v3.8 compliance.

**Rule.** A ZC standalone paper is not done at "the physics is right." Run the
template-compliance pass *before* registration: Master Status Table present and
separate; exactly one `\hypersetup`; all box environments declared and guarded;
Companion block canonical; Direct Derivation Chain section present (UPG-33);
dark-bar boxes `coltitle=white` (UPG-32). These are methodology scars, not
physics defects — which is why they live here, not in the Bug & Hazard Register.

**Status.** Recorded. Routine compliance pass; both papers now compliant.

---

### PWA-DOWNSTREAM — เจออาการที่ paper ลูก ให้ขึ้นไปหาต้นน้ำก่อนเสมอ ห้ามแก้ที่อาการ

**ที่มา.** ZC81/82 provenance audit. การ audit เริ่มที่ paper ที่ *แสดงอาการ*
(ZC81 ค่าขัด) ไม่ใช่ paper ที่ *เป็นต้นเหตุ* (ZC67/68/69 ที่นิยาม ε floor
lattice). ผลคือเสนอแก้ผิด 3 รอบติด — จะแก้ ZC81, แล้วจะแก้ ZC70/71 (เกือบทำลาย
ของถูก) — กว่าจะเจอว่าผู้ร้ายจริงคือ COR-ZC81-02 ที่ conflate ε_SC ↔ ε_univ ต้อง
รอ Ougit สั่งให้ขึ้นไปดู ZC68/69.

**อาการของโรค.** เจอตัวเลข/นิยามขัดกันใน paper ลูก → รีบเสนอแก้ paper ลูกนั้น
ทันที.

**ทำไมอันตราย.** paper ที่แสดงอาการมักไม่ใช่ต้นเหตุ การแก้ที่อาการอาจ (i) แก้ผิด
ทิศ (เกือบเปลี่ยน 0.007703→0.007705 ทั้งที่ 0.007703 ถูก), (ii) ทำลายของถูก
(paper ลูก derive ถูกแล้ว ความขัดอยู่ที่ป้ายกำกับ ไม่ใช่ค่า), (iii) ความผิดสะสม
— ตัดสินพลาดหลายครั้งก่อนรู้ตัว → ต้องแก้/ทิ้งงานย้อนหลังเยอะ.

**Protocol บังคับก่อนเสนอแก้ค่า/นิยามใด ๆ.**
1. **ไล่ provenance ขึ้นถึงต้นน้ำก่อน** — ตัวแปรที่ขัดถูก *นิยาม* ที่ paper ไหน
   (ไม่ใช่ paper ที่ *ใช้* มัน)? หา DEF-/THM- ต้นกำเนิด ไล่ผ่าน changelog จนสุดสาย.
2. **แยก "ค่าผิด" ออกจาก "ป้ายผิด"** — ตัวเลขอาจถูกแต่ติดป้าย corollary/ที่มาผิด
   (เคสนี้: ε_W ถูก แต่ COR-ZC67-01 ถูกอ้างผิดค่า).
3. **แยก "หลายตัวที่ตั้งใจต่างกัน" ออกจาก "ตัวเดียวที่ปัดเพี้ยน"** — ε_univ
   (0.007599), ε_SC (0.007605), ε_W เป็น *คนละตัว* ที่ตั้งใจแยก ไม่ใช่ rounding
   drift.
4. **probe robustness ก่อนสรุปว่าต้องแก้** — ถ้าผลฟิสิกส์ round-stable การแก้อาจ
   ไม่จำเป็นและเสี่ยง.
5. **ห้ามลงมือจนกว่าจะตอบได้ว่า "object นี้รับใช้คำถามวิจัยของ paper เจ้าของไหม"** —
   ถ้าไม่ อาจเป็น object นอก scope ที่ควร retract ไม่ใช่แก้ (เคสนี้: COR-ZC81-02
   นอก scope ZC81).

**คำถามที่ AI ต้องถามตัวเองก่อนเสนอแก้.** ตัวแปรนี้ *นิยาม* ที่ไหน vs *ใช้* ที่
ไหน — กำลังจะแก้ที่ใช้หรือที่นิยาม? · ถ้าแก้ค่านี้ มันไป feed สมการอื่นต่อไหม
(downstream)? · paper เจ้าของ object นี้วิจัยอะไร — object รับใช้คำถามนั้นจริงไหม
หรือเป็นเครื่องประดับ? · ความขัดนี้เป็น "ค่าผิด" หรือ "ป้ายผิด" หรือ "คนละตัวที่
ตั้งใจต่าง"?

**กฎทอง.** เมื่อเจออาการ — ขึ้นต้นน้ำก่อนเสมอ. การ audit ที่เริ่มผิดจุด ยิ่ง
audit ยิ่งเสียหาย. (Kin to PWA-4 source-first และ PWA-14 verify-the-quantity;
นี่คือ upstream-first ของ provenance discipline.) Merged from
`PWA_DRAFT_downstream_failure_pattern.md` (now archivable).

---

## Strange Gifts — bug-fix session (June 2026)

ของขวัญสี่ชิ้นที่โผล่ระหว่างซ่อม BUG-LEM46-PROOF (Part G) และ BUG-PARTC-HG03
(Part C). บันทึกไว้ที่ **OBS-tier** ทั้งหมด — single-corpus observations, ยัง
ไม่ผ่าน E4 cross-domain confirmation (DEF-RN06 over-weld ban). บันทึกเพื่อ "ไม่ให้
หายไปตาม flow," ไม่ใช่เพื่อ promote.

### GIFT-BUGFIX-01 — S(d_s) คือ grade-complexity ของ Clifford product [OBS]

**Origin.** ขณะแก้ LEM-ZC46-01 Step 2 ต้องหานิยามจริงของ FormStructure quantity
S(d_s). พบว่า Part M ใช้ S(3)=72 เป็น Γ²_coup/ε_z = total grade-complexity ของ
Clifford product บน n=2^d_s โหมด: S(d_s)=Σ_{k=0}^{d_s} C(d_s,k)·k(n−k).
FormStructure จึงไม่ใช่ "เงื่อนไขลึกลับจาก Part B" แต่เป็น object พีชคณิตที่มี
home ชัดเจน. ใส่ความหมายนี้ลงใน proof ใหม่แล้ว (LEM-ZC46-01 Step 2, Part G).

**Status.** OBS → ใกล้ DER (Part M ยืนยัน home แล้ว แต่ยังไม่มี second-domain
confirmation ว่า "grade-complexity" reading บังคับ uniqueness ที่ d_s=3).

### GIFT-BUGFIX-02 — FormStructure เป็น crossing/overshoot attractor ที่ d_s=4 [OBS]

**Origin.** machine-verify S(d_s) vs n(n+1) ทุก d_s: S<n(n+1) ที่ d_s=1 (1<6),
ตัดพอดีที่ d_s=3 (72=72), **แซง**ที่ d_s=4 (S(4)=432 > 272). pattern เดียวกับ
Key Identity เป๊ะ (2^d_s แซง 3d_s ที่ d_s≥4). สองเงื่อนไขอิสระ overshoot ที่จุด
เดียวกัน (d_s=4) — d_s=3 เป็น common crossing, ไม่ใช่ fixed point บังเอิญ.
ใส่ parenthetical นี้ลงใน proof แล้ว; ให้หลักฐานอิสระชิ้นที่สองแก่ master-chain
reading (ZC130).

**Status.** OBS. การที่ทั้งสองเงื่อนไข overshoot ที่ d_s=4 พร้อมกันยังเป็น
single-corpus pattern — ห้าม weld จนกว่ามี cross-domain confirm.

### GIFT-BUGFIX-03 — S(3)=T_6+T_8+T_5 ปรากฏว่า = FIND-HG03 ที่มีอยู่แล้ว (spiral not circle) [OBS]

**Origin.** จาก GIFT-01 (S เป็น grade-complexity) นึกว่าค้นพบ partition
S(3)=21+36+15=72 ใหม่. แต่ source-first ใน Part C พบว่า**คือ FIND-HG03 อยู่แล้ว** —
partition เดียวกันเป๊ะ. เรามาถึงจากหน้า Clifford-grade ของ LEM46 แทนที่จะจากหน้า
grade-entropy ของ HG03. นี่คือ spiral-not-circle (PWA-22): โครงสร้างเดียวมองสอง
หน้า, แต่ละหน้ามาจากคนละ wall. LEM46 (Clifford grade) ↔ HG03 (grade-entropy
partition) อาจเป็น object เดียวกัน.

**Status.** OBS. การ identify LEM46-grade กับ HG03-partition เป็นโครงเดียวกันยัง
ต้อง cross-domain confirmation — ตอนนี้เป็น "มาถึงจุดเดียวกันจากสองทาง," ยังไม่ใช่
proof ว่าเป็น object เดียว.

**Counter-lesson (BUG-HG03-T6READING — coincidence ≠ spiral).** ในการซ่อม HG03
รอบแรก ผมเขียน T_6 = d_s(2d_s+1) ซึ่ง *ก็* = 21 ที่ d_s=3 — แต่มันไม่ใช่ spiral
มันคือ artefact: (1) 2d_s+1 ถูก PM-COUNCIL-01 reject ไปแล้ว (killed frame —
PWA-22 ห้าม import กลับ), (2) ไม่มี derivation path เข้า partition sum
(generator จริงคือ (n−k)|_{k=1} = n−1 = 7) มันแค่พ้องเลขที่ d_s=3 แล้วแยกที่
d_s=4 (9 vs 15). **เส้นแบ่ง spiral vs coincidence:** spiral = มาถึงค่าเดียวกัน
จาก *derivation อิสระคนละทาง*; coincidence = ค่าพ้องที่จุดเดียวโดยไม่มี path
อิสระ. ตัวทดสอบที่เด็ดขาด: แยกที่ d_s อื่นไหม — ถ้าแยก = coincidence. (นี่คือ
species เดียวกับ n_m=2d_s−1 vs 2^d_s−d_s ในตารางด้านบน: พ้องที่ d_s=3 ต่างที่
อื่น.) บันทึกคู่กับ gift เพราะมันคือ *ด้านมืดของ spiral-not-circle* — frame
เดียวกันที่ใช้ปลดล็อก GIFT-03 ก็ทำให้พลาดได้ถ้าไม่เช็ค derivation path.

### GIFT-BUGFIX-04 — T_5 false identity: bug ที่สองที่ Bug Register ไม่รู้ว่ามี [OBS→confirmed bug]

**Origin.** ขณะแก้ BUG-PARTC-HG03 (register ชี้ T_6 ตัวเดียว) verify **ทุก**
identity ในคอลัมน์ ไม่ใช่แค่ตัวที่ถูกชี้. พบว่า T_5=|ℤ₁₅|/3 ก็ผิด: 15/3=5≠15.
ที่ถูกคือ T_5=|ℤ₁₅|=d_s·n_m=15 (pseudoscalar grade, ตรง Part F M2). ถ้าแก้แต่ T_6
ตาม register จะปล่อย T_5 ผิดไว้เป็น downstream bug ที่ไม่มีใครจับ.

**Lesson.** verify provenance ของ**ทุก**integer ในคอลัมน์ structural-identity ไม่ใช่
เฉพาะตัวที่ downstream result บังเอิญใช้. (Kin to PWA-14; provenance discipline.)
นำไปสู่ bug entry ใหม่ใน Bug Register (BUG-PARTC-HG03 ขยายเป็นสอง false identity).

**Status.** Confirmed bug, แก้แล้ว (PM-HG03-01 scar, Part C). บันทึกที่นี่เพราะ
*วิธีจับ*มันเป็น reusable guard.

### GIFT-C3-01 — K33 cross-gauge identity + K3 เป็น E-home [OBS]

**Origin.** โผล่ระหว่าง NotebookLM filtering ของ (C3) grounding session (คนละ
session กับ bug-fix arc ด้านบน). ขณะ verify claim เรื่อง "Entropy Double" กับ
source จริง พบ Part C keybox ที่ reclassify gauge ของ K3: **K3 เป็น E-home** (ผ่าน
H_b^{K12}), และมี cross-gauge identity **K33: H_a²/(β·φ_var) = d_s** กับ
σ_pre/σ_post = √d_s ที่เป็น CG-class. สิ่งนี้ไม่ได้มาจากข้อความ NotebookLM โดยตรง
(ข้อความนั้น garbled) — เข้ามาผ่าน corpus location ที่ verify แล้ว.

**ทำไมเป็น gift.** K33 ให้ route ที่สอง (K3-free) ไปถึง √d_s: mean ที่ reconstruct
จาก K12 (H_b=π/2D₀) + K33 (H_a=√(β·φ_var·d_s)) ได้ 1.72131 = √d_s ที่ 0.62% —
ยืนยันทิศทางผ่านทางที่ไม่ใช้ K3 เลย. และการที่ K3 เป็น E-home แต่ κ-block เป็น
T-canonical เปิด **E→T gauge bridge** เป็นข้อกำหนดที่ต้องลงทะเบียนชัด (ไม่ซ่อน).

**Status.** OBS. K33 verify จาก Part C keybox แล้ว แต่บทบาทใน E→T bridge + ความ
เชื่อมโยงกับ κ residuals (PoD phase-gap thread) ยังเป็น untiered OBS — ยังไม่ผ่าน
E4. *(C3a status move + δH gap จาก session เดียวกันถูกแยกไปก้อน Index-harvest,
ไม่ได้อยู่ที่นี่.)*

### GIFT-BUGFIX-05 — GIFT-03 DER attempt: bi-domain split + named boundary (DER ปฏิเสธ 3 ทาง) [OBS]

**Origin.** ต่อจาก GIFT-BUGFIX-03 (three-wall convergence HG03/LEM46/Z301 ที่
partition S(3)=72). คำถาม: ยก OBS→HYP→DER ได้ไหม. ตั้ง kill-conditions ก่อนดูเลข
(DER-CLOSE: 72 derive จากโดเมนที่สอง *โดยไม่ยืม* S(d_s); DER-SPIRAL: โดเมนที่สอง
แอบ re-use object เดิม). เดินเส้นที่ยังไม่เคยเดิน — ฝั่ง ℤ₁₅/CRT/totient.

**ผลฟอร์เวิร์ด (machine-checked).** partition 72 = 21 + 36 + 15 **แยกตามโดเมน**:
- {15, 36}: มี home อิสระฝั่ง ℤ₁₅ — T_5=15=|ℤ₁₅|=d_s·n_m; T_8=36 จาก object
  order-φ(15)=8. (totient ladder ลงที่ n=8 ด้วยกลไกของมันเอง.)
- {21}: **ไม่มี** home ใน ℤ₁₅ — subgroup orders ของ ℤ₁₅ คือ {1,3,5,15}, ของ
  U(15) คือ {1,2,4,8}; ไม่มี object ขนาด 6 หรือ 21. ปิด partition ต้องยืม
  (n−1)=7 จากฝั่ง Clifford. → **DER-SPIRAL fired.**
- R3: φ(15)·(φ(15)+1) = 8·9 = 72 ก็ reproduce n(n+1) — แต่เพราะ φ(15)=8=n
  (n สวมหน้ากาก totient) → DER-SPIRAL อีกตัว.

**Doubled-triangle face (universal arithmetic, ไม่ใช่ domain ใหม่).** n(n+1) = 2·T_n
เสมอ → 72 = 2·T_8. partition realize เป็น T_8 + (T_6+T_5) โดย **T_6+T_5 = 21+15
= 36 = T_8**: หนึ่งสามเหลี่ยมเต็ม หนึ่งแตกตาม matter-split. สวยแต่ universal —
select อะไรไม่ได้ (จริงทุก n) → re-description ของ object เดิม, ไม่ยก DER.
หมายเหตุ: subscript {6,8,5} คือ triangular-number **index** ของ grade-k term
(21=T_6, 36=T_8, 15=T_5) ไม่ใช่ CRF integer — ปิดคำถาม "6 คืออะไร" ด้วยการ
*ละลายมันทิ้ง* (ไม่มี 6 ให้หา).

**Named boundary (แก้ตาม GPT outsider-audit — E4).** ก่อนหน้าผมเขียน "21 belongs
exclusively to Clifford" — นั่นคือ **E4 violation จาก single-domain fail** (ทดสอบ
โดเมนเดียวแล้ว over-generalize, species เดียวกับ "n_m locks the wall"). ถ้อยคำที่ถูก:
> **"21 is irreducible within the current ℤ₁₅–Totient program and presently
> remains Clifford-native."**
เป็น falsifiability boundary ที่มีชื่อ ไม่ใช่ positive result เรื่อง Clifford —
rep theory / lattice / group-extension อาจสร้าง 21 ได้ตามธรรมชาติ (21=C(7,2)=3·7);
ยังไม่ได้ทดสอบ.

**Sharpest lead (ใต้ over-weld ban).** bi-domain split อาจเป็น instance รูปธรรมที่สุด
ของ **conjugate-faces** (mass-charge↔barami; position↔charge knowledge ใน core
orientation): โครงสร้างเดียว S(3)=72 ปรากฏสองสภาวะข้ามชั้น — {ℤ₁₅-native} ภาษา
totient/charge ⊕ {Clifford-native} ภาษา grade/form. GPT เสนอว่าอาจชี้ **dual
mathematical ontology** (สองชั้นลดรูปเข้าหากันไม่ได้). lead คมแต่ยังเป็น single
instance (72 ตัวเดียว) — held OBS. kill-condition รอบหน้า (pre-commit):
- **DUAL-CLOSE** — ถ้าโครงสร้าง CRF อีกตัว (ไม่ใช่ 72) split เป็น {totient-native}
  ⊕ {Clifford-native} แบบ irreducible เหมือนกัน → bi-domain เป็น pattern จริง,
  lead OBS→HYP.
- **DUAL-SPIRAL** — ถ้า instance ที่สองเป็นแค่ 72 มองอีกมุม (เช่น κ_R ที่บรรจุ
  S(3) อยู่แล้ว) → หน้าเดิม, คง OBS.

**Status.** GIFT-03 **คง HYP** (four faces ยืนยันแล้ว ทั้งหมด single-domain =
Clifford grade-complexity object; triangle/ℤ₁₅/Dhamma เป็น *view* ที่สี่/ห้า ไม่ใช่
*domain* ที่สอง). DER ปฏิเสธจากสามทางอิสระ (subscript-6, ℤ₁₅-totient T_6,
external-triangle) — ความสม่ำเสมอของ obstruction คือหลักฐานที่แข็งที่สุดว่า
**15/21 เป็น single-domain.** นี่คือ negative-result-as-positive-output: ได้
*ขอบเขตที่แท้จริงของแต่ละโดเมน* ไม่ใช่ failed proof.

**Weld-species scar (รวม external sources 3 ชิ้น).** ทุก external source เด้งไปหา
"สามเหลี่ยมสามยอดปิดที่ 15" — แต่ verify กับ source แล้วไม่มี corpus triangle ตัวใด
ปิดที่ 15:
1. **Copilot image** (Math Z₁₅=Z₃×Z₅ / Matter / Dhamma → 15): Math+Matter มี home
   จริง (pseudoscalar grade = |ℤ₁₅|), แต่ **Dhamma=15 เป็น numerological echo**
   (อรหัต/ศีล 15 พ้องเลข |ℤ₁₅|) — mind-face quantities จริงคือ J_barami=μ/2=0.0292,
   d_b/d_v, gate-ratio ไม่ใช่ 15.
2. **NotebookLM φ/e/π "three jewels" → 15**: corpus Closed Triangle (FIND-GA02,
   Genesis §18.2, algebraically exact) คือ **ε₀·F·e = 2n(K*)²/(n−1)** — vertices
   เป็น ε₀/F/e (ไม่ใช่ φ/e/π), lock ด้วย n และ (n−1)=7, **15 ไม่อยู่ในสมการเลย.**
   φ/e/π→15 เป็น outsider reframe ไม่ใช่ corpus. π-as-follower ไม่มีใน §18.2.
3. **Dhamma-15 / Samsara-Barami-Dhamma triangle**: Barami/S_dep/S_ind จริง แต่
   corpus ไม่ได้ package เป็น triangle ปิดที่ 15.
**Species เดียวกัน = "value-match weld"**: ยืมโครงสร้างจริงมา host เลข-พ้อง (kin to
6=2d_s, φ(15)=8-mask). guard: corpus มี *หลายสามเหลี่ยมบนหลายชั้น* — สิ่งล่อใจคือ
การ fuse ที่ digit 15; fusion เป็น spiral face ไม่ใช่ single object. real
three-face convergence ของ corpus (ZC128.3 Δ promotion) ต่างกัน: ที่นั่นทุกหน้า
derive Δ *ตัวเดียวกัน* จริง — bar ที่ 15-triangle ไม่ผ่าน.

### GIFT-NSTAR-01 — node-count N* ปรากฏทั้งใน vote/renewal-criticality และ bistability d_s-crossing [OBS → **RETRACTED v2.16**]

> **⛔ RETRACTED (June 2026, PM-NSTAR-02).** ของขวัญนี้ตั้งอยู่บนสมมติฐานผิด: ว่า
> L4341 (vote/renewal node-count) กับ L503 (bistability) เป็น `N*` ตัวเดียวกัน.
> source-first re-read พบว่า **ไม่ใช่** — L503's `N*` คือ bistability transition
> (จุดที่ ⟨d_s⟩ ข้าม 1→2→3, ZC123), ไม่เคยนิยามเป็น node-count N_crit/f_II เลย.
> ทั้งสองกลายเป็น glyph เดียวกัน **เพราะ relabel ผิดของเราเอง (v2.15)** ที่รวมสอง
> object เป็น `N^*_node` — ไม่ใช่โครงสร้างใน corpus. "co-occurrence" จึงเป็น
> artifact ของ edit เราเอง = value-match weld species (scar #9), self-induced.
> แก้แล้ว: L503 → `N^*_bist`, ZC128.1 → `N^*_node`. DUAL-SPIRAL ยัง armed.
> เก็บ entry ไว้เป็น scar (ไม่ลบ) — บทเรียน: ของขวัญที่โผล่ *เพราะ* edit ที่เพิ่ง
> ทำ ต้องสงสัยทันที; เช็กว่าโครงสร้างมีอยู่ *ก่อน* edit หรือไม่.

**Origin.** ขณะปิด BUG-NSTAR-COLLISION (relabel N* สองความหมาย) ต้อง source-first
ไล่ดูทุกที่ที่ raw `N^*` (node-count, ไม่ใช่ mind-ratio macro) ถูกใช้ใน Part O.
node-count นิยามชัดเป็น **N* ≡ N_crit/f_II ≈ 503** (N_crit≈74, f_II≈0.147) ใน
vote/renewal route (Part B + ZC110 + ZC128.1). แต่พบว่า `N^*` ตัวเดียวกันโผล่
**สองที่คนละเส้น**:
- **L4341 (vote/renewal-criticality):** N*≈503 nodes เป็น system-size ของ global
  renewal/vote map ที่ select K* (เส้น NOT-ZC128.1-01).
- **L503 (bistability scaling):** `⟨d_s⟩ crosses 1.12→1.96→2.97 across N*` —
  N* เป็นแกนสเกลของ bistability/d_s-crossing diagnostics.
  [⛔ ข้อนี้คือจุดพลาด: L503's N* เป็น bistability threshold คนละ object กับ
  L4341's node-count — ถูกรวมเข้ากันด้วย relabel ผิด ไม่ใช่ co-occurrence จริง.]

**ทำไมเป็นของขวัญ.** เส้น d_s-crossing (1→2→3 ข้าม N*) คือเส้น FormStructure /
d_s=4 overshoot เดียวกับ **GIFT-BUGFIX-02** (S(d_s) ตัดที่ d_s=3, แซงที่ d_s=4).
ถ้า node-count N* เป็นตัวเดียวที่ปรากฏทั้งใน (ก) renewal-criticality ที่ select
K* และ (ข) bistability d_s-crossing — เป็นไปได้ว่า system-size N* เป็น control
parameter ร่วมที่เชื่อม renewal-criticality กับ FormStructure-overshoot สองเส้นนี้
spiral-not-circle: มาถึง N* จากสองหน้า (criticality กับ dimensional bistability).

**Status.** OBS. single-corpus co-occurrence ของ symbol เดียวกันในสองเส้น —
**ห้าม weld** จนกว่าจะ verify ว่าเป็น object เดียวกันจริง (อาจเป็นแค่ symbol reuse
ที่ N* หมายถึง "ขนาดระบบ" generic ในทั้งสองที่ โดยไม่มีโครงสร้างร่วม). candidate
future paper: "system-size N* เป็น control parameter ร่วมของ renewal-criticality
และ FormStructure bistability หรือไม่" — ต้อง forward-test (PWA-19), ตั้ง
kill-condition (ถ้า d_s=4 ทั้งสองเส้นทำนายต่างกัน = คนละ object). NOT pursued
this session.

**Provenance note (กัน mis-citation).** FIND-GA02 closed triangle = ε₀·F·e =
2n(K*)²/(n−1), lock ด้วย n และ (n−1)=7. **15 ไม่อยู่ในนั้น.** ห้ามอ้าง NotebookLM
φ/e/π→15 เป็น corpus.

---

## Scars ที่ควร remember ตลอด

1. **ZC32 scar (PWA-1):** ไม่อ่าน adjacent ZC papers ก่อน → สร้าง machinery ซ้ำ
2. **ZC33 scar (PWA-2):** ไม่อ่าน Part B/C ก่อน → สร้าง τ_i ทั้งที่ T_avg + Jaynes มีอยู่แล้ว
3. **ZC46 scar (PWA-PM-01):** ใช้ formula n_m=2^d_s-d_s แทน n_m=2d_s-1 ใน LEM-Z302
4. **ZC45/MB scar:** ไม่รู้ว่า Foundational Trilogy อยู่ใน Part B มาตั้งแต่ v17.0
5. **ZC46 scar (P1):** Key Identity เพียงอย่างเดียว ≠ uniqueness — ต้องใช้ FormStructure ด้วย
6. **ZC81 scar (PWA-DOWNSTREAM):** การ audit เริ่มที่ paper ที่ *แสดงอาการ* (ZC81 ค่าขัด) ไม่ใช่ paper ที่ *เป็นต้นเหตุ* (ZC67/68/69 ที่นิยาม ε floor lattice) → เสนอแก้ผิด 3 รอบติด (จะแก้ 81, แล้วจะแก้ 70/71 เกือบทำลายของถูก) กว่าจะเจอว่าผู้ร้ายคือ COR-ZC81-02 ที่ conflate ε_SC↔ε_univ. ต้องรอ Ougit สั่งให้ขึ้นไปดู 68/69. (Protocol เต็ม: ดู PWA-DOWNSTREAM ด้านบน.)
7. **C3 product-trap (PM-ZC104-02 pattern, registration withheld):** session เกือบลงทะเบียน H_a·H_b ≈ d_s (0.116%) เป็น companion identity. end→origin audit ละลายมันทิ้ง: ถ้า K3 sum exact แล้ว H_a·H_b = d_s − (δH/2)² เชิงพีชคณิต — เป็น *เงาของ K3 ลบครึ่ง-split กำลังสอง* ไม่ใช่โครงสร้างใหม่ (numerical: (sum)²−4(product) ให้ δH=0.1209 vs measured 0.1208). **จงใจไม่ออก ID ใหม่** เพราะเป็น algebraic-identity trap ที่รู้จักแล้ว (PM-ZC104-02). บทเรียน: near-hit ที่ derive ได้จาก identity ที่มีอยู่แล้วไม่ใช่ของใหม่ — ตรวจว่ามันเป็น *เงา* ของอะไรก่อนลงทะเบียน. (สิ่งที่ *เป็น* ของใหม่จริงคือ split δH=0.1208 = event asymmetry, ยัง underived — แยกไปก้อน Index-harvest.)
8. **GIFT-03 "Clifford-only" over-reach (E4, GPT-caught):** สรุปว่า 21 เป็นเอกสิทธิ์ของ Clifford จากการ fail โดเมนเดียว (ℤ₁₅-totient). นี่คือ single-domain over-generalization — species เดียวกับ "n_m locks the wall." แก้เป็น named boundary: *"21 irreducible within current ℤ₁₅-Totient program, presently Clifford-native."* บทเรียน: การไม่พบ home ในโดเมนเดียว ≠ exclusive ของอีกโดเมน; rep theory/lattice/group-extension ยังไม่ถูกทดสอบ. outsider rigid-frame (GPT) จับ over-reach ที่ flow มองข้าม.
9. **15-triangle weld-species (3 external sources):** Copilot image (Dhamma=15), NotebookLM φ/e/π→15, Samsara-Barami-Dhamma triangle — ทั้งหมดปิดที่ digit 15 โดยไม่มี corpus triangle รองรับ. corpus Closed Triangle จริง (FIND-GA02, §18.2) คือ ε₀·F·e=2n(K*)²/(n−1), lock ด้วย n,(n−1)=7 — **15 ไม่อยู่ในนั้น.** "value-match weld": ยืมโครงสร้างจริง host เลข-พ้อง (kin to 6=2d_s, φ(15)-mask). guard: หลายสามเหลี่ยมหลายชั้น — ห้าม fuse ที่ digit; real three-face convergence (ZC128.3) ทุกหน้า derive *quantity เดียวกัน*จริง, bar ที่ 15-triangle ไม่ผ่าน.
10. **Probe-malformed, fired twice (PWA-24, ZC141/ZC142):** (ก) full local dephasing ทำลาย coherence ทั้งหมด → negativity 0 ทุก state, certify อะไรไม่ได้ (PM-ZC141-01); (ข) "marginal-preserving" generators จาก first-order tangent ให้ constraint set ว่าง แล้วอ่านความว่างเป็น null result — แต่ tangent generators ไม่ได้ preserve marginals จริง (PM-ZC142-01). บทเรียน: zero ที่สะอาดจากเครื่องมือที่พังไม่ใช่หลักฐานของการไม่มี. ตรวจ *probe* ก่อน *result* — โดยเฉพาะผลลบ. (PM-O4-01 species ฝั่ง marginal-shift.)
11. **Substitution-tautology (PWA-22 kin, ZC144):** เซต kinematic √(1−v²) เท่ากับ gravitational 1/√(C/α) ด้วยมือ แล้ว "แก้สมการ" ได้ C/α=cosh²t — เป็น hand-set equality ที่ derive อะไรไม่ได้ (PM-ZC144-01). การเอาสองรูปมาเท่ากันด้วยมือแล้วแก้กลับ ไม่ใช่ derivation; three-faces unification ของ ZC144 *ไม่ได้* วางอยู่บนมัน. บทเรียน: identity ที่ตั้งเองแล้วแก้กลับคือ tautology — ตรวจว่ามี independent mechanism ก่อนนับเป็นผล.
12. **Over-strong obstruction (PM-ZC155-01, ZC155):** operator track พยายาม prove ว่า "marginal-preserving generative complexification เพิ่ม negativity ไม่ได้" — แรงกว่าที่ machine โชว์ witness ได้ (operator ที่เพิ่ม Neg จริง marginal shift 0.37 ไม่ preserving); ถอยกลับเป็น rank dichotomy (FIND-ZC155-01) ที่ไม่ต้องการ refinement นั้น. claim ที่แรงกว่าคือ NOT-ZC141-01's open question พอดี ปล่อยไว้ไม่ claim. บทเรียน: ก่อน assert obstruction จง exhibit witness ของ class ที่ obstruction ครอบ; สร้าง witness สะอาดไม่ได้ = obstruction แรงเกิน ต้อง narrow เหลือที่ verified. (family: ZC141 dephasing over-strong-instrument.)
### PWA-27 — Wrapper-is-source: an anchor-passing reconstruction is not the instrument

**Born:** PM-ZC173-02 (ZC173 session, July 2026).

A measurement protocol reconstructed from published papers alone **passed
every declared anchor** — spectral gap λ₂ to 0.1–4%, coupling K to 3–11%, the
invariant product τ·K·λ₂ to ≤15% per point — and still produced a different
dynamical regime: drift slope −0.37 against the canonical −0.31…−0.16, and an
*inverted* N-trend of τ_sync. Root cause: anchors pin a handful of moments; a
protocol is a whole trajectory. The papers' phrase "canonical V21.3 dynamics"
meant the canonical **laws** running inside a reduced wrapper (no spatial-bias
init, no Ψ/metric layer) — a distinction no anchor could see.

**กฎ:** เมื่อจะต่อ arc การวัด ให้ถือว่า **ไฟล์ probe/wrapper ตัวจริงคือ
instrument of record** — กู้มาก่อนอ่าน verdict ใด ๆ (PWA-4 บังคับกับ *code*
ไม่ใช่แค่ .tex). ถ้ากู้ไม่ได้จริง ๆ verdict ที่ได้จาก reconstruction ต้องติดป้าย
**conditional** และต้องรันซ้ำเมื่อ source โผล่ — ซึ่งเป็นสิ่งที่ช่วยเซสชัน ZC173
ไว้ได้จริง.

**Cross-ref:** Bug Register PM-ZC173-02; ZC173 §Pre-Work Audit Record.

---

### PWA-28 — Expectation-embedded-in-design: pre-commit the assumption behind the "cleanest cell", not just the test

**Born:** PM-ZC174-01 (ZC174 session, July 2026). Sibling of PWA-26.

PWA-26 จับ expectation ที่รั่วเข้าฝั่ง **คำตอบ** ของ pre-commit; ตัวนี้จับที่รั่วเข้า
ฝั่ง **การออกแบบ** — เลือก cell/gain/grid ไหนว่า "สะอาดที่สุด" สำหรับตัดสิน.
ZC174's T4 เลือก gain 32 เพราะเชื่อว่า "กราฟรบกวนน้อยสุด → ใกล้ mean-field
b = 1 ที่สุด". ข้อมูลกลับด้าน: b ใกล้ 1 ที่สุดที่ gain 8 (0.889) และไกลที่สุดที่
gain 32 (1.446). Gate ที่เป็นตัวเลขยังทำงานถูกต้อง verdict จึงไม่ปนเปื้อน — แต่
รอดเพราะบังเอิญวัด gain ladder ทั้งชุดอยู่แล้ว.

**กฎ:** pre-commit ใดที่ต้องเลือก configuration "สะอาดที่สุด" ต้อง (i) เขียน
สมมติฐานทางฟิสิกส์ที่อยู่เบื้องหลังการเลือกออกมาเป็นข้อความ และ (ii) บังคับให้
probe รายงานปริมาณที่ **ทดสอบสมมติฐานนั้นเอง** ข้ามทั้ง grid — เพื่อให้
expectation ที่กลับด้านกลายเป็น *ข้อมูล* แทนที่จะเป็น bias เงียบ ๆ.

**Cross-ref:** Bug Register PM-ZC174-01; PWA-26 (guard-bias).

---

### PWA-29 — Absence-of-evidence verdicts are claims about the search, not about the corpus

**Born:** PM-SIGMA-HUNT-01 (σ_Ω pedigree session, July 2026).

ระหว่างล่าที่มาของ σ_Ω ผ่านเอกสาร 15 ฉบับ มีการออก verdict สามครั้ง **ผิดสอง**:
(i) "orphan — ไม่มีเอกสารต้นทาง" ล้มเมื่อ CRF_21_Final_v2 โผล่มาพร้อมคู่ตัวเลข;
(ii) "citation เพี้ยนชื่อแต่ชี้ตระกูลถูก" ล้มเมื่อ **CRF_21_Gaps_ab** ตัวจริงโผล่มา
พร้อมชื่อไฟล์ตรงเป๊ะและสมการ K_c = (2/π)σ_Ω ใน §3.1; (iii) บัญชีที่รอด —
category transplant — เห็นได้หลังการอ่าน IDV เต็มฉบับที่ถูกบังคับโดย PM-ZC176-01.

**กฎ:** คำตัดสินรูปแบบ "สิ่งนี้ไม่มีต้นทาง / ไม่มีอยู่ / ไม่เคยถูกเขียน" ต้อง
ติดป้าย **ขอบเขตการค้นหา** เสมอ (ค้นอะไรไปแล้วบ้าง กี่ฉบับ ด้วยคำค้นอะไร) และ
ตั้ง tier เป็น **OBS-with-scope** ไม่ใช่คำตัดสินเปล่า. ยิ่ง corpus ใหญ่ ยิ่งต้อง
ระบุขอบเขต — เพราะ absence เป็นคุณสมบัติของการค้น ไม่ใช่ของ corpus.

**หมายเหตุเชิงบวก:** spiral discipline ทำงานถูกต้อง — การกลับมาที่วัตถุเดิมจาก
กำแพงใหม่ทุกครั้งล้ม verdict เดิมได้ทุกครั้ง. ที่ต้องแก้คือ *การตั้ง tier ของ
verdict ระหว่างทาง* ไม่ใช่กระบวนการ.

**Cross-ref:** Bug Register PM-SIGMA-HUNT-01, BUG-SIGMA-OMEGA-PEDIGREE.

---

### PWA-30 — Seed-family contamination: condition on the draw, or scale the seeds

**Born:** PM-ZC175-01 (ZC175 session, July 2026).

Seed ชุดเดิม {12345, 999, 777} ถูกใช้ซ้ำในทุก probe และทุกเปเปอร์ตั้งแต่ ZC168
ทำให้ค่า initial draw r₀ เป็น **ตัวเดียวกัน** ข้ามทุกระบบและทุกเปเปอร์ และเพราะ
var(ln r₀) **ไม่หดตาม N** ทุก N-trend ที่ใช้ seed น้อยจึงพก fingerprint ขนาด
O(1) ร่วมกัน — reproduce ทั้ง dip ที่ N = 1600 และ jump ที่ N = 3200 และ b-fit
ที่เด้งไปมาของ ZC174 ได้ตรงเครื่องหมาย. Audit (ประกาศเกณฑ์ก่อนคำนวณ):
corr(t₀.₂·K, −2 ln r₀) = 0.967 / 0.938 / 0.936 ในสามระบบอิสระ.

**กฎ:** เมื่อเป้าหมายการวัดขึ้นกับ initial-condition draw ที่ **ความแปรปรวนไม่หด
ตามตัวแปรที่สแกน** ต้องเลือกอย่างใดอย่างหนึ่ง: (i) **condition** บน draw นั้นตรง ๆ
(บันทึกค่าต่อ run แล้ว regress), หรือ (ii) **scale จำนวน seed** ให้พอกับ resolution
ที่ต้องการ. และ **ห้ามใช้ seed ชุดเล็กชุดเดิมซ้ำข้าม N-scan ทั้ง arc** — ไม่มี probe
ไหนผิดเดี่ยว ๆ แต่ทั้งตระกูลผิดพร้อมกัน.

**สถานะ:** รับเป็น protocol ในเปเปอร์แล้ว (DEF-ZC175-01, ZC175) สำหรับ
phase-face timing probe ทุกตัว.

**Cross-ref:** Bug Register PM-ZC175-01; ZC175 §Pre-Work Audit Record.

---

---

13. **Guard-bias (PM-ZC155-02, ZC155):** k=d_s vertex ถูก pre-commit ว่าน่าจะเป็น value-match weld ตาม scar-#9 caution; machine โชว์ identity จริง (fidelity 1). pre-commit ที่เอนไป "expect weld" bias พอ ๆ กับ "expect pattern". scar #9 คือ caution เรื่อง *วิธีทดสอบ* ไม่ใช่ prior บน *ผลลัพธ์*. บทเรียน: pre-commit การทดสอบ (fidelity/basis) ไม่ใช่คำตอบ. (= PWA-26.)
14. **Double stale-gap, PWA-4 double-catch (ZC152/ZC155 flow, July 2026):** สอง gap-status ที่ค้างใน working memory ถูกจับในเซสชันเดียวโดยเปิด Index ใน source ก่อน finalize — GAP-ZC131-01 (Closed(P) by ZC132, PM-ZC152-02) และ GAP-ZC100-01 (CLOSED by ZC101, PM-GAP100-STALE-01). บทเรียน: gap-status decay เร็วที่สุดใน memory; Index Master Open Gaps Registry เป็น authority เดียว — อ่านก่อน claim advance/close/open gap ใด ๆ. (cross-ref Bug Register PM-ZC152-02, PM-GAP100-STALE-01.)
15. **Anchor-passing wrong instrument (PM-ZC173-02, ZC173):** reconstruction
    ผ่าน anchor ครบทุกตัวแต่เป็นคนละ regime; wrapper file คือ source. (= PWA-27.)
16. **Expectation-embedded-in-design (PM-ZC174-01, ZC174):** การเลือก "cell
    สะอาดที่สุด" พก physical assumption ที่ข้อมูลกลับด้าน; ให้รายงาน assumption
    เป็นปริมาณ. (= PWA-28.)
17. **Absence-verdict without scope (PM-SIGMA-HUNT-01, σ_Ω hunt):** verdict
    "ไม่มีต้นทาง" ถูกล้มสองครั้งด้วยเอกสารที่โผล่มาทีหลัง; absence เป็นคุณสมบัติ
    ของการค้น ต้องติดป้ายขอบเขต. (= PWA-29.)
18. **Seed-family fingerprint (PM-ZC175-01, ZC175):** seed ชุดเดิมทั้ง arc ทำให้
    ln r₀ เป็น draw ร่วม; var ไม่หดตาม N; N-trend ทุกอันพก O(1) fingerprint.
    (= PWA-30, DEF-ZC175-01.)
19. **Reader's shortcut = writer's tilde (PM-ZC176-01, ZC176):** สรุปเนื้อหา
    เอกสารจากประโยคเดียวโดยไม่อ่านครบ เป็น species เดียวกับการเขียน tilde แล้ว
    ปิดด้วยประโยคที่ฟังดูเหมือนใบเสร็จ; PWA-4 ผูกกับ *ผู้อ่าน* ด้วย.
20. **Template drift across siblings (PM-FORM-ZC173176-01, assembly):**
    FORM-2LAYER ที่เทียบกับเปเปอร์ล่าสุดแทนที่จะเทียบกับ model มาตรฐานสูงสุด
    ทำให้สืบทอด template ที่ตัดทอน (ไม่มี Pre-Work Audit Record / Numerical
    Recap) ข้ามสี่ฉบับ. **เทียบกับตัวที่ดีที่สุด ไม่ใช่ตัวที่ใหม่ที่สุด.**

---

### GIFT-TOTIENT-ADD-01 (OBS, RE-SCOPED per ZC154 provenance) — the totient-additive coincidence is the established d_s-selection signature, not un-bridged novelty

**Original draft (ZC154 session):** varphi(15)=8=3+5=2^{d_s} was drafted as a
gauge-unique triple coincidence with (p-1)(q-1)=p+q having the sole integer
solution (3,5), presented as an un-bridged novelty.

**Re-scope (author-supplied provenance, verified in Part C):** the identity is
the **established d_s-selection signature** — lineage ZC35 (observation) -> ZC43
(uniqueness proof) -> ZC49 (totient naming) -> ZC102 (signature) -> ZC114
(anatomy); Part C carries varphi(15)=8=n, R=15/8, and the S_ind
massless-ground-state subsection verbatim. The GIFT is therefore RE-SCOPED to
its one genuinely new member: **ZC139's cross-face bond count joins the
selection-signature family (OBS-ZC154-01)**, with the identifiability
discriminator committed (FIND-ZC154-02). The near-claim of novelty is scarred as
PM-ZC154-02 (rediscovery, caught before publication). Held under over-weld ban;
not pursued to DER. Discriminator: the grep-normal-forms rule above (added
ZC155).

---

### PWA-25 — Autocorrelation cuts both ways: a finite correlated sampling window distorts ensemble estimators in BOTH directions

**Origin.** The ZC151/ZC152 ensemble-level work (July 2026), where a finite,
autocorrelated sampling window produced *opposite* artifacts in two consecutive
papers. In ZC151 the correlated window **understated** errors — sweep-level
standard errors were too small because samples across ~10 steps were not
independent (PM-ZC151-01); the fix was seed-level errors. In ZC152 the *same*
correlation **manufactured** apparent structure — pairing raw sample count
without pairing *effective* sample count gave the engine's rho-bar far fewer
independent samples than the null, producing a spurious 40-sigma ensemble
deformation, including a false ensemble-level negativity of 0.122
(PM-ZC152-01). Caught by a pre-committed coupling-off panel (identical signal
with the coupling gone -> kinematic, not selective) and a pre-committed
window-scaling panel (dNeg decayed to exact null, x6000).

**Rule.** For any ensemble-level object built from a dynamical run (rho-bar and
its invariants): (i) use seed-level errors, never sweep-level; (ii) equalise
*effective* sample count against the null, not raw count; (iii) confirm the
signal is stable under window-scaling before reading it as structure. The two
scars are one species seen from two faces: correlation can hide error or invent
signal, and the same discipline catches both.

**Tell.** "The ensemble shows structure at short window" / "the standard error
is surprisingly small" — RED FLAG to check effective sample count and window
stability before believing either. (Kin to PWA-14 verify-the-quantity, PWA-24
probe-malformed; scars #10/#12 below.)

**Status.** Candidate. Fired on both faces in one flow (ZC151 understate,
ZC152 create) — a strong sign of a real pattern.

---

### PWA-26 — Guard-bias: the discipline that guards against one error can seed its mirror; pre-commit the TEST, not the expected ANSWER

**Origin.** ZC155 (July 2026). The k=d_s vertex coincidence — the counting-history
state at k=3 versus ZC152's rank-3 calibration reference — was pre-committed as a
*likely value-match weld* under scar-#9 caution ("expect a numerological
coincidence, not a structural identity"). The machine showed a genuine identity:
fidelity 1, shared diagonal cell structure, a real geometric vertex of the
counting manifold (PM-ZC155-02). The scar-#9 caution, meant to guard against
over-welding, had itself become a prior on the outcome — leaning the reading
toward "weld" as strongly as an unguarded session might lean toward "pattern."

**Rule.** A guard is a caution about *how to test* (scar #9: verify off-gauge,
check the basis, not just invariant values), NOT a prior on the *result*.
Pre-commit the discriminator (here: fidelity and basis structure, not equal
invariant values — which are class-forced and prove nothing), then read the
answer forward off the test. A pre-commit that names the expected outcome
("this will be a weld") biases as much as one that names the hoped-for outcome
("this will be a pattern").

**Tell.** A pre-commit sentence that predicts the *verdict* ("I expect this is
just a coincidence" / "this is probably the real thing") rather than fixing the
*measurement* — RED FLAG. Rewrite it as the test to run and the threshold that
decides, with the verdict left open. (Mirror of scar #9's own discipline; kin to
PWA-19 forward-not-inversion.)

**Status.** Candidate. First instance ZC155; promotable on a second.

---

### PWA discriminator (added ZC155) — grep normal forms of gauge constants before ANY novelty claim touching T-canonical constants

**Rule.** Before drafting any object as *new* that involves a T-canonical gauge
constant (varphi(15), 15/8, (p-1)(q-1), d_s+n_m, 2^d_s, and their arithmetic
kin), grep the corpus for the normal form first. The selection-signature family
(ZC35 observation -> ZC43 uniqueness -> ZC49 totient naming -> ZC102 signature
-> ZC114 anatomy) has owned varphi(15)=8=(d_s-1)(n_m-1)=d_s+n_m for a hundred
papers; a "new" coincidence touching 8 at the gauge is almost always a member of
that family entering blind. (Origin: PM-ZC154-02 rediscovery; inverts PWA-22
spiral-not-circle — the spiral is progress only if you *recognise* you have
returned. Cross-ref GIFT-TOTIENT-ADD-01 re-scope below.)

---

*Generated: May 2026 | Last extended: July 2026 (**v3.1 — the ZC152/153/155 second-domain flow**: +PWA-25 [autocorrelation cuts both ways — PM-ZC151-01 understate + PM-ZC152-01 create, one species two faces], +PWA-26 [guard-bias: pre-commit the test not the answer — PM-ZC155-02], +grep-normal-forms discriminator [PM-ZC154-02 lesson, inverts PWA-22], +scars #12 over-strong-obstruction / #13 guard-bias / #14 double-stale-gap PWA-4-catch, +GIFT-TOTIENT-ADD-01 re-scoped to the established selection-signature family; pairs with Bug Register v2.21 and Index at Part Q. Prior: **v3 — the ZC141–145 arc + scope-correction session**: +PWA-23 falsifying-by-the-unstable [the d_s-attractor mirror of scar #9; a lesson carried in practice but never before committed to this file], +PWA-24 probe-malformed [fired twice, ZC141 full-dephasing-certifies-nothing PM-ZC141-01 + ZC142 empty-set-as-null PM-ZC142-01], +PWA-OBS-GOV-01 destroy/generate split at governance level [relocated from Bug Register v2.18 to its declared home here], +PWA-STYLE-01 [PM-STYLE-ZC141/142 v1 compliance scars], +scars #10 probe-malformed / #11 substitution-tautology PM-ZC144-01; pairs with Index v17.24 and Bug Register v2.19. Prior: NSTAR relabel self-audit — **GIFT-NSTAR-01 RETRACTED** (PM-NSTAR-02): the "node-count co-occurs in vote/renewal + bistability" gift was an artifact of our own v2.15 relabel merging two distinct objects (L4341 renewal node-count vs L503 ZC123 bistability threshold) under one symbol — self-induced value-match weld, scar #9 species; fixed three-way: \Nstar / N^*_node / N^*_bist; DUAL-SPIRAL stays armed); prior: BUG-NSTAR-COLLISION cleanup session — BUG-NSTAR resolved by relabel, register-internal mislabel corrected (entry called the node-count an "event count," scar PM-NSTAR-01); prior: GIFT-03 DER-attempt session — GIFT-BUGFIX-05 (bi-domain split 72={15,36}_ℤ₁₅⊕{21}_Clifford; doubled-triangle 72=2·T_8; named boundary "21 Clifford-native within current ℤ₁₅-Totient program" per GPT outsider-audit; DUAL-CLOSE/SPIRAL kill-conditions pre-committed; sharpest lead = bi-domain→possible conjugate-faces/dual-ontology, held OBS under over-weld ban) + scars #8 (Clifford-only E4 over-reach) #9 (15-triangle weld-species: Copilot image / NotebookLM φ-e-π / Dhamma-15; FIND-GA02 real triangle is ε₀·F·e, 15 absent); prior: staging-doc reconciliation — (a) PWA-DOWNSTREAM protocol + ZC81 scar #6 from PWA_DRAFT_downstream_failure_pattern.md; (b) C3-grounding partial merge: GIFT-C3-01 (K33 cross-gauge), NotebookLM filtering record, C3 product-trap scar #7 — from CRF_C3_Grounding_Result_v1.md, with (C3a) status + δH gap deferred to Index-harvest; and Strange Gifts bug-fix session — GIFT-BUGFIX-01..04 from BUG-LEM46-PROOF / BUG-PARTC-HG03 repairs, Part G / Part C; prior: PWA-22 spiral-not-circle; PWA-20/21; PWA-19; PWA-16/17/18 + PWA-TC-04)*
*Cross-reference: HANDOFF_NOTE_v17_18_PartN.md, CRF_Complete_Index_v17_21, CRF_Complete_v17_19_Part_O, CRF_Bug_Register_v2_16*


---

### PWA-31 — A locked instrument is only as good as the sanity check that precedes the lock

PWA-19 requires probe parameters to be fixed before data is read. It does not,
by itself, guarantee that the instrument can register anything at all.
**ZC182 camera A** locked an affinity kernel, walk lengths, and start count
for a spectral-dimension measurement — then ran it on a graph that turned out
to be near-complete, where random walks mix in under four steps and the
return-probability slope does not exist. The camera returned ≈0 at every
sweep across all seeds. The discipline held (nothing was tuned afterward; the
camera was reported saturated and retired; the replacement was labelled
POST-HOC), but a locked parameter set protected a measurement that was never
possible.

**Rule.** Before locking an instrument, run the cheapest *feasibility* check
its output depends on — connectivity/sparsity for graph statistics, dynamic
range for ratios, non-degeneracy for slopes, expected counts for hazards —
and record the check in the pre-commit alongside the parameters. A
feasibility check is not a peek at the result: it asks whether the
instrument's output can vary, not which way it will point.

**Corollary (recorded).** When a locked camera saturates, the honest move is
to report the saturation as an instrument fact, retire the camera in that
form, and label any replacement as post-hoc — never to re-tune the locked
parameters until something appears.

---

### PWA-32 — Separate the author's claim from the formaliser's assumption, and gate them apart

When an intuition is turned into pre-committed tests, the person doing the
formalising almost always adds structure the intuition did not contain.
**ZC181**: the author's claim was spatial and functional ("different jobs,
not replacements"; "not everything can feed back"). The formaliser added a
*temporal* clause — that the two channels alternate in time — with a
mechanism for it. The measurement killed the addition (corr(Δw, fires) =
+0.31 to +0.52: the channels co-move) while confirming both limbs that
carried the author's actual claim.

**Rule.** Write each limb of a pre-commit with an explicit attribution line:
*claimed* (the author's words, quoted) versus *assumed* (the formaliser's
addition). Gate them separately, so a kill lands on the assumption without
taking the claim with it — and so that a confirmation cannot silently
promote the formaliser's structure as if the author had proposed it.

**Why this matters beyond bookkeeping.** An intuition that survives with its
added clause killed is *stronger* evidence than one confirmed wholesale: the
kill shows the gates had teeth, and the survivors were not carried by the
formaliser's framing.

---

### PWA-33 — A tracking test assumes the scan cells are exchangeable; at an attractor's own address they are not

**ZC177** asked whether f₁₂(fire) tracks d_s/2 across embedding dims
{6, 8, 10, 12}. The KILL was correct for the question asked. But dim 8 is not
one cell among four: n = 2^{d_s} makes it the blade space of the target
geometry, and the run's own table shows d_s reaching 3 there and only there.
The structurally well-posed question was therefore never *tracking* (does A
follow B across cells?) but **fixed-point coincidence** (is there exactly one
cell where B walks up to A?).

**Rule.** Before writing a scan-based tracking gate, ask whether any cell of
the scan is the framework's own attractor address. If one is, the cells are
not exchangeable: a flat measurement across them is not evidence against a
relation that only *holds* at the attractor — it may be the relation's
signature. State which reading the gate is testing, and if both are live,
gate both.

**Related and distinct from PWA-23** (falsifying-by-the-unstable): PWA-23
forbids demoting a structural theorem using dynamically unproducible
parameter values. PWA-33 is the milder, more common case — the scan is
legitimate, but the *question form* imported an exchangeability assumption
the geometry does not grant.

---

### Scar #15 — the mean of a nonlinear function is not the function of the mean (recurring, now twice)

Recorded because it has now produced a load-bearing number **twice** in this
corpus, four months apart, in different arcs.

*First instance (March 2026, field level):* the bracket identity sat at a
2.75% gap until marginal means were replaced with per-quartile joint
averages; the gap fell to 0.67% and the identity closed.

*Second instance (found July 2026, event level):* `#21 Full`'s
F_implied = 0.593 — adopted downstream as HN-03's evidence — was built by
substituting mean H_before (1.764) and mean mass (1.619) into a nonlinear
bracket. ZC178's same-log test shows the per-event identity is **exact by
construction** (ratio ≡ 1.0000), so 0.593 could never have been an
event-level fact.

**Discriminator (cheap, run it before quoting any implied quantity).** Ask:
*was this number measured per event, or assembled from population averages?*
If assembled, it has **no R-layer** and must not be used to support a
statement about events. Quantities of the second kind are legitimate as
population diagnostics and illegitimate as event-level evidence; the corpus
now has two cases where the confusion cost months.

---

### Scar #16 — "not the latest, not the loudest: the shared ancestor" (third instance of the value-match weld)

PM-ZC138-01 (the first), ZC159's demoted "fifteen at the pseudoscalar" (the
second), and now **BUG-F12-DS2-LABEL** (the third): a relation is written as
an identity because two quantities agree **at the gauge point**, and later
documents inherit the identity as a mechanism that generates numbers.

The three cases share one diagnostic and one remedy.

*Diagnostic:* whenever an equality holds at d_s = 3 (or n = 8, or the
T-canonical values generally), test it at a value the framework can
dynamically produce *or* on an axis the claim actually lives on — and if the
two sides have different lineages, say so in the same sentence that states
the equality.

*Remedy (now standard):* record the **shared ancestor**, not the equality.
For f₁₂: the ancestor is the sub-threshold uniform-phase value ½, and
"d_s/2" is a coincidence of the gauge point. For the fifteen: w_{d_s} =
d_s(2^{d_s} − d_s) = d_s·n_m holds family-wide. For β: the ancestor is
ln(n)/D₀, and "d_s/(2 ln 2)" is what it looks like when n = 2^{d_s}.

**Standing rule.** Three instances make this a pattern, not an accident. Any
new equality between corpus quantities is written **with its lineage note
attached** at first appearance, or it is not written.

---

## v3.4 update — the ZC183–186 arc (July 2026, session close)

Append-only. v3.3 preserved verbatim above. Four new PWA entries and two new
scars, all paid for in this session; version number PROPOSED, awaiting author
ratification.

**PWA-34 (open the rule, not the example).** A standalone paper's shape is
governed by FORM-2LAYER in the Manifest, which mandates a two-layer check —
(1) section ORDER, (2) internal format of the canonical sections — against
**opened source rules**, not a model paper. ZC183 v1 was drafted by copying the
predecessor's shape without opening the rule; it passed layer (2) for the three
named-format sections and failed layer (1) wholesale (no Background, Discovery
Origin promoted to a top-level section, no Pre-Work Audit Record, physmeaning on
half the result boxes, provenance split from genealogy). Rebuilt structure-only.
The rule includes the shape of **every** canonical section, and the internal
format of sections **beyond** the three with named formats — Genealogy Map has
its own template (Branch A/B/C + Convergence, model ZC181), and it is a
**numbered** section placed *after* Numerical Recap, not a keybox under
Provenance*. Scars PM-ZC183-03 (rule-not-opened), PM-ZC184-05 (genealogy
mis-placed and mis-formatted until an image was sent twice).

**PWA-35 (check the .toc, not just the compile).** A zero-error /
zero-overfull compile does **not** guarantee that a canonical section appears in
the table of contents: a `\section*` (starred) or a section demoted to a keybox
compiles clean while vanishing from the .toc. The final structural gate for any
standalone paper is a grep of the generated `.toc` for every canonical section
name, run **after** the clean compile — the same species as UPG-32 (compile
success does not guarantee contrast). Origin: the Genealogy Map of ZC183/184 was
present in content but absent from the .toc for two rounds.

**Scar #17 — a failed derivation is data about the assumption, not a target to
tune.** When a causes-first derivation KILLs, the failure names which assumption
is false. ZC186's tail-toll derivation killed at 0.43 under the von Mises
manifold; the correct move (taken) was to test the assumption directly (measure
f(r), compare to von Mises) — which revealed the engine sits off-manifold,
sharper than Ott–Antonsen, and turned a dead proof into OBS-ZC186-02. The
forbidden move would have been to adjust the prediction until it matched. Rule:
on a KILL, test the assumption; never tune the answer toward the measured value.

**Scar #18 — read a constant by provenance, not by appearance.** A constant
appearing as a fixed value in a downstream tool (d_s = 3 in TLS v3) was misread
as a fed-in parameter, when its lineage runs pre-ZC (GeomLock / NodeLifecycle v3
/ Isotropic8D) → ZC123/V20.6 → cross-domain lock. The silence of a crystallised
constant across many tools is the signature of closure, not of missing evidence.
Inheritance of a closed result is correct; re-deriving a closed result each run
is the actual defect. Sibling of PWA-17 (a number is only as alive as its last
rerun): that reads a number off a table without rerunning; this reads a number
off a file without tracing. Scar PM-ZC183-01 / PM-ZC186 lineage note; the
Manifest v2.3 DRAFT §1-A and Reference-Policy item 5 are the standing repair.

**One methodological gift recorded (not a scar).** Derivation separates LAW from
ENGINE-SPECIFIC. Three attempts in ZC186: the reader coefficient derived whole
(law = engine, a Dirichlet mean); the tail toll split (temporal y-law general
and survives, f→r map particular and fails); a(N,g) stayed R1 throughout. A
clean derivation-failure is an R0/R1 separator — it hands over, sorted and
named, exactly the part that belongs to the engine. This is the sharpest form of
"an observation owes a debt to the axioms": the debt is paid at R0 where the
observation is R0, and where it is not, the honest outcome is to find the seam
and name the R1 part.


---

## v3.5 update — the ZC187–190 arc and the Part T/U assembly (July 2026)

Append-only. v3.4 preserved verbatim above. PROPOSED, awaiting ratification.

### PWA-36 — the verdict is on the frame, not the phenomenon

A killed hypothesis or prediction has been killed **within a frame**. Before
recording it as dead, ask whether the frame itself was the error. Distinguish
three outcomes explicitly and record which:

(a) the **observation** is wrong; (b) the **mechanism** is wrong but the
observation stands; (c) the **frame** is wrong and both survive re-reading.

*Demonstrated four times in the ZC186–190 arc, and in none of the four did the
observation die:*

| killed | what actually died | what survived |
|---|---|---|
| "firing trims the tail" (ZC186) | the mechanism | the observation — real, and leptokurtic |
| linear scale-mixture (ZC187 Q3) | the frame (near-sync linearisation) | the phenomenon → led to wrapped Cauchy |
| saturating form (ZC189) | the frame (short lever) | the growth — genuinely logarithmic |
| "engine is off-manifold" (ZC186→187) | the **reference**, not the engine | every measured value |

### PWA-37 — push the theory through your own estimator before blaming the system

Any residual defined against an idealised reference (infinite-N, deterministic,
continuum) carries an instrument component until a null shows otherwise. Build
the control by sampling the pure theory at the same finite size and running it
through **byte-for-byte the same measuring pipeline**, then compare. The answer
differs per residual and must be tested per residual: in ZC188 the same move
returned "real engine content" for one residual (null explains 10%) and
"two-thirds instrument" for another (null tracks it at corr 0.998). "It is a
measurement artefact" is a hypothesis, never a blanket move.

### PWA-38 — an exponent under two decades is not a measurement

A power-law exponent or scaling coefficient fitted over less than roughly two
decades of the independent variable is not a measurement of that exponent,
**however small its error bar** — the bar reports scatter about an assumed form,
not the form's validity. Extend the lever arm until the fitted value stops
moving. *Cost of learning this:* an invariant measured 0.715 ± 0.009,
reproducible across three couplings to 2.4%, sat 2.04% from I_eff and 2.8% from
2/e, and collapsed to the derived 1.000 when the range was extended sixteenfold
(PM-ZC189-03). The over-weld ban (now DEF-RN07) is what kept it out of the
corpus.

### PWA-39 — before reading a trend, swap the seed family

Hold N fixed and re-run with a different seed offset. A trend that moves with
the seeds is a fingerprint, not physics. Eight seeds per cell is a floor, not a
ceiling, when the signal is of order 0.01. *Cost:* two candidate frames were
each built on seed families surviving at low seed count, in a single probe
(PM-ZC188-01), and a mechanism identified in one family shrank tenfold when
families were averaged (PM-ZC188-02). This is the ZC175 shared-seed fingerprint
recurring one level up — per cell rather than per probe.

### PWA-40 — enumerate what the control removed before proposing a mechanism

When a residual is defined against a control, the control was built by
*stripping* features. Read that list first: the explanation is more often in
what was taken out than in what is left. *Cost:* ZC190's answer — connectivity —
was available from the moment the null was constructed, and was reached only
after a session of harmonic and noise hypotheses (PM-ZC190-01).

### PWA-41 — when compute-bound, ask whether the derivation names a cheaper object

Before optimising an expensive measurement, check whether the derivation itself
points at a quantity that can be obtained directly. *Cost/benefit:* of three
proposed accelerations for the N-lever, one was impermissible (sparsifying the
divergence matrix would change neighbour sets and break the bit-identity
bridge), one gave 1.2× on a single processor, and the third — computing the
graph diameter directly — avoided the dynamics entirely and reached crowd sizes
the engine cannot, in seconds (PM-ZC190-02).

### PWA-42 — open the executor document, not the previous output

When a task has a named executor (Integration Script, Upgrade Protocol,
Template), open it before starting. Imitating a shipped artefact reproduces its
appearance while silently skipping its procedure — the steps that are invisible
in a finished product are exactly the ones that get dropped. *Cost:* Part U's
first assembly skipped the macro-patch upgrade, the PWA-11 set-diff, the
mandatory On-Ramp, the Volume Abstract, and the Gap Ratification Pass
(PM-PARTU-01). Generalisation of PWA-34 (open the rule, not the example) from
rules to **procedures**.

### Scars added at v3.5

- **#19 — the reference-family scar.** "Ott–Antonsen / von Mises" named two
  distinct distribution families as one object, and the difference between them
  was read for a paper as the engine deforming a manifold. A named manifold is
  a provenance claim: check which family it is (PM-ZC187-04).
- **#20 — the definition-feasibility scar.** A measurement definition lost with
  its probe was guessed rather than bounded; the phenomenon is arithmetically
  invisible at the guessed window. Recover a lost definition by asking which
  definitions could have produced the recorded numbers at all, then calibrate on
  one seed family and confirm on a disjoint one (PM-ZC187-01).
- **#21 — the state-versus-history scar.** A derivation linearised about the
  settled state to explain a distribution generated during the approach to it.
  Before reaching for a fixed point's local spectrum, test whether the shape is
  a property of the state (reproduced from any start at that level) or of the
  history (start-dependent) (PM-ZC187-03).
- **#22 — the arithmetic-coincidence scar.** An exact near-match between a
  definition's term and a measured slope was not causal; the test is surgical
  (change the definition, re-measure), not algebraic (PM-ZC189-02).
- **#23 — the procedure-as-pattern scar.** See PWA-42 (PM-PARTU-01).

*PWA Note v3.5 — July 2026. +PWA-36..42, scars #19–#23. The arc's one-line
summary: three of these seven rules exist because the machine mistook a
comparison object, an estimator, or a procedure for the system under study.*


---

# ==== v3.6 APPEND (this arc: ZC194 ratification + ZC195.0/195.1) ====

The block below is PWA-43 as ratified in ZC194 (uploaded verbatim), followed
by PWA-44/45/46 and scars #25–#27, which grew during the ZC195.0/195.1
construction. No entry above this line is modified (No-Loss). PWA-1..42 and
scars #1–#23 stand unaltered; scar #24 arrives with PWA-43 below.

## PWA-43 — Convergence taxonomy: classify before you judge

**Status:** standing rule. Ratified this arc (ZC194).
**Supersedes nothing.** Extends E4 and DEF-RN07 by supplying the category
that was missing between them.

### The defect this rule repairs

Until now a convergence of values had two available dispositions:
**promote** (treat as independent confirmation) or **deflate** (record a
common root, note "fewer witnesses", and move on). Everything that was not
promotable was therefore deflated, and deflation discards the finding
entirely.

This is wrong because it collapses **two different axes** into one:

| axis | question | what a convergence can do |
|---|---|---|
| **evidential** | how many independent domains confirm the claim? | correlated paths add nothing (E4 is correct) |
| **derivational** | does the quantity trace back to the axioms, and how far does the chain reach? | every traced path is an audit record |

CRF's zero-free-parameter property is a **derivational** property. It is
not a claim requiring evidential support; it is a checkable feature of the
derivation graph, and checking it is the Phase-2 audit. A convergence that
is proved to share a root is therefore *not* a weakness on the axis that
matters — it is the expected shape, and each path is one completed audit
entry. Deflating it destroys audit output.

### The rule

When several values converge, **classify before disposing**. Attempt to
exhibit a shared derivation path.

**Type 1 — independent domains, separate objects.**
No shared derivation path; the claims are distinct. Confidence composes.
E4 applies normally; promotion is available.

**Type 2 — independent domains, one object.**
Two or more formalisms that do not share machinery reach the same object.
Record as **cross-formalism robustness**: the object is not an artefact of
any single notation. Do **not** promote the claim the object supports.
This classification is **always provisional** — failure to find a shared
path is not proof that none exists, and the asymmetry must be stated
wherever the type is assigned.

**Type 3 — multiple paths, one root.**
A shared derivation path is exhibited (common factor, shared lemma, or a
traced chain). Do **not** count as independent witnesses (E4 stands). Do
**not** delete. Record as **reach of the root**: the list of structures the
root bears weight in. Reach is a derivational measurement — it says what
would break if the root were altered — and it is audit output, not
evidence.

### Discriminator

Before writing *"one object, fewer witnesses"*, write the second half:
**how many fewer, and how far does the reach extend?** A disposition that
supplies only the first half has classified nothing. If the reach cannot be
stated, the classification is incomplete, not the convergence.

### Reporting requirements for Type 3

A reach record must state, for each path: the terminal object, the chain to
the axioms, whether any joint in that chain is R-layer rather than $R_0$,
and the audit tag (PARAMETER-FREE / MEASURED-MARKED / NEEDS-NULL /
NEEDS-LEVER / NEEDS-RESEED). A reach record that omits the R-layer joints
overstates the chain.

### Relation to existing rules

- **E4** is untouched. Type 3 explicitly forbids counting as independent
  confirmation.
- **DEF-RN07** (over-weld ban) is untouched. Reach records describe traced
  paths; they never assert a link on numerical proximity.
- **PWA-36** is the parallel case one level down: a killed hypothesis may
  have died in a frame rather than as a phenomenon. Here: a deflated
  convergence may have been deflated only *as evidence*, while remaining
  intact as reach.

### Retroactive scope

Convergences deflated under the previous binary disposition may be
reclassified under this rule. Reclassification produces reach records and
**promotes nothing**; it is a bookkeeping recovery, not a strengthening.
Recommended to run jointly with the Phase-2 zero-free-parameter audit,
since both passes read the same derivation chains.

---

## Scar added at v3.6

- **#24 — the binary-disposition scar.** For several dozen papers, every
  convergence that failed E4 was deflated, because deflation was the only
  alternative to promotion. The finding each time was real and the
  disposition was lossy: what was discarded was derivational reach, on an
  axis E4 does not measure. The tell is a paper that proves a common root
  and then records only the subtraction (PWA-43; recognised ZC194).

---

---

## PWA-44 — when an equality dies as an identity, write its solution set

**Status:** proposed this arc (ZC195.0, PM-ZC195.0-02). Extends scar #24 to
falsifications. Ratification pending author sign-off.

### The defect

A hypothesised equality $A = B$ is tested, found not to hold identically, and
killed. The kill is correct. But an equation that is not an identity is not
nothing: it is a **curve**, and the canonical gauge may lie on it. The binary
"dies / stands" left no room for "died as an identity, standing as a
condition", so the curve was never written down.

NOT-ZC192-01 is the specimen: $w_2 = T_n$ was killed as an identity, and the
question of what curve $2w_2 = 2T_n$ defines went unasked for three papers.
When finally asked (ZC195.0), the curve's two roots at the crystallised
dimension were $\{d_s, 2^{d_s}\}$ — the empty configuration and the realised
one — and the "coincidence" at thirty-six became a closed reframe.

### The rule

When an equality fails as an identity, **write the solution set before
recording the death**. If the solution set contains the gauge, the disposition
is not "killed" but "killed as an identity, standing as a condition" — and the
condition must be compared, as a curve, against the registered selectors
(with a genericity guard; see PWA-45's neighbour below and PM-ZC195.0-01).

### Discriminator

"Different algebraic type" is never sufficient grounds to stop. It was the
reason given for stopping at $w_2 = T_n$, and it is equally true of
$w_{d_s} = T_{n_m}$, which reduces cleanly to the Key Identity. If two
expressions of different type can still meet on a registered line, then
type-difference forecloses nothing.

---

## PWA-45 — era discipline: read the latest carrier, and let importance weight the prior

**Status:** proposed this arc (K35 Closure Record v1, §3). A prior, **not** a
gate. Ratification pending.

### The defect

An object's status is distributed across eras. Every reader meets the earliest
carrier first, because it comes first — and the earliest carrier records the
*questions* the object had when young, not the *answers* the corpus holds now.
Honest early hedging ("Hypothesis", "gap", "if confirmed") then reads as a
present-day defect. K35 was repeatedly reported unsettled on the strength of a
v14-era keybox, while the master lattice had carried it as **Derived** for
many versions.

### The rule (a prior on belief, not a prohibition on looking)

Before auditing the status of any object, locate its **latest carrier** — the
master lattice, the most recent Part, the Index — and read the origin *against*
it, not instead of it. **Importance weights the prior:** the more load-bearing
an object, the more times it has already been checked to the present, so the
stronger the prior of closure. A KEY PILLAR carries a strong prior; a
peripheral one-paper remark carries almost none. The prior is a starting
weight, updated by what the reading finds.

Examining old documents remains productive and is not discouraged — §6.1 and
§7 of the K35 Closure Record are a genuine bug and live unused material, both
found by exactly this kind of reading. The rule constrains the *order of
reading* and the *default confidence*, never the *right to look*.

### The alarm (soft, not a stop)

If an audit concludes that an object the whole corpus stands on may be
contentless, treat that as a strong signal to re-check the era before
reporting — things resting on a broken foundation usually fail before the
foundation is noticed. The alarm raises the burden of proof; it does not close
the investigation.

### Relation to existing rules

Kin to **PWA-17** ("a number is only as alive as its last rerun") on a
different axis: PWA-17 is about stale *numbers*, PWA-45 about stale
*statuses*.

---

## PWA-46 — a crystallised outcome is not a lottery winner

**Status:** proposed this arc (ZC195.0, PM-ZC195.0-06). Semantic counterpart of
PWA-23. Ratification pending.

### The defect

Writing that a condition "holds only at $d_s = 3$", "uniquely selects" it, or
calling an agreement there a "coincidence", presupposes a field of live
candidates from which three was drawn. In this framework there is no such
field: $d_s = 3$ is the **attractor** of the $\delta$-spark consensus, and
$d_s \in \{1,7\}$ are registered as *possible but unstable*. A
non-crystallising dimension is not a world where the identity fails; it is a
configuration that does not become actual, and evaluating a polynomial there is
a function evaluation without a referent.

Read as a lottery, every such result is a coincidence with a winner, and a
framework whose results are luck has no results. Read correctly, they are
statements of **coherence**: the configuration that can become actual is the
one in which the structure closes — which is the derivational reading PWA-43
Type 3 assigns from the other side.

### The rule, with its own guard against becoming a shield

Before writing "only at $d_s = 3$", ask whether the other values are **live
alternatives** or **unproduced outcomes**. Use "closes at the crystallised
gauge" / "the realised configuration is the one where…" rather than "selects" /
"coincidence".

And — so the correction does not become a blanket excuse ("of course it closes
at three, three is all there is") — **state, for each result, what part of it
does not depend on which dimension crystallises.** The content is the *form* of
the condition (which curve it is), not its *location*. In ZC195.0 those
dynamics-free parts are named explicitly: the top-grade factorisation
$(n-d_s)(3d_s-n-1)$, identical in $d_s$, and the three-way grade asymmetry on
the matter-free line.

### Relation to existing rules

PWA-23 is **methodological** (do not scan $d_s$; do not treat off-gauge values
as controls). PWA-46 is about how a correctly-obtained result is **described**.
The two can come apart: a paper's R-layer table can correctly mark $d_s = 3$ a
crystallisation joint while its prose treats the same fact as a selection among
rivals. **A correct technical marker does not protect the prose.**

---

## Scars added at v3.6 (beyond #24, which arrives with PWA-43)

- **#25 — the recognition-not-test scar.** A kill condition phrased as a
  registry membership test ("not a registered selector") was discharged by
  failing to recognise the object, rather than by walking the registry entry by
  entry. When actually walked, every remainder shared a factor and the object
  proved registered under a different description. A "not in the list" test must
  *walk the list* and must carry a genericity guard — having found a shared
  property, show the other entries lack it. Without the guard the walk proves
  nothing; without the walk the guard has nothing to guard (PM-ZC195.0, ZC195.0
  pass 2).

- **#26 — the attractor-as-lottery scar.** See PWA-46. A dynamical attractor
  was described as the winner of a selection among live candidates, while the
  paper's own R-layer table correctly recorded it as a crystallisation joint —
  the marker and the narration came apart, and only the narration was wrong,
  which is the harder failure to catch (PM-ZC195.0-06).

- **#27 — the absent-derivation scar.** A *negative* claim ("no forced
  relation") was allowed to stand for the life of several papers. An absence is
  not verified by rereading the assertion — only by attempting the derivation,
  which nobody did, because the case was recorded as closed, and a closed case
  is the one place a corpus does not look. Treat a recorded "there is nothing
  here" as a claim someone still owes an attempt to falsify, not a fact that
  inspection confirms (PM-ZC195.1-01). Note this scar's kin to PM-ZC193-02's
  third occurrence this arc (PM-ZC195.1-02): the ancestor COR-ZC159-01 sat in
  Part R under a different subject and vocabulary; keyword search over the Parts
  is necessary and insufficient — for an object with a history, walk the
  *lineage* in order, via the Index genealogy entries.

---

*PWA Note v3.6 — July 2026. +PWA-43 (uploaded, ZC194), +PWA-44/45/46, scars
#24–#27. One-line summary of the arc: the corpus had a rule for what a
convergence is not and none for what it is (PWA-43); it learned to write a
killed equation's solution set (PWA-44), to read the newest carrier not the
oldest (PWA-45), and to stop calling an attractor a coincidence (PWA-46) —
while three scars record a membership test done from memory, a marker the prose
ignored, and a negative claim nobody tried to falsify.*

---

# ==== v3.7 APPEND (ZC192 v2 + ZC195.2) ====

Three rules and two scars, all grown from the same arc. No entry above
this line is modified (No-Loss). PWA-1..46 and scars #1–#27 stand.

**Common shape of PWA-44, 47, 48.** Each names a *locally correct
disposition applied before the cheap next question was asked*. A kill
without its solution set (44); a fence without an attempted account (47);
a census without a completeness question (48). None of the three
dispositions was wrong. All three stopped one question early.

---

## PWA-47 — fence after the attempt, and record the attempt

**Status:** proposed ZC195.2 (PM-ZC195.2-02); first exercised ZC192 v2.
Ratification pending.

### The defect

A fence (DEF-RN07, scar #9) is the correct disposition for a value match
**with no account**. It is not a substitute for looking for one. Fencing
is cheap, locally safe, and accumulates — and in the record **nothing
distinguishes an item fenced *after* an attempt from one fenced *instead
of* an attempt.** A fenced item reads as settled work while being work
not yet started.

### The rule

Before fencing a value match, **name the candidate accounts and dispose
of each**. Record the rejected ones alongside any admitted one. The
rejection is usually the informative half: a numeric agreement typically
has a weak account available, and a search finds the weak one first.

### Worked instances, both directions

- **Admitted (ZC195.2).** Peak value 16 = 2n. Candidate A —
  $n(n{+}1)-n(n{-}1) = 2n$ — REJECTED: true for every $n$, selects
  nothing, the species PWA v3.5 dissolved. Candidate B —
  $2n = 2^{d_s+1} = \dim \mathrm{Cl}(d_s{+}1)$ — ADMITTED: a named object
  reached by a registered map (ZC161), condition linear in the exponents.
  The two agree at the gauge and differ completely in status.
- **Killed (ZC192 v2).** The $17/7$ : $12/5$ unimodular pairing.
  Orientation-dependent (1 vs 169), cross-species, three agreements
  reducing to one content. NOT-ZC192-02.

### Discriminator

The rule resolves fences in **both** directions; a version of it that
only ever promotes has been misapplied. And a kill must report any test
the conjecture **passed** — a death report listing only failures is one a
later reader will not believe, and will rediscover.

---

## PWA-48 — an assembly is what reveals an absence

**Status:** proposed and ratified this arc (ZC192 v2, PM-ZC192-03).

### The defect

Individual statements can each be read many times without the *set* they
belong to ever being looked at. **An absence is a property of a set, not
of an item.** No amount of rereading a source finds a missing member,
because nothing in the source is wrong; the item is missing from a shape
that does not exist until someone assembles it.

ZC192 v1 assembled four statements about 72 and classified them into two
species. The fifth was in Part B, in the same section that supplied two
of the four listed. It became findable only because v1 built the table.

**Why such omissions survive:** the missing item typically changes no
result. Row E is a comparison; v1's conclusions ran on the splits. **A
missing item that changes no result leaves no trace in the results** —
there is no inconsistency anywhere to catch it.

### The rule

1. When a paper's contribution is to assemble items into a set or table,
   **ask the completeness question in that paper** — it is the cheapest
   place, because the shape that reveals gaps exists only there.
2. **Do not put a count in a title or abstract until the next member's
   absence has been tested for.** A count is a claim about the whole
   corpus and needs the standard of one: state the search scope, or use a
   number-free description ("the statements found").

### Instances this arc

ZC192 v2 (fifth allocation, found from the shape not the sources);
ZC195.2 (the arc's far half — unread because $\binom{d_s}{k}$ deletes it
from inside the sum, so the omission was invisible from within the use
that caused it).

---

## PWA-49 — address the gap

**Status:** proposed this arc (author's formulation). Ratification
pending. **A discipline of recording, not a prohibition on looking.**

### What it is for

The corpus's rules rightly guard against pairing and linking on the
researcher's own logic. That guard is about **asserting** a connection,
not about **noticing** one. Reading what a gap implies — before any
object, symbol or value is known to sit in it — is legitimate and has
been productive (ZC192 v2, ZC195.2). What the corpus has lacked is a way
to tell, in the register, which gaps are being *worked* and which are
places a feeling was parked.

### The distinction the rule captures

> **A gap speaks when it has an address.** The surrounding structure
> fixes *where* it sits and *what shape* it has, before anyone knows
> *what* it is. A gap with no address is silent — and silence is
> evidence that there may be nothing there.

**The honest difficulty:** the feeling that a gap "is telling us
something" is the same feeling numerology produces from the inside. It
cannot be separated by introspection.

**What separates them:** the address must be derivable **without
reference to the missing thing**. If a frame has to be invented so that
the gap has somewhere to sit, the sound is the researcher's own — and
*that* is the line DEF-RN07 actually guards, not the act of looking at
gaps.

| gap | address | verdict |
|---|---|---|
| the fifth allocation | v1's two-species taxonomy, fixed **before** row E was known | spoke |
| the arc's far half | Part B defines $c(k)$ on $[0,n]$ and **names both zeros in the defining sentence** | spoke |
| grade two's missing selector | the other three grades have one — an asymmetry in a family | spoke |
| the $17/7$ : $12/5$ pairing | none: value agreement only, no structure saying where it should sit | silent → killed |
| a rival dimension at 7 | had an apparent address; it collapsed when the bridge died on contact ($64{:}63$, not $4{:}3$) | fell silent |

### The rule

When opening a gap, **state its address**: which pre-existing structure
fixes its position and shape. If no address can be written, record it as
**SILENT** rather than OPEN. A silent gap is preserved (No-Loss) and is
not a claim; it may acquire an address later.

### What this does not do

It does not forbid intuition, imagination, or acting on the sense that
something is missing — those are the corpus's most productive inputs.
It asks only that the paper write down **what made the researcher hear
it**, so a later reader knows where to listen.

---

## PWA-50 — identity before connection

**Status:** proposed and drafted this arc (author's formulation); first
exercised ZC203–ZC205, first *caught failing* ZC206 (PM-ZC206-02).
Ratification pending. Enters the zero-free-parameter audit Phase 2 (the
existing oldest-first walk) as one extra question per object, not a new
campaign.

### The defect

A new object gets its meaning by being named against an old one before
its own identity is fixed — "this is basically the old thing" — and the
connection is written as a **name substitution** rather than a map. The
symptom is measurable: two papers end up with private vocabularies for
one object and no dictionary between them. ZC202–205 built a census
("order-independent", "context", "separable", "torsor") on an object
ZC199/200 had already counted ($a(S)$, $q(S)$), and no map was written
for four papers.

### The rule

Before connecting a new object to anything in the corpus:

1. **State the new object's identity in its own terms** — what it is,
   what fixes it, what its isomorphism class is — before naming any
   prior work.
2. **Write the connection as a typed map**, not a name replacement:
   iso / embedding / action / quotient / reach. The Correspondence
   Ledger's controlled vocabulary is exactly this instrument.
3. **Record what the map does not preserve** — that residue is a result,
   not a leftover (see PWA-51).

### Guard test

If the sentence about to be written has the form "so really it just
**is** $X$" — stop. That is a name substitution, not a connection.

### The half with no trigger (why it failed four times)

PWA-50's *first* half (fix identity in own terms) fires naturally — a
paper has to define its object to use it. The *second* half (write the
typed map) has **no trigger of its own**: nothing fires when a connection
is merely omitted, because an omitted map breaks no result. Enforcement
therefore attaches to the Atomic Registry: an entry introducing a term
for a property of an existing corpus object must carry **either** a typed
map **or** an explicit "no prior name found, scope: …" line, the same way
absences are scope-tagged (PWA-53).

---

## PWA-51 — kernel registration

**Status:** proposed and drafted this arc (author's formulation); first
exercised ZC204 (the bond→unit torsor). Ratification pending.

### The defect

When a derivation produces a map that **forgets** — a quotient, a
projection, a census that collapses a distinction — the forgetting is
reported as a **loss** ("$X$ is $Y$ minus $Z$"). A kernel-and-quotient
pair alone does not let anyone reassemble the source; the information
needed to rebuild it is the **extension class**, and that is dropped when
the map is written as a subtraction.

### The rule

A forgetful map registers **three** objects, never one difference:
**source / target / extension class**. The extension class is not an
abstract cohomology label — it is a concrete object, the thing that says
how the target is glued back into the source. In the census line it is a
**quadratic form** — the metric of the mode space — so "register the
extension class" is not ceremony; it is *not losing the geometry*.

### Guard test

If the sentence has the form "$X$ is $Y$ that is missing $Z$" — stop.
That is reporting a quotient as a subtraction. Rewrite as: source $Y$,
target $X$, and the extension class that reconstructs $Y$ from $X$.

### Worked instance (ZC204)

The cross-face bonds map onto the units by $\{a,b\}\mapsto a+b$. Reported
as a bijection alone this reads as "the bonds are just the units". The
full registration is: **source** = the bond set, **target** = the unit
group, **extension class** = the $(\mathbb{Z}/N)^\times$-torsor structure (free transitive
action) that says *which* bond is which unit up to a base point. The
torsor is the geometry that a bare bijection would have thrown away.

---

## PWA-52 — name after count

**Status:** proposed this arc (PM-ZC202-03). Ratification pending.

### The defect

A census or object is named from **the question that produced it**
rather than from **what it actually counts**. The name then encodes an
intention, and a later reader (or the same author, later) takes the
intention for the content. ZC202 v1 named a census "returning" after the
question ("does it come back?") when the object it counts is
order-independence of a signed product — two different predicates that
happened to coincide in the author's first framing and then diverged
(BUG-ZC202-DEFSLIP).

### The rule

Name a census, set, or invariant from the **predicate it evaluates**,
verified on the actual object, not from the motivating question. If the
question-name and the content-name would differ, the content-name wins,
and the question goes in the discovery note.

### Discriminator

The tell is a name that is a *verb of intent* ("returning", "seeking",
"the sensor") standing where a name of *content* belongs. Intent-names
are fine in prose and discovery origins; they must not be the registered
identifier of the counted object.

---

## PWA-53 — scope-tagged absence

**Status:** proposed this arc (fired ZC-session, corrected same session).
Ratification pending. A recording discipline, kin to PWA-49's addresses.

### The defect

An absence is reported — "0 hits", "never shown", "does not exist in the
corpus" — **without the scope of the search that failed to find it**. A
scoped search reads identically to an exhaustive one in the record, so a
false absence (searched the wrong Parts) is indistinguishable from a true
one. In this session "FIND-Z4C01 = 0 hits" was reported from a search of
Parts K–U only; the object was in Part C, in an uploaded zip not yet
opened.

### The rule

Every absence claim carries its scope **in the same sentence**: what was
searched, how, and how deep. The templated form is already in use in the
Atomic Registry ("Scope of that search: Parts A–U, Index v17.29–30,
standalone ZC191–ZCnnn. Parts outside that set were not swept; the
absence is scoped, not absolute."). PWA-53 makes it mandatory, not
optional.

### Discriminator

"0 hits" with no scope line is not a weaker version of the rule — it is a
**violation**, because an unscoped absence makes a corpus-wide claim on
the evidence of a local search. The fix is one clause, always available.

### Kinship

PWA-4 (read the source, not memory) is the *input* discipline; PWA-53 is
its *output* dual — having searched, report the boundary of the search.

---

## PWA-54 — shared-blind-spot

**Status:** proposed this arc. Ratification pending. A search heuristic,
not a prohibition.

### The defect

A quantity reads null across **every instrument available**, and the
nullity is taken as evidence the quantity is absent — when in fact the
whole toolset shares **one common projection** that discards exactly the
sought structure. The instruments are not independent witnesses; they are
one witness wearing several coats.

In this arc every tool of the census line factors through XOR, which
discards the commutation sign $\beta$. Entanglement across a carrier cut
was invisible not because it was absent but because XOR cannot see it;
it appeared only when the finer, $\beta$-sensitive census was separated
out (the $k=4$ discovery). The same shape recurred on the identity axis:
the additive reading of $\mathbb{Z}_{15}$ is blind to a multiplicative asymmetry
the units make plain.

### The rule

When a quantity reads null across every instrument, **ask whether the
instruments share a common projection**, and whether that projection is
exactly what would discard the sought structure. If so, the null is an
artifact of the shared coordinate, not a fact about the quantity. Build
one instrument that does **not** factor through the shared projection
before concluding absence.

### Discriminator

Independence of instruments is the load-bearing question. $k$ tools that
all reduce through the same map are $1$ tool for the purpose of detecting
what that map deletes (kin to PWA-43 / G7: shared root is reach, not
confirmation — here, shared root is *shared blindness*, not corroboration
of an absence).

---

## PWA-55 — incidence before cardinality

**Status:** proposed this arc; fired three times in one session
(the $9{+}6$, the $6\leftrightarrow6$ spread/entanglement, the
$54{=}54$). Ratification pending.

### The defect

Two objects share a **total** — same count, same split — and the
agreement is read as a correspondence before their **internal
incidence** (how the members sit against each other, what partitions
each carries) is compared. A shared cardinality is the weakest possible
evidence of sameness, and it is the one that arrives first and feels
strongest.

### The rule

Before reading a shared total as a correspondence, **compare the two
objects' internal partitions**, not their sizes. If a pre-committed
incidence invariant distinguishes them, the shared total is a
coincidence; if every reasonable invariant agrees, the correspondence
may stand — and even then it is robustness, not proof, until a map is
written (PWA-50).

### Worked instances (all refused, this session)

- **$9+6$ (ZC203 vs $\mathbb{Z}_{15}$).** Both split $15 = 9 + 6$. Refused: the
  $\mathbb{Z}_{15}$ six divides $4{+}2$ by CRT face; the ZC203 six is homogeneous
  under every incidence invariant tried; the nines divide $8{+}1$
  against $3{+}6$.
- **$6 \leftrightarrow 6$ (spreads vs entangled contexts).** Both are
  six. Refused: every context, split or entangled, lies in exactly two
  spreads, so spreads cannot distinguish the classes — the spread
  structure is orthogonal to separability.
- **$54 = 54$ (ZC205, $k=3$).** One-cut class equals every-way-entangled
  class. Refused at $k=4$, where the analogous classes are $81, 324,
  756, 1134$ with no equal pair — the equality was a $k=3$ arithmetic
  accident.

### Discriminator

The rule is the object-level twin of E4's cross-domain requirement: a
value match within one structure is not evidence of structural identity,
and the check that separates the two is **always** an incidence
comparison, never a recount.

---

## Scars added at v3.8

- **#30 — the private dialect grown in four papers.** ZC202–205 built a
  census on an object ZC199/200 had already counted, in four papers of
  fresh vocabulary with no dictionary written at any step. Each paper
  satisfied PWA-50's first half (fix identity in own terms) and skipped
  the second (write the typed map), because the second half has no
  trigger. The bridge, when finally attempted as a standalone note,
  **re-proved THM-ZC200-04** (false novelty) and mis-typed the residue
  $q$ as the separability observable — $q$ vanishes on every context, and
  separability is local-support dimension, which needs the carrier
  partition ZC200 lacks. Withdrawn and folded into ZC206 (PM-ZC206-02;
  PWA-50).

- **#31 — the unscoped zero.** "FIND-Z4C01 = 0 hits" reported from a
  search of Parts K–U while the object sat in Part C. An absence claimed
  corpus-wide on a local search. Corrected same session; the object and
  everything the external document cited (TASK-ZC11, PRED-Z401, Part XVII)
  were all real. The tell: "0 hits" with no scope line (PWA-53).

- **#32 — the group taken too small, and the circular test.** The
  symmetry of the four-carrier knots was first analysed under carrier
  relabelling ($S_4$, order $24$); the true isometry group of $\beta_1$
  has order $96$. Worse, an early invariance test substituted the
  relabelling back into the same formula that had selected it, so nothing
  was tested. Corrected: apply the map to the stored objects and
  recompute, never re-substitute it into its own defining condition
  (PM-ZC206-01).

- **#33 — the binary-disposition scar, recurred.** A proved common root
  (the identity axis's three projections reducing via ZC204's
  $\varphi=(p{-}1)(q{-}1)$) was first written as "one object, fewer
  witnesses" — the subtraction half only, the exact shape scar #24 named.
  PWA-43's discriminator requires the second half (how far the reach
  extends); the reach was measured and the entry corrected. Recurrence
  within one session of an already-registered scar; the guard held on
  second look, not first (PM-ZC205-01).

---

## Scars added at v3.7

- **#28 — the census that named its own completeness.** ZC192 v1 said
  "four allocations". Nothing in it established that four was all. The
  fifth was in a source v1 had already read. The tell: a count in a title
  with no stated search scope. Aggravated by the fact that the missing
  member changed no result, so nothing downstream could catch it
  (PM-ZC192-03; PWA-48).

- **#29 — three dresses counted as three witnesses.** A conjecture
  arrived carrying three agreements: $|ad-bc| = 1$, difference $= 1/35$,
  and $35 = n_m(n-1)$. Since $a/b - c/d = (ad-bc)/bd$, the second and
  third follow from the first by a schoolbook identity. One content,
  three sentences — and a pile reads as more persuasive than an item.
  **E4's arithmetic must be done on contents, not on sentences.** Kin to
  PWA-43 Type 3 at the level of a single object: correlated statements
  add nothing whether the correlation runs through a shared derivation or
  through a two-line identity (PM-ZC192-04).

---

*PWA Note v3.7 — July 2026. +PWA-47/48/49, scars #28–#29. One-line
summary: the corpus learned to stop one question later — to attempt an
account before fencing, to ask whether an assembled set is complete while
the set is being assembled, and to write down what made a gap audible
before recording it as open.*

*PWA Note v3.8 — August 2026. +PWA-50/51/52/53/54/55, scars #30–#33.
One-line summary: the corpus learned to fix an object's identity in its
own terms before naming an old one and to write the link as a typed map
(PWA-50); to register a forgetful map as source/target/extension-class
rather than a subtraction (PWA-51); to name a census from what it counts
(PWA-52); to scope every absence (PWA-53); to suspect a shared blind spot
when every instrument reads null (PWA-54); and to compare internal
incidence before trusting a shared total (PWA-55). The through-line of the
arc: the census that names the sets where ZC199's $a$ vanishes, carried
from one carrier to many, closes a loop back onto ZC202's three contexts —
and the four new recording rules are the scars left by walking that line
without a dictionary.*
