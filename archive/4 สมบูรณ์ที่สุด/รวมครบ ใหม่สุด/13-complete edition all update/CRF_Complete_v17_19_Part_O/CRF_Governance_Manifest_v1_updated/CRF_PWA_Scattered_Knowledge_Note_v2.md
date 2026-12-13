# CRF PWA Warning Note: ความรู้กระจัดกระจายใน Complete Edition

**วันที่สร้าง:** May 2026  
**สร้างจาก:** Pattern ที่พบซ้ำๆ ใน ZC32, ZC33, ZC44, ZC46 sessions  
**สถานะ:** Active — ให้อ่านก่อนเริ่ม ZC task ทุกครั้ง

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

## Scars ที่ควร remember ตลอด

1. **ZC32 scar (PWA-1):** ไม่อ่าน adjacent ZC papers ก่อน → สร้าง machinery ซ้ำ
2. **ZC33 scar (PWA-2):** ไม่อ่าน Part B/C ก่อน → สร้าง τ_i ทั้งที่ T_avg + Jaynes มีอยู่แล้ว
3. **ZC46 scar (PWA-PM-01):** ใช้ formula n_m=2^d_s-d_s แทน n_m=2d_s-1 ใน LEM-Z302
4. **ZC45/MB scar:** ไม่รู้ว่า Foundational Trilogy อยู่ใน Part B มาตั้งแต่ v17.0
5. **ZC46 scar (P1):** Key Identity เพียงอย่างเดียว ≠ uniqueness — ต้องใช้ FormStructure ด้วย

---

*Generated: May 2026 | Last extended: June 2026 (PWA-22 spiral-not-circle / don't-import-a-killed-frame, Part O / μ-spiral ZC128.3–128.8; PWA-20 promote-Discovery-box, PWA-21 three-clocks-hide-as-one, ZC128.5; prior: PWA-19 forward-vs-inversion, ZC128.4; PWA-16/17/18 + PWA-TC-04, ZC123–124)*
*Cross-reference: HANDOFF_NOTE_v17_18_PartN.md, CRF_Complete_Index_v17_19, CRF_Complete_v17_19_Part_O*
