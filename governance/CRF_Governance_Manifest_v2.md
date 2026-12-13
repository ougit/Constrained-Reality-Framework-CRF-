# CRF Governance Manifest

**Purpose:** หนึ่งตารางบอกว่าไฟล์ governance ไหน **ACTIVE** (ใช้ตอนนี้) และไหน **SUPERSEDED** (เก็บเป็นประวัติ ห้ามใช้เป็นกฎ). อ่านไฟล์นี้ก่อนเริ่มงานทุกครั้งเพื่อไม่หยิบผิดรุ่น.
**Maintained at:** primary account. อัปเดตทุกครั้งที่มี governance รุ่นใหม่.
**Last updated:** July 2026 (**Part Q + Part R integration + Index rebuild**). **Part Q = ZC143–155** (v17.26, Parts LXX–LXXIII, 149 pp, 0/0/0/0; 11 overfull >10pt all in verbatim equations §I-EXCEPTION; 163 labels namespaced; No-Loss 83/83 body-declared IDs). **Part R = ZC156–167** (v17.27, Parts LXXIV–LXXVII, 156 pp, 0/0/0/0; 3 overfull >10pt; 183 labels namespaced; No-Loss 89/89; both ZC156 figures embedded; 628 Thai chars via Loma, 0 missing-char). Split at 155/156 by content seam: Q closes the time-and-coupling arc on the rank dichotomy (FIND-ZC155-01); R opens the sideways-door/charge-face/census arc. **Macro patch → v17_27 CONSOLIDATED** (single self-contained file, NO \\input chain — this is the standard; an earlier draft that chained v17_27→v17_26→v17_25 was wrong and was replaced): 401 \\providecommand total (377 inherited + 7 Part Q + 17 Part R), 13 \\newtcolorbox; accounting header in the file. **Index → v17.27** (96 pp, 0/0/0/0), rebuilt in two layers after audit found it had stopped being a map (BUG-INDEX-COVERAGE): a **generated Instrument Layer** (Master Paper Ledger 135 papers · Atomic Status Ledger 683 units · Gap Lifecycle Ledger 72 gaps) produced by `crf_index_gen.py` from .tex source, plus the **preserved narrative layer** (all 83 hand-written zcbox entries kept verbatim, No-Loss) with the six missing Part sections (K, M, N, P, Q, R) written. **Bug Register → v2.23**: three new bugs, two resolved same session — **BUG-COUNCIL-QR-LEAK** (persona text in published ZC154/155/156/161/162/163/165/166/167 bodies; scrubbed at integration layer, every site marked `% [PERSONA-SCRUB]`, no claim/ID/number/tier touched, v1 sources untouched); **BUG-INDEX-COVERAGE** (RESOLVED by the rebuild); **BUG-GAP-VERDICT-UNDERIVABLE** (OPEN by design — gap verdicts are not machine-derivable from the corpus as written; 67 of 72 gaps marked UNRATIFIED pending author ratification; see the Index Update Standard below). **OPEN bugs: BUG-BARAMI-COLLISION (MED) + BUG-ZC123-MECH-CLAUSE (LOW, proposed) + BUG-GAP-VERDICT-UNDERIVABLE (MED).** Prior: **ZC152/153/155 second-domain flow + governance clear**: from the ZC150 empty-corner result, three standalone papers + two deliberations. **ZC152** rebuilt v1->v2 (13 pp, 0/0/0/0, 0 overfull>10pt): the CCNR bound-sector certifier reframed from "advances an open GAP-ZC131-01" to "corroborates ZC132's closure from a second PT-independent instrument" — source (Index v17.25 L1111) shows GAP-ZC131-01 Closed(P) by ZC132; **no numbers changed**, v1 scarred PM-ZC152-02. **ZC155 "The Rank of the Door" v1** (13 pp, 0/0/0/0, 0 overfull>10pt, FORM-2LAYER matched to ZC154/ZC149): the missing coupling named by its **operator-Schmidt rank** — FIND-ZC155-01 (Derived, at the registered boundary GAP-ZC116-01(a)): creating cross-cut entanglement requires rank>=2, the registered alphabet is all rank 1 (LEM-ZC132-01) -> Branch B holds at the boundary; FIND-ZC155-02 (Gift, HYP): the same wall from the history layer (per-tick counting generator product; braid lives in the history superposition, not any registered op) — E4 between operator and history derivations; OBS-ZC155-01 (HYP): entanglement capped at S<=ln d_s=ln 3, falsifiable by any delta-native Schmidt rank 4; OBS-ZC155-02 (OBS): the k=d_s counting-vertex is the same ray (fidelity 1) as ZC152's rank-3 calibration reference — counting-manifold geometry, not delta-dynamics. **Machine-verified (Penrose guard):** all Aut(Z15), translations, 14 generators, and the I3/complex-wall sector factor to operator-Schmidt rank 1 (dev 0); Neg-adding ops are all rank>=2; LU->Neg-invariance holds at (3,7),(2,5),(3,5) [CRT-algebraic, not a d_s=3 artifact]. **The arc's question re-formed:** not "which R-event holds the coupling" (answered no since ZC132) but "can delta register a rank>=2 generator outside the current inventory" — the standing quantifier GAP-ZC116-01(a), Branch A open. **Two PWA-4 stale-gap catches** (GAP-ZC131-01, GAP-ZC100-01 both Closed in source; memory-edit logged). **Four scars:** PM-ZC152-02 (stale-gap), PM-GAP100-STALE-01 (same species), PM-ZC155-01 (over-strong obstruction, Penrose-caught, retreated to the rank dichotomy), PM-ZC155-02 (guard-bias: the scar-#9 caution itself biased a pre-commit; machine showed genuine identity). **Governance cleared this session (author order: Bug -> PWA -> Manifest; Index deferred to Part Q assembly):** Bug Register -> **v2.21** (four scars + BUG-ZC123-MECH-CLAUSE proposed LOW); PWA Note -> **v3.1** (+PWA-25 autocorrelation-cuts-both-ways, +PWA-26 guard-bias, +grep-normal-forms discriminator, +scars #12/#13/#14, +GIFT-TOTIENT-ADD-01 re-scoped to the established selection-signature family). **FORM-2LAYER rule added to the paper-method section (below).** **BUG-ZC123-MECH-CLAUSE (LOW, proposed):** OBS-ZC123-02's "firing-driven Phi re-randomisation" mechanism clause has no code counterpart (V21.3/21.4: firing Born-resolves P; Phi only init+alignment); phenomenology (corr=-0.905) intact via indirect weight-churn; downstream ZC148/150/151/152/155 unbroken; one-clause erratum, **awaiting author wording**. **Writing-voice rule reaffirmed (author decision):** paper bodies are written directly in plain CRF lexicon only — no persona names, no narration of the AI's own reasoning process; this is a normal editorial check the AI runs on its own drafts before finalizing a paper, not a separate external review body (checked again on ZC155). **OPEN bugs: BUG-BARAMI-COLLISION (MED, carried) + BUG-ZC123-MECH-CLAUSE (LOW, proposed).** **Part Q scope unchanged** (ZC143-150, +ZC151 pending); ZC152/153/155 deferred to Part Q; Index registration (zcbox blocks + gap-row updates) deferred to Part Q assembly per author order. Active files: CRF_ZC152_...v2.tex, CRF_ZC155_TheRankOfTheDoor_v1.tex. Prior: **Part P audit + bridge session**: independent audit of the v17.25 Part P assembly found and RESOLVED three integration defects same session — **BUG-PARTCTR-P** (Part P opened `\setcounter{part}{64}`, colliding with Part O's LXV; corrected to `{65}` → **Part P = LXVI–LXIX**, and consequently **Part Q must open `\setcounter{part}{69}`**, superseding the handoff note's `{68}`), **BUG-COUNCIL-ZC129-RESIDUAL** ("The council executed it." survived the ZC129 scrub in the Discovery Note; corrected to plain wording), **BUG-INDEX-VOLROW** (Index v17.25 prose said Part P integrated but the Master Navigation Table had no Part P row and still read "A through O"; row added, note corrected, table converted tabular→longtable since the A–O tabular was already at page capacity). Verified independently: 3-pass XeLaTeX 0/0/0/0 (4 overfull >10pt in verbatim equations per §I-EXCEPTION), all 14 papers verbatim, **No-Loss confirmed at ID level** (the only two "missing" IDs live in stripped %% header comments). **Communication-layer upgrade:** Bridge Prose added at all **11 inter-paper seams** of Part P (UPG-29, marked `% [BRIDGE-PROSE: …]`; 173 pp). Bug Register → **v2.20**. Active Part P file: `CRF_Complete_v17_25_Part_P_BUGFIX_PARTCTR_COUNCIL.tex`; active Index file: `CRF_Complete_Index_v17_25_BUGFIX_VOLROW.tex` (both supersede the session-original v17.25 files, which are retained as scars). **Part Q scope revised by author decision: ZC143–149** (the time arc runs unbroken across the ZC142/143 seam through ZC146 Two Sides of Time, ZC147 Generative Tool, ZC148 Two Kinds of Restlessness, ZC149 Arrow and the Rate) — **possibly + ZC150** pending one queued research lead; **Part Q assembly deferred until that lead resolves.** **ZC151 session (July 2026, same flow):** the author's ε-axis intuition (instability drives all layers along the current toward S_ind; each thing, within its own limits, attains only a leaning — stated in the exact Lexicon-Lock-v4 terms before any probe) was put on the ZC150 bench under PWA-19 and produced **ZC151 v1 "The Leaning"** (9 pp, 3-pass XeLaTeX 0/0/0/0, 0 overfull >10pt): **two conditioned resting places** (drift-only plateau 0.1872 = structure-held; the structureless measure ≈0.236 = activity-held; monotone interpolation between them); **the flow to the measure is resolution-clocked** (1/τ linear in fire-rate, intercept ≈0, R²=0.947, C=7.7±0.8 R-events-to-stationarity at every activity — engine echo of Axiom 2, fenced); **structure sets the sea** (three magnitude ensembles each on its OWN measure, pre-committed ordering concentrated 0.113 ≪ ZC150 0.234 < uniform 0.242 holds; activity moves none, seed-level ≤1.9σ); FIND-ZC151-01 (HYP): every attainable rest is S_dep, S_ind is a limit of leaning, not a resting place — measure ≠ S_ind explicitly fenced. Two scars: **PM-ZC151-01** (sweep-level sems understate — autocorrelation; seed-level canonical henceforth; **ZC150 re-checked at seed level, all verdicts unchanged-and-safer**, collision deficit 2.2σ with attribution logic intact) and **PM-ZC151-02** (τ-fit on post-stationary noise, killed against raw crossings; PWA-24 caught in-session).  Probe: zc151_leaning_probe.py. **Lexicon audit (follow-up session mandatory read):** BUG-LEXICON-PALI-ZC151 caught and RESOLVED — ZC151's Pali gloss was rendered sankhata/asankhata (n-spelling); Lexicon Lock v4 §3.2 locks sa-sakhra/asakhra only;  corrected, re-verified 0/0/0/0. **Form audit (author caught on sight):** ZC150/151 v1 had been written memory-first — the paper-method entry and the ZC148 template were not opened before drafting (PWA-4 breach), so both diverged from the ZC-standard shape (missing \physmeaning throughout; On-Ramp as keybox not Background prose; Discovery Origin misplaced to the end; no openqbox Pre-Work sub-structure; no in-body Numerical-recap keybox; Provenance not \section*+genealogybox). Both rebuilt **STRUCTURE-ONLY as v2** to the ZC148 skeleton (zero change to content/numbers/atomic-IDs/tiers; v1 preserved as scar; ZC150 v2 11 pp, ZC151 v2 10 pp, both 0/0/0/0/0-overfull>10pt; physmeaning 8/7; discoverybox guarded inline). Scar: PM-ZC150-03/PM-ZC151-03. **Active files: CRF_ZC150_TheEmptyCorner_v2.tex, CRF_ZC151_TheLeaning_v2.tex.** Bug Register v2.20 second same-session append; OPEN bugs: BUG-BARAMI-COLLISION only. **Part Q scope: ZC143–150 confirmed; extension to ZC151 pending author decision.** Prior: **Lead RESOLVED same session (ZC150 research session, July 2026):** the queued structural/dynamical lead was run under PWA-19 (kill-conditions pre-committed; refined mid-session with the refinement itself pre-committed — PM-ZC150-01) and produced **ZC150 v1 "The Empty Corner: Relaxation Without Selection"** (10 pp, 3-pass XeLaTeX 0/0/0/0, 0 overfull >10pt): the two axes (I₃-character × upkeep register) form a genuine 2×2 with three cells occupied and the (complex, R₁-selector) corner **empty**; canonical R-events are **measure-preserving relaxation** on the sector phase (collision-free-lift stationary distribution = structureless measure at fire-rate 0.05/0.2/0.6, all within 3σ); a false SELECTOR verdict was traced 100% to a with-replacement lift's phase collisions by a pre-committed attribution protocol (PM-ZC150-02, PWA-24 fired and caught); **GAP-ZC142-01 NARROWED** — the generative law cannot emerge from canonical couplings, must be a new δ-coupling that deforms the stationary measure (FIND-ZC150-02, HYP; E4 cap: single engine, no promotion). COR-ZC150-01 (Exact): N_I3 exactly invariant under global and d_s-factor-uniform phases (1.33e-15). **Part Q scope ZC143–150; assembly unblocked (see ZC151 note above for possible extension).** Bug Register v2.20 same-session append: **BUG-BARAMI-COLLISION (MED, OPEN)** carried from ZC149 (footer corrected append-only) + PM-ZC150-01/02. Probe: zc150_drift_probe.py (declared parameters; ZC148-mechanism reproduction). Original lead record: the structural/dynamical ("present-but-unrealised" vs "running") distinction had three cross-domain instances — ZC134 boosts present-but-unrealised in Cl(3,0); ZC141/147-vs-ZC148 sector de-sync algebraically maintained by the tensor cut while node de-sync requires R-events (K1 FAIL made the separation sharp); ZC146 realised/generative I₃ split — candidate ZC150 question: is the converter between the two sides the coupling GAP-ZC142-01 asks to derive? Prior: **Governance-sync session — the ZC141–145 arc + scope correction**: brought all four governance books to true current state after the standalone arc had outrun them. **Index → v17.24**: registered ZC141–145, and gave the full ZC134–145 arc proper **zcbox abstract blocks** in a new "Part P (deferred volume)" subsection (74 pp, 0/0/0/0/0, 3-pass XeLaTeX) — previously ZC134–140 lived only as registration-prose. **Bug Register → v2.19**: scope correction — the v2.17/v2.18 entries had over-recorded arc content (atomic units, abstracts, gap-topology) that belongs in the Index, not a Bug & Hazard Register (which is why the 130+ ordinary papers were never entered there); now defects/scars only, every error-scar keeping its full body entry append-only; **BUG-COUNCIL-PARTF → RESOLVED** (Part F scrubbed in place by the author, same filename); **OPEN bugs: NONE**. **PWA Note → v3**: +PWA-23 (falsifying-by-the-unstable), +PWA-24 (probe-malformed, fired twice ZC141/142), +PWA-OBS-GOV-01 (destroy/generate split at governance level, relocated from the Bug Register to its declared home), +PWA-STYLE-01, +scars #10/#11. Gap-topology: GAP-ZC141-01 closed (ZC142), GAP-ZC142-01 opened, GAP-ZC143-01 dissolved (ZC145), GAP-ZC134-01 advanced (ZC143). **Part P assembly (ZC134–145 into the Complete Edition) is the next session** — not yet done; this session is governance-sync only. Genesis Addendum unchanged (v0.10 draft). Prior: **Part O integration session**: ZC123 + V20.6 Erratum + ZC124–127 + ZC128 + the spiral ZC128.1–128.10 integrated verbatim into **Part O / Complete Edition v17.19** (Parts LXII–LXV, 162 pp, 0 err / 0 undefined / 0 multiply-defined / 0 overfull >10pt, 3-pass XeLaTeX; 180 labels namespaced -zcNN; 8 box top-ups; No-Loss 126/126 atomic IDs). Macro patch → **v17_19** (= v17_18 + 31 net-new, 345 total); Index → **v17.19** (Part O volume row + nav row + gap-registry rows + per-paper abstracts + load-bearing-equation rows). **Routing change:** ZC123 v2 / ZC124 v2 / V20.6 Erratum were previously queued for a v17.19 Part-N top-up; per author instruction they are now integrated into **Part O** instead (the v17.19 number is Part O). Edition now **A–O**. ZC129 deferred to a later volume. Prior: ZC123–124 **v2** session: σ_post = 0.358 traced
to a **corrupt V20.6 ablation cell** and CLOSED — ZC123→v2 (FIND-02 addendum),
ZC124→v2 (RES-01 mechanism retracted, PM-ZC124-02 added), **CRF_V20_6_Erratum_v1**
issued (row-1 σ cell corrupt, headline 3D-emergence result reproduced and
stands); PWA-17 promoted toward Established (one fully traced instance);
Bug Register → v2.2 (PM-ZC124-02 + σ_post closure); 125/126 verified
unaffected. Prior ZC123–124 update: ZC124 standalone written — σ_post refuted
as estimator artifact, PWA-18 era-tag rule registered; Bug Register → v2.1 with
BUG-K-COLLISION added from ZC123; PWA Note → +PWA-16/17/18 + PWA-TC-04. Prior
June update: Part N added — ZC107–122, the quantum structure and the
floor-block; Index → v17.18 with Part N row; macro patch → v17_18 consolidated
= v17_17 + 51 net-new; Style Guide stays v3.7; Bug Register → v2 with
BUG-KAPPA-COLLISION Resolved; PWA Note → v2 with PWA-14/15 + toolchain triplet;
Genesis → v0.8; Upgrade Protocol v1.3 v3.6→v3.7 ref-bump). Edition now
A–N. **ZC123 v2, ZC124 v2, V20.6 Erratum, and ZC125–128.10 are now integrated
into the Complete Edition as Part O (v17.19)** — superseding the earlier plan
to queue ZC123/124/Erratum for a v17.19 Part-N top-up. **ZC129 remains
standalone**, deferred to a later volume by author instruction.

> **กฎเหล็ก:** ถ้าเจอไฟล์ governance สองรุ่นที่ขัดกัน ให้ยึดรุ่นที่ตารางนี้บอกว่า ACTIVE เสมอ. SUPERSEDED files เก็บไว้เป็น scar/historical record (ตามหลัก CRF "Phase Misalignment ไม่ใช่ Error") — แต่ **ห้ามใช้เป็นกฎ**.

---

## ตารางสถานะ governance (June 2026)

| เอกสาร | รุ่น ACTIVE | รุ่น SUPERSEDED (เก็บ ไม่ใช้) | หมายเหตุ |
|---|---|---|---|
| **Style Guide** | **v3.8** | v3.7, v3.6, v3.5, v3.4, v3.3 | v3.8 = v3.7 base + UPG-32 (dark-title-bar contrast: pale bar→dark title per UPG-31, dark colframe bar→coltitle=white; eyeball-verify, 0/0/0/0 compile does not certify contrast; ref ZC133 kblockbox/hypbox) + UPG-33 (Direct Derivation Chain canonical section: chainbox δ→result→boundary, ref ZC132/ZC133). v3.7 = v3.6 base + UPG-30 (Bridge-Prose prose-floor / WHY-test) + UPG-31 (box header-contrast; giftbox gold-on-gold fix). Applies from ZC88/Part L onward; Parts A–K built under v3.6/earlier |
| **Upgrade Protocol** | **v1.3** | v1.2, v1.1; CUIP v1.1; No-Loss Ext v1.0; Gauge Fix v1.0 | v1.3 แก้ 3 conflict (preamble §V, overfull §I-EXCEPTION, PWA-11/12) + Communication Layer §U |
| **Integration Script** | **v1.2** | v1.1, v1.0 | v1.2 template = 12pt inline superset preamble (ไม่ใช่ \input Preamble v3); A2 = full set-diff; On-Ramp step |
| **ZC Preamble** | **v3.1** | v3 (=internally "v3.5") | v3.1 เพิ่ม \physmeaning. ใช้กับ **ZC standalone เท่านั้น** (ไม่ \input เข้า Complete-Edition Parts — §V) |
| **ZC Paper Template** | **v4** | Template_v3, Template (no suffix) | v4 = audience-tier header + On-Ramp slot + inputs Preamble v3.1. **มี template เก่า 2 ไฟล์ — ทั้งคู่ historical** |
| **Lexicon Lock** | **v4** | — | ไม่เปลี่ยน. S_dep/S_ind canonical |
| **Bug Register** | **v2.20** | v2.19, v2.18, v2.17, v2.16, …, v2.1, v2, v1 | **v2.20 = Part P integration audit (July 2026):** BUG-PARTCTR-P (Part P counter {64}→{65}, Part P = LXVI–LXIX, **Part Q opens {69}**), BUG-COUNCIL-ZC129-RESIDUAL (Discovery-Note provenance sentence scrubbed), BUG-INDEX-VOLROW (Part P nav row + longtable) — all RESOLVED same session; OPEN bugs after the ZC150 session append: BUG-BARAMI-COLLISION (MED, carried from ZC149). **v2.19 = scope correction + the ZC141–145 arc.** Scope correction (structural): the v2.17/v2.18 entries had over-recorded full arc content (atomic units, abstracts, gap-topology) for ZC134–140 — that content belongs in the **Index** (which is why the 130+ ordinary papers were never entered here), so the Bug Register now records *defects/scars only*; arc content re-homed to Index v17.24. ZC141–145 error-scars recorded: PM-ZC141-01/-02 + PM-ZC142-01 (probe-malformed/approx-misclassified, killed), PM-ZC143-01 (ℓ₃-tension, NEW), PM-ZC144-01 (substitution-tautology, NEW), PM-ZC145-01 (CLEARED — V21.4 cv≈0.048 sub-Poisson, THM-ZC145-02→Derived). PM-STYLE-ZC141/142 → PWA Note. **BUG-COUNCIL-PARTF → RESOLVED** (Part F scrubbed in place, same filename). **OPEN bugs: NONE.** v2.18 = ZC137–140 arc (now defects-only); v2.17 = ZC134–136 arc (now defects-only; BUG-OVERREAD, PM-CLIFFORD-OUTSIDER-01, PM-NBLM-02). v2.16 = NSTAR relabel self-audit |
| **PWA Note** | **v3 (+PWA-14..24 +TC-01..04 +OBS-GOV-01 +STYLE-01)** | v2, Toolchain Addendum v1 (merged) | **v3 = the ZC141–145 arc + scope-correction session.** +PWA-23 (falsifying-by-the-unstable — the d_s-attractor mirror of scar #9; a lesson carried in practice but never before committed to file), +PWA-24 (probe-malformed — fired twice, ZC141 full-dephasing-certifies-nothing + ZC142 empty-set-as-null), +PWA-OBS-GOV-01 (destroy/generate split at governance level, relocated here from Bug Register — its declared home), +PWA-STYLE-01 (PM-STYLE-ZC141/142 v1 compliance scars), +scars #10 probe-malformed / #11 substitution-tautology (PM-ZC144-01). Earlier: PWA-14 (verify the quantity), PWA-15 (read workstream status table), PWA-16 (identity homes are eras), PWA-17 (GI-tier instrument provenance), PWA-18 (era-tag), PWA-19 (forward-not-inversion), PWA-20 (promote the Discovery Note box), PWA-21 (three clocks can hide as one), PWA-22 (spiral-not-circle; don't import a killed frame), PWA-TC-01..04 |
| **Macro patch (Edition)** | **v17_19** | v17_18, v17_17, v17_16, … | CONSOLIDATED single file; = v17_18 inlined + 31 net-new ZC123–128.10 macros (345 total). Replaces the chain |
| **Complete Edition Index** | **v17.24** | v17.23, v17.22, v17.21, …, v17.19, … | **v17.24 = the ZC141–145 arc registered + the ZC134–145 arc given full zcbox abstract blocks.** Registration: ZC141 The Complex Wall (N_ℐ₃=0 real / >0 complex; GAP-ZC141-01 opened), ZC142 Redistribution Not Creation (no marginal-preserving complexification raises Neg; GAP-ZC141-01 closed, GAP-ZC142-01 opened), ZC143 The Boost Already Runs (γ=cosh t, v=tanh t, dτ/dt=√(1−v²); GAP-ZC134-01 advanced, GAP-ZC143-01 opened), ZC144 Three Faces of One Clock (count/phase/arrow; FIND-ZC144-01 Gift HYP), ZC145 v2 The Single Frame (one per-node rate; THM-ZC145-02 Derived; GAP-ZC143-01 DISSOLVED; V21.4 cv≈0.048). Re-homing: all twelve ZC134–145 papers now carry full zcbox blocks in the new "Part P (deferred volume)" subsection — previously 134–140 were registration-prose only and over-recorded in the Bug Register. Master Open Gaps Registry: GAP-ZC141-01/142-01/143-01 rows; GAP-ZC134-01 advanced; BUG-COUNCIL-PARTF resolved. 74 pp, 0/0/0/0/0 3-pass XeLaTeX. **v17.25 active file = `CRF_Complete_Index_v17_25_BUGFIX_VOLROW.tex`** (Part P volume row LXVI–LXIX + longtable conversion + append-only bugfix note; July 2026). v17.23 = ZC137–140 registered. v17.22 = ZC134–136 registered. v17.19 = Part O volume |
| **Front Matter** | **v1** (NEW) | — | Tier-0 door: What-is-CRF + Map-Not-Reality + Master Notation Key |
| **Genesis Addendum** | v0.10 (draft) | v0.9, v0.8, v0.7, v0.6, v0.5 | ontogenetic origins; draft; v0.10 = +§18.5 FIND-GA04 (co-emergence genealogy: Clifford foundational v1 ∥ ℤ₁₅ later, both from one δ-voting root; "two faces of six" = 3rd instance of the co-emergence species after space∥mind and space∥matter; Gift, Candidate, over-weld ban). v0.9 = +§18.4f conserved-charge lead (J=μ/2). All Candidate, OBS, under over-weld ban |

---

## Complete Edition Parts — สถานะ compile

| Part | Internal Parts | ZC range | รุ่น | Communication Layer |
|---|---|---|---|---|
| **A** | **I–VIII** | early | **v17.16** | **✅ retrofit (minimal: On-Ramp only — narrative Part, no ZC seam; self-contained macros)** |
| **B** | **IX–XIII** | early | **v17.16** | **✅ retrofit (minimal: On-Ramp only — narrative Part, no ZC seam; 20 figures)** |
| **C** | **XIV–XXI** | ZC14–19 | **v17.16** | **✅ retrofit (On-Ramp + 7 Bridge Prose + \physmeaning THM-MC-01; v17_6 patch recovered; 1 placeholder fig)** |
| **D** | **XXIII–XXVI+XIX** | ZC20–30 | **v17.16** | **✅ retrofit (On-Ramp + 11 Bridge Prose + \physmeaning FIND-ZC24-ALPHA-01; stale Part-C header fixed; v17_6 recovered; 1 placeholder fig; XeLaTeX OK)** |
| **E** | **XXVII–XXX** | **ZC31–40** | **v17.16** | **✅ retrofit (seventh; On-Ramp + 10 Bridge Prose + \physmeaning on THM-ZC37-01; macro repoint v17_7→v17_15; On-Ramp placed before TOC-neutralize)** |
| **F** | **XXXI–XXXIV** | **ZC41–44** | **v17.16** | **✅ retrofit (sixth; On-Ramp + 4 Bridge Prose + \physmeaning on THM-ZC41-01; macro repoint inline+absent-v17_7 → v17_15)** |
| **G** | **XXXV–XXXVII** | **ZC45–49** | **v17.16** | **✅ retrofit (fifth; On-Ramp + 5 Bridge Prose + \physmeaning on THM-ZC45-01)** |
| **H** | **XXXVIII–XLIII** | **ZC50–63** | **v17.16** | **✅ retrofit (On-Ramp + Bridge Prose + \physmeaning; +clearpage longtable fix)** |
| **I** | **XLIV–XLVIII** | **ZC64–75** | **v17.16** | **✅ retrofit (stale Part-H header corrected; macro repoint v17_12→v17_15)** |
| **J** | **XLIX–LII** | **ZC76–82** | **v17.16** | **✅ retrofit (7 Bridge Prose; \physmeaning on THM-ZC76-01)** |
| **K** | **LIII–LVI** | **ZC83–87** | **v17.15** | **✅ On-Ramp + Bridge Prose + \physmeaning (PILOT)** |
| **L** | **LVII–LIX** | **ZC88–93** | **v17.16** | **✅ NEW (first v3.7-native): On-Ramp + 6 Bridge Prose + Connection Map; clusters Force-Layer (88–89) + Mind-Layer (90–93); labels namespaced -zcNN; 0 err/0 undefined/0 multiply-defined** |
| **M** | **LX** | **ZC94–106** | **v17.17** | **✅ NEW: single-arc mass sector; On-Ramp + Connection Map (backward-inherit C/D/H/I/L, forward-correct PRED-ZC15-01 & GAP-MC-01, 6 PM scars); fsbox top-up from Preamble v3.1; labels namespaced -zcNN; 88 IDs No-Loss; 113 pp; 0 err/0 undefined/0 multiply-defined/0 overfull>10pt** |
| **N** | **LXI** | **ZC107–122** | **v17.18** | **✅ NEW: quantum structure + floor-block; 3 movements (107–112 dynamics, 113–116 composition, 117–122 floor-block); On-Ramp + Connection Map (backward-inherit K/L/M/B-D, forward-correct BUG-KAPPA→Resolved + GAP-ZC100/101, 8 PM scars); fsbox+predbox top-up; reserved simulator section (3 slots); -zcNN namespaced; 107 IDs No-Loss; 172 pp; 0 err/0 undef/0 multiply-def/0 overfull>10pt** |
| **O** | **LXII–LXV** | **ZC123–128.10** | **v17.19** | **✅ NEW: the σ-provenance closure + the μ-spiral; 17 papers (ZC123, V20.6 Erratum, ZC124–127, ZC128, ZC128.1–128.10), 3 movements + Connection Map; On-Ramp (4-movement) + Connection Map (backward-inherit B/F/K/N, forward-correct σ_post retired + GAP-ZC110-02 closed-by-reframe + GAP-ZC90/91 mis-citation, 6 PM scars); inline superset preamble from Part N; 8 box top-ups (notresultbox/chainbox/damagebox/errbox/hypbox/obsbox/pmbox/rlayerbox) guarded; newunicodechar ✓ map; -zcNN namespaced (180 labels); 126 IDs No-Loss; 162 pp; 0 err/0 undef/0 multiply-def/0 overfull>10pt. ZC129 deferred** |
| **P** | **LXVI–LXIX** | **ZC129–142** | **v17.25** | **✅ NEW: Entanglement-Certification + ℤ₁₅/Lorentz + Complex-Wall arc; 3 movements + Connection Map; On-Ramp Tier-0 + 11 integration-added Bridge Prose (UPG-29); 14 papers verbatim, No-Loss ID-verified; active file `CRF_Complete_v17_25_Part_P_BUGFIX_PARTCTR_COUNCIL.tex` (BUG-PARTCTR-P {64}→{65} + council-residual scrub); 173 pp; 0 err/0 undef/0 multiply-def/0 missing-char, 4 overfull >10pt in verbatim equations (§I-EXCEPTION)** |

> **Communication-Layer retrofit status: COMPLETE.** All Parts **A–P = ✅ done (A–K v17.16/v17.15; L v17.16; M v17.17; N v17.18; O v17.19 new)**. Parts C–K carry the full layer (On-Ramp + Bridge Prose + \physmeaning); Parts A–B carry the minimal layer (On-Ramp only — narrative Parts with no ZC seam, per Style Guide §31.7). The retrofit programme that began with the Part K pilot is finished for the whole edition.

---

## อ่านอะไรก่อนเริ่มงาน (by task type)

**ทุกงาน (operational):**
- ไฟล์นี้ (Governance Manifest) — รู้ว่าอะไร ACTIVE
- `CRF_Reference_LexiconLock_v4.md`
- `CRF_PWA_Scattered_Knowledge_Note_v2.md` (PWA-1..18 + PWA-TC-01..04)
- current `CRF_Complete_Index` (v17.18)

**เขียน ZC standalone paper ใหม่:**
- เพิ่ม: `CRF_ZC_Paper_Template_v4.tex` (คัดลอกเริ่มงาน) + `CRF_ZC_Preamble_v3_1.tex`
- `CRF_Style_Guide_v3_7.md`

**FORM-2LAYER (mandatory before finalizing any ZC paper) — added July 2026.**
Template compliance is TWO layers, both checked against **opened model files,
not memory** (PWA-4):
1. **Section ORDER** per the ZC148/ZC154 skeleton (Background [+physmeaning,
   Discovery Origin subsection, Pre-Work openqbox] -> FIND/OBS boxes each with
   physmeaning -> Scars pmbox -> Direct Derivation Chain -> Master Status Table
   -> Atomic Registry -> R-Layer Note -> Provenance section* + genealogybox +
   Numerical-recap keybox -> Closing Sentence).
2. **INTERNAL format** of the three canonical sections, each against the
   ZC149/ZC154 model: **Direct Derivation Chain** (intro prose OUTSIDE the box +
   arrow-array with annotations + "Reading" paragraph); **Atomic Registry**
   (full ID/Description/Status table + "Used verbatim (not re-derived)" +
   "No duplicate atomic units found"); **R-Layer Note** (unit/R-layer/Cost-T/
   Source table + "Key R-layer remark").
Passing layer (1) alone is the recorded failure mode — the ZC150/151 v1->v2
form-scar family (PM-ZC150-03/PM-ZC151-03, and the ZC154/ZC155 papers built
to this rule from the start). This rule governs paper-writing; it is recorded
here (Manifest), not in the Bug Register.

*Note: the read-order pointers above were stale and are now **refreshed**
(July 2026, Part Q/R assembly). Current ACTIVE versions: **PWA Note v3.1**,
**Index v17.27**, **Style Guide v3.8**, **Bug Register v2.23**, **macro patch
v17_27 (consolidated)**, **Complete Edition Parts A–R**. If a pointer anywhere
in this file still names an older version, the table of ACTIVE versions wins.*

**Upgrade Complete Edition (Part ใหม่):**
- เพิ่ม: `CRF_Complete_Edition_Upgrade_Protocol_v1_3.md` + `CRF_Integration_Execution_Script_v1_2.md`
- Previous Part `.tex` (เป็น source ของ inline superset preamble — §V)
- macro patch ล่าสุด

---

## เหตุผลที่มีไฟล์นี้ (PWA note)

ก่อน June 2026 project มีไฟล์ governance ซ้อนรุ่นกันหลายคู่ (v1.2/v1.3, v3.5/v3.6,v3.7 template 2 ไฟล์) โดยไม่มีบัญชีกลาง → เสี่ยงหยิบผิดรุ่น. นี่เป็น PWA pattern (confusion จากของซ้อนรุ่น). Manifest นี้คือ single source of truth ของสถานะ — แก้ที่ต้นเหตุ ไม่ patch ทีละจุด (PWA-DOWNSTREAM).

*Governance Manifest v1 — June 2026 (**Governance-sync session**: Index v17.24 [ZC141–145 registered + ZC134–145 zcbox re-homing, Part P deferred-volume subsection]; Bug Register v2.19 [scope correction — defects/scars only; BUG-COUNCIL-PARTF RESOLVED; OPEN bugs NONE]; PWA Note v3 [+PWA-23/24/OBS-GOV-01/STYLE-01 + scars #10/#11]; GAP-ZC141-01 closed, GAP-ZC142-01 opened, GAP-ZC143-01 dissolved, GAP-ZC134-01 advanced. Part P assembly = next session. Prior: Part O session → Edition v17.19; macro patch v17_19 (345); Edition A–O; ZC129 deferred)*

---

## มาตรฐานการอัพเดท Index (INTERIM STANDARD — INDEX-STD v1, July 2026)

> **สถานะ:** มาตรฐานชั่วคราว ตั้งขึ้นหลังการ audit ที่ Part Q/R assembly พบว่า Index
> หยุดทำหน้าที่เป็นแผนที่ไปแล้ว (BUG-INDEX-COVERAGE). ให้ใช้กฎชุดนี้กับการอัพเดท Index
> ทุกครั้ง จนกว่าจะมีมาตรฐานถาวรมาแทน.

### ทำไมต้องมีกฎชุดนี้ (สาเหตุที่แท้จริง)

Index รุ่น v17.25 มีสภาพดังนี้ตอนถูกตรวจ:

- มี `zcbox` ให้ paper แค่ **75 จาก 167 ฉบับ** — ที่หายรวมถึง **ZC1–13 (รากฐาน)**
- **Part K, M, N, P ไม่มี `\section` เลย** ทั้งที่แถวในตาราง volume มีครบ — คือ *ส่ง Part
  ออกไปแล้ว แต่มองไม่เห็นในสารบัญ*
- abstract ยังเขียนว่า *"twelve compiled parts (A–L)"*
- Master Open Gaps Registry ยังพาดหัว *"v17.6 → v17.18"*
- footer ยังสัญญาว่า *"Part Q (forthcoming) — ZC129–ZC145"* (ผิดช่วงด้วย)

**นี่ไม่ใช่ความสะเพร่า** — มันคือสิ่งที่เกิดขึ้นเสมอเมื่อ *เขียนมือ* ดูแลคลัง 167 ฉบับ
เขียนมือตามไม่ทันตั้งแต่ประมาณ ZC90 แล้ว. กฎด้านล่างจึงไม่ได้แก้ที่ "ให้ขยันขึ้น" แต่แก้ที่
**โครงสร้าง**.

### กฎข้อที่ 1 — Index มีสองชั้น อย่าปนกัน

| ชั้น | ใคร maintain | เนื้อหา |
|---|---|---|
| **Instrument Layer** | **สคริปต์เท่านั้น** (`crf_index_gen.py`) | Master Paper Ledger, Atomic Status Ledger, Gap Lifecycle Ledger |
| **Narrative Layer** | **คนเขียน** | Volume Abstract, Contents Map, zcbox 83 ตัวเดิม, How-to-Use, Quick-Reference |

- **ห้ามแก้ Instrument Layer ด้วยมือเด็ดขาด** — แก้ไปก็ถูกทับตอน regenerate
  และการเขียนมือคือสาเหตุของปัญหาตั้งแต่แรก
- **ห้าม generate Narrative Layer** — prose ต้องมาจากคน (voice ของผู้วิจัย)
- ถ้าเลขใน Instrument ขัดกับ prose ใน Narrative → **Instrument ถูก** (มันอ่านจาก source)
  แล้วให้ไปแก้ prose

### กฎข้อที่ 2 — ห้ามขยาย zcbox ต่อ

`zcbox` 83 ตัวที่มีอยู่ **เก็บไว้ทั้งหมด** (No-Loss — เป็นงานมือที่มีคุณค่า)
แต่ **อย่าเขียนเพิ่มอีก**. paper ใหม่ลงที่ **Master Paper Ledger** (1 แถว, generate เอง).

เหตุผล: zcbox ยาว 5–10 บรรทัด/ฉบับ × 167 = prose เขียนมือ 1,500+ บรรทัด → รอบหน้าก็ลืมอีก.
Ledger 1 บรรทัด/ฉบับ = ตารางเดียว, ไม่มีวัน stale.

### กฎข้อที่ 3 — ทุก Part ต้องมีทั้ง "แถว" และ "section"

บทเรียนจาก K/M/N/P: **มีแถวในตาราง volume ไม่พอ**. เวลาเพิ่ม Part ใหม่ ต้องครบ **สามที่**:

1. แถวใน Master Navigation Table (Part / Roman / ZC-range / สรุป / version)
2. `\section{Part X — …}` + `volumebox` Volume Abstract
3. อยู่ใน Master Paper Ledger (ได้เองจากการ regenerate)

**เช็คก่อนปิดงานทุกครั้ง:** `grep -c '\section{Part' index.tex` ต้องเท่ากับจำนวน Part ที่ ship แล้ว

### กฎข้อที่ 4 — สิ่งที่ "มักลืม" (checklist บังคับ)

รันทุกครั้งที่อัพเดท Index:

- [ ] `\title` / `\date` / abstract — เลข version ตรงกับของจริงไหม
- [ ] abstract บอกจำนวน Part ถูกไหม (*"eighteen compiled parts (A–R)"* ไม่ใช่ *"twelve (A–L)"*)
- [ ] footer/"forthcoming" — ยังพูดถึง Part ที่ทำเสร็จไปแล้วหรือเปล่า
- [ ] Master Open Gaps Registry — พาดหัวช่วง version ตรงไหม
- [ ] Quick-Reference Pack — ยังตรึงอยู่ที่ version เก่าไหม
- [ ] Volume Row ของ Part ใหม่ — เพิ่มแล้วหรือยัง
- [ ] `\section` ของ Part ใหม่ — เพิ่มแล้วหรือยัง (กฎข้อ 3)
- [ ] regenerate Instrument Layer แล้วหรือยัง
- [ ] compile 3-pass XeLaTeX → 0/0/0/0

### กฎข้อที่ 5 — Gap verdict: **ห้ามให้เครื่องเดา**

(จาก BUG-GAP-VERDICT-UNDERIVABLE)

Gap Lifecycle Ledger จะ mark gap ส่วนใหญ่เป็น **UNRATIFIED**. ต้องเข้าใจให้ตรงกัน:

> **UNRATIFIED ≠ OPEN**
> UNRATIFIED แปลว่า *"source ไม่ได้ระบุ verdict ในรูปแบบที่เครื่องตรวจได้"*
> **ไม่ได้** แปลว่า gap นั้นยังเปิดอยู่

ทำไมไม่ให้เครื่องเดา — ลองมาแล้ว 3 วิธี **ผิดทั้ง 3**:

| วิธี | ผลที่ได้ | ความจริง |
|---|---|---|
| last-mention-wins | GAP-ZC131-01 "ปิดโดย ZC155" | ปิดโดย **ZC132** (ZC155 แค่*อ้างถึง*) |
| first-mention-wins | GAP-ZC131-01 "ปิดโดย ZC129" | ZC129 **เก่ากว่า gap เองด้วยซ้ำ** |
| parse ตาราง verdict | เจอแค่ **5 จาก 72** gaps | Part ต่างกันเขียน verdict ไม่ตรงกันก็มี |

**หลักการ:** `CLOSED` ผิด ๆ ใน index **แย่กว่า** `UNRATIFIED` ที่ซื่อสัตย์ —
เพราะมันไป *ปิดคำถามที่ยังเป็นเป็นอยู่* อย่างเงียบ ๆ.
**คนเป็นคน ratify เครื่องไม่เดา.**

**ทางแก้ระยะยาว (รอผู้วิจัยตัดสิน):** ให้ทุก Part เขียน verdict row บรรทัดเดียวใน
Forward Corrections — `GAP-x & CLOSED|REFRAMED|DISSOLVED|RETIRED & by ZCnn` —
แล้ว ledger จะ derive ได้ครบทันที

### กฎข้อที่ 6 — CRF ปิด gap ได้ 4 แบบ อย่าเหมารวมเป็นแบบเดียว

| verdict | ความหมาย | ตัวอย่าง |
|---|---|---|
| **CLOSED** | ตอบคำถามได้แล้ว | GAP-ZC164-01 ← ZC165 |
| **REFRAMED** | คำถามถูกตั้งใหม่ ไม่ใช่ตอบ | GAP-ZC116-01(a) ← ZC156 |
| **DISSOLVED** | คำถามตั้งผิด (ill-posed) | GAP-ZC143-01 ← ZC145 |
| **RETIRED** | ถูกแทนที่ด้วยคำถามที่ดีกว่า | GAP-ZC157-01 → GAP-ZC159-01 |

การเขียนว่า "closed" ทั้ง 4 กรณี = **ทำลายข้อมูล** เพราะ DISSOLVED กับ CLOSED
บอกคนละเรื่องกันโดยสิ้นเชิงเกี่ยวกับสุขภาพของ framework

### วิธีรัน

```bash
python3 crf_index_gen.py \
  --parts <ไดเรกทอรีที่มี Part .tex ทุกไฟล์> \
  --zc <ไดเรกทอรี ZC standalone> [<เพิ่มได้อีก>] \
  --index <Index ฉบับปัจจุบัน>   # ใช้ดึง title เก่าที่เขียนมือไว้ (No-Loss)
  --out <ไดเรกทอรีผลลัพธ์>
```
แล้ว paste `index_registry_blocks.tex` ทับ Instrument Layer เดิม

**ข้อควรระวังของตัวสคริปต์เอง:**
- มันหา home Part ของ paper จาก **น้ำหนักการประกาศ atomic unit** (Part ที่ประกาศ unit
  ของ paper นั้นเยอะสุด = บ้านจริง) ไม่ใช่จาก version ล่าสุด — เพราะ Part ใหม่ที่แค่
  *อ้างถึง* ZC151 หนึ่งครั้ง เคยแย่งความเป็นเจ้าของไปจาก Part Q มาแล้ว
- paper 11 ฉบับยังไม่มี title (`--`) เพราะไม่มีใน source ไหนเลย — สคริปต์รายงานตรง ๆ
  **ไม่แต่งขึ้นมาเอง**
- 32 papers (ZC1–63 ยุคแรก) ยังไม่มี atomic ID → หา Part ไม่ได้จาก unit ต้องพึ่ง
  Volume Row table เป็น fallback

