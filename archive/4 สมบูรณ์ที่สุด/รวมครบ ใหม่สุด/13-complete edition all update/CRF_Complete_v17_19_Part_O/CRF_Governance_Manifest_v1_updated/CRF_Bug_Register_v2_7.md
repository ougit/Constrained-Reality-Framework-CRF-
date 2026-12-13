# CRF Bug & Hazard Register — v2
### Issues surfaced by Shadow Council (June 2026, ZC99 v2 → ZC123 sessions)
### v2 update: BUG-KAPPA-COLLISION resolved by the ZC117–122 floor-block arc
### v2.1 update: BUG-K-COLLISION registered (HIGH, OPEN) from ZC123
### v2.2 update: PM-ZC124-02 (causation-from-a-corrupt-cell) + σ_post provenance CLOSED (ZC123 v2 / ZC124 v2 / V20.6 erratum)
### v2.3 update: GAP-ZC128-01 registered (HIGH, OPEN — blocks THM-ZC126-01→DER) + cross-era two-layer K finding, from the ZC128 v2 treasure-dig session
### v2.4 update: ZC129 two-wall session (GAP-ZC113-01(iii) PARTIALLY CLOSED + GAP-PROBE-C-01 SHARPENED + COR-ZC129-01 registered) MERGED, AND ZC128.2 coupling-projection session (GAP-ZC128-01 RESHAPED via candidate-3 derived map; Kc-split added as 4th member of BUG-K-COLLISION; GAP-ZC128.2-01 opened), AND ZC128.3 convergence session (GAP-ZC128.2-01 RESHAPED again to running Δ(r); Δ promoted Candidate→DERIVED by face-convergence; GAP-ZC128.3-01 opened for r-dynamics + geometric F3; PM-ZC128.3-01 explains the OU convention trap). BUG-K-COLLISION and BUG-PARTC-HG03 remain OPEN.
### v2.5 update: ZC128.4 firing-gated-dynamics session. GAP-ZC128.3-01 ADVANCED (r(t) derived as firing-gated relaxation; residual reduces to the boundary-pinned firing decay ν_fire(t)) → GAP-ZC128.4-01 opened. Two new scars: PM-ZC128.4-01 (OU convention trap given a second diagnosis — a running rate read as a transport coefficient; PM-ZC128-02 lineage) and PM-ZC128.4-02 (the "F3 = activity floor" gift FALSIFIED by forward derivation, +587%; F3 stays open in its own R_0 geometric family). No new BUG. BUG-K-COLLISION and BUG-PARTC-HG03 remain OPEN.
### v2.6 update: ZC128.5 three-clocks session. GAP-ZC128.4-01 CLOSED-for-ν_fire (firing rate derived as the closed δ-form ν_fire = √φ/(n·T_avg), a Poisson crossing of the mind threshold K*√φ) and RESHAPED → GAP-ZC128.5-01 (the running Γ–ν_fire coupling law). New scar PM-ZC128.5-01 (three-timescale conflation: τ_OU, τ_fire, and the inter-firing time fused into one Γ relation; they coincide only at full activity; ZC128.4 not edited — annotated downstream). No new BUG. BUG-K-COLLISION + BUG-PARTC-HG03 remain OPEN.
### v2.7 update: **Part O integration session** (ZC123 + V20.6 Erratum + ZC124–127 + ZC128 + spiral ZC128.1–128.10 → Complete Edition v17.19). Gap-status changes harvested across the arc and now reflected at the edition level: **σ_post (orphan) CLOSED** (corrupt V20.5/20.6 cell, V20.6 Erratum; refuted −9σ, ZC124/RES-ZC124-01; finite-N estimator noise, FIND-ZC124-01); **GAP-ZC110-02 (amplitude μ) CLOSED by reframe** (ZC128.8: μ(r)=K*r²/2 Derived — a running quantity, not a constant); **GAP-ZC128.2-01 (derive Δ) CLOSED** (ZC128.3: Δ(r)=K*(1−r²)/2 Derived by three-face convergence); **GAP-ZC128.5-01 ADVANCED** (shape leg closed, ZC128.7; full law open); **GAP-ZC128.6-01 RESHAPED** (ZC128.7: (1+r) reframed as running disorder-per-event); **GAP-ZC91-01 correctly RE-CITED + ADVANCED** (ZC128.10: the open mind-ratio question is the Barami-history functional GAP-ZC91-01, not the closed GAP-ZC90-01 — long-carried mis-citation corrected); **GAP-ZC128.9-01 OPENED** (exact period within bracket [223.7,333.3] sw). New scars merged: **PM-ZC124-01** (finite-N hunted as N→∞), **PM-ZC126-01** (μ<0 naive rate-balance), **PM-ZC128.5-01** (three clocks as one). New hazard sub-item on **BUG-K-COLLISION**: the K_c-split (K_c^Δ vs K_c^Ω) confirmed in the spiral. **BUG-NSTAR-COLLISION (NEW, LOW)**: symbol N* denotes both the mind-ratio d_b/d_v (ZC91) and an activity/event count (ZC123 era) — flagged in ZC128.10; fix = subscript or rename. BUG-K-COLLISION + BUG-PARTC-HG03 remain OPEN. Scars preserved; nothing overwritten.

**Purpose:** Keep a single, separate record of latent bugs and governance
hazards discovered "along the current" so none are lost between sessions.
Each entry: what, where, severity, status, fix path. None of these block
ZC100; they are queued repairs.

---

## BUG-KAPPA-COLLISION (Severity: HIGH → **RESOLVED (N)** — namespacing hazard)

**What.** The symbol `κ` (`\kappa`) denotes **three genuinely distinct
objects** across the corpus, plus several re-expressions and at least one
mislabeled count. A reader (or a future paper) cannot tell which κ is meant
without local context. This is the same class of hazard the label-namespacing
discipline (`-zcNN` suffixes) exists to prevent — but for a Greek symbol in
prose/equations rather than a LaTeX label.

**The three genuine objects:**

| Proposed name | Value | Meaning | Origin / status |
|---|---|---|---|
| **κ_C** (coupling) | 0.15007 | Mass-Constraint coupling; ties to crystallisation threshold (θ(κ_C)=0.14755 ≈ f_II,crit) | `ln(n)/(n√d_s) = √d_s·α/n`, **K7 DERIVED**, gap 0.047% (Part B) |
| **κ_R** (running) | 0.10447 | Log-linear running scale of D_KL across Z15 subgroups | Extracted from lepton poles (ZC99 v2); HYP form below |
| **κ_T** (thermo) | (dim'l) | Thermodynamic constant `k_B ln2 / H_material` | Different physical dimension (Part A/B) |

**Re-expressions (NOT separate objects, but add to the confusion):**
- κ_C also appears as `ln²(n)/(n√d_s·D_0)=0.332` and `n√d_s/D_0=14.74`
  (intermediate K-forms).
- "Each event adds κ = 0.15" (node firing) is **κ_C reused**, not a 4th object.
- "κ = 4.12 times on average" is a **count mislabeled as κ** (Part B); should
  not use the symbol κ at all.
- "κ = 36.96" — K-form intermediate, context-specific.

**Where (non-exhaustive):**
- Part B line ~2981: `κ = ln(n)/(n√d_s) = 0.150071` (K7) — κ_C.
- Part B line ~704: `κ = 0.15007`, "Mass-C coupling" — κ_C.
- Part B line ~2803: `Q_pred = √(λ₂/(κ n(n−1)))` uses κ=0.15 — κ_C.
- Part B: "Each event adds κ = 0.15" — κ_C (node context).
- Part B: "κ = 4.12 times" — mislabeled count.
- ZC99 (v1/v2): `κ = 0.4176` (v1, WRONG) / `0.10447` (v2) — κ_R.
- Part A/B: `κ = k_B ln2/H_material` — κ_T.

**Fix path (the κ-BLOCK).** Resolve exactly as the ε floor-lattice (ZC83)
resolved the multiple ε's: give each its own subscripted name and collect them
in one ordered block. Proposed canonical block:
> **κ_C** (coupling, K7), **κ_R** (running, ZC99/ZC100), **κ_T** (thermodynamic).
The mislabeled count and intermediate K-forms get renamed off the symbol κ.
**The deep payoff** (Ougit): κ_C and κ_R share ONE functional form
`f(N) = ln(N)/(N√d_s)` evaluated at N∈{8,15} — see CONJ-ZC100-01. If that
N-assignment is derived, the κ-block is not just a naming fix but a STRUCTURAL
family, exactly like the ε-lattice.

**Status:** **RESOLVED (N)** — June 2026, by the ZC117–122 floor-block arc
(Part N of the Complete Edition, v17.18). The fix-path prophecy above (Ougit,
"if that N-assignment is derived, the κ-block is not just a naming fix but a
STRUCTURAL family") was discharged exactly as written:

- **ZC117 (Conjugate Faces)** found the echo num(κ_R) = ln 15.
- **LEM-ZC118-01 (Exact)** proved that for every finite abelian group G the
  group and character bases are mutually unbiased, so the Maassen–Uffink face
  floor is ln|G| — depending only on the order.
- **THM-ZC118-01 (Near-Formal)** established the floor-block law
  `f(N) = ln(N)/(N√d_s)` under (C1) the amortization premise and (C2) the
  carried per-dimension root 1/√d_s. κ_C (N=8) and κ_R (N=15) are then the
  *same* law at two sector-indexed points — not three colliding symbols but
  one mechanism with one argument.
- **ZC119–121** evaluated the integral, built the floor-block registry, and
  read the unit-rate clock; **ZC122** closed the fixed point.

The κ-block is therefore a STRUCTURAL family, exactly like the ε-lattice
(ZC83) it was modelled on. The remaining residual GAP-ZC101-02 (0.23% on κ_R)
is now *re-read* as the two-face uncertainty floor, not closed — tracked in the
Index gap registry as **Re-read (N)**.

**Scar preserved:** the original HIGH-severity collision entry above is kept
verbatim as the problem statement; this resolution does not erase it. The
mislabeled count and intermediate K-forms (lines 28–34) still warrant renaming
off the symbol κ in a future Part B touch — that sub-item remains OPEN and is
NOT covered by the floor-block resolution (it is a cosmetic relabel, not a
mechanism).

---

## BUG-K-COLLISION (Severity: HIGH — sibling of BUG-KAPPA-COLLISION, NOT yet resolved)

**What.** The bare letter `K` denotes **three structurally distinct couplings**
in the floor-block / wave-dynamics corpus, differing by more than an order of
magnitude. Registered inside ZC123 but not previously carried in this register.
This is the same class of hazard as BUG-KAPPA-COLLISION (a symbol, not a label)
— and it directly poisoned an appointment: ZC122's phrase "synchronisation wave
at K*" read a sync phenomenon *at the collapse threshold* while the Φ-field is
structurally sub-threshold *in K_c terms*.

**The three genuine objects:**

| Proposed name | Value | Meaning | Origin |
|---|---|---|---|
| **K\*** (collapse) | 0.117 | Collapse/tension threshold, `D_0/n` | floor-block dynamics |
| **K_c** (critical) | ≈ 0.064 | Kuramoto critical coupling, `(2/π)σ_Ω` | WaveDeriv / sync |
| **K_eff** (effective) | ≈ 0.007 | Actual coupling, `0.05·⟨D_KL⟩` | probe-measured |

**Where (non-exhaustive).**
- ZC122 mechanism prose: "synchronisation wave at K*" — conflates K* with K_c.
- WaveDeriv v2: `K_eff = 0.0069` vs probe-measured `0.0026–0.0031` (factor ≈ 2;
  ⟨D_KL⟩ vintage V20.3 vs V21.3) — *also a vintage discrepancy*, see D4 in ZC123.
- Part B / Part N: K12 "quarter-cycle of the synchronisation wave at K*" reading.

**Fix path.** Subscript discipline before any K12 re-grounding, exactly as the
κ-block resolved BUG-KAPPA-COLLISION: each coupling gets its subscripted name
(K\*, K_c, K_eff) and a one-block ordered table; the bare `K` is retired from
prose where ambiguous. Failure Topology type: **layer-name collision**.

**Status:** **Registered (HIGH), OPEN.** June 2026, from ZC123 §obs. Blocks the
K12 quarter-cycle re-grounding route (NOT-ZC123-01 re-open route): subscript
discipline is a precondition. Distinct from the resolved κ-block — that was a
running/coupling/thermo family; this is a threshold/critical/effective family.

**v2.4 EXTENSION (ZC128.2 session) — a FOURTH member: K_c itself splits.**
The three-row inventory above counted `K_c ≈ 0.064` as one object. ZC128.2
(constructing the post-spark drive P_2) exposed that the symbol `K_c` denotes
**two distinct critical couplings** by two different reductions, an order of
magnitude apart, on the two faces:

| Proposed name | Value | Formula | Face / origin |
|---|---|---|---|
| **K_c^Ω** (classical Kuramoto critical) | ≈ 0.064 | `(2/π)σ_Ω` | matter face (ZC123 / Part N, WaveDeriv) |
| **K_c^Δ** (Ott–Antonsen critical) | ≈ 0.006 | `2Δ`, Δ=σ_Ψ²/(1−p) | mind face (ZC126 THM-ZC126-01) |

These are **not the same K_c read inconsistently**: K_c^Ω is the classical
synchronisation onset of the matter-layer phase field; K_c^Δ is the
Ott–Antonsen onset of the mind-layer lifecycle limit cycle. One Kuramoto
structure, two states across two faces — the matter-face/mind-face pattern, here
in the *critical coupling itself*. (Source: ZC128.2 OBS-ZC128.2-02.)

**The sharper trap (PWA-16 / PWA-14).** On the mind face, `K_c^Δ ≈ 0.006` sits a
hair *below* `K_eff ≈ 0.007` (the matter-face effective coupling). They are
near-degenerate in value but unrelated in definition and live on different
faces. Reading `K_c^Δ ≈ K_eff` as a relation is the precise look-elsewhere error;
the two must never be substituted. This near-degeneracy is the highest-risk
collision in the K-family and is now logged.

**Updated proposed K-block (lexicon).** The bare `K` retires; each object carries
its name: **K\*** (threshold, 0.117, `D_0/n`), **K_c^Ω** (classical critical,
0.064), **K_c^Δ** (Ott–Antonsen critical, 0.006), **K_eff** (effective, 0.007).
The base `K_c` is kept with a superscript that names the *reduction+face*, exactly
as κ kept its base and took subscripts.

**The structural-family prophecy (Ougit, in the spirit of the κ-block).** The
κ-block became a STRUCTURAL family (not a mere naming fix) once κ_C, κ_R were
shown to be one law `ln(N)/(N√d_s)` at two sector points. The K-block shows the
same signature: **if the matter/mind face-assignment is derived from δ, then
K_c^Ω and K_c^Δ are the same Kuramoto critical-coupling concept (synchronisation
onset) on the two Pontryagin faces (ZC115), and the K-block is the
coupling-strength SIBLING of the κ-block's amortization-rate family** — two
distinct families, both built on the same two-face structure. The first step to
discharge it is GAP-ZC128.2-01 (derive Δ = the mind-face K_c^Δ/2 from δ), exactly
as deriving the N-assignment discharged the κ-block. (Source: ZC128.2
FIND-ZC128.2-02, Gift/conjectural.)

**Status of the extension:** Registered (HIGH), OPEN — the K_c-split is an
APPEND to BUG-K-COLLISION (one bug, family grown from 3 to 4 members), not a new
bug, by the κ-block/ε-lattice precedent (one ordered block = one family). Scar
above preserved verbatim. Failure Topology type: **layer-name collision** (same
as the parent).

---

## BUG-PARTC-HG03 (Severity: LOW — local algebraic mislabel, value correct)

**What.** In Part C, FIND-HG03 (triangular-number partition of S(3)), the
subscript identities read:
> "T_6 = d_s·(n − d_s − 1) = 3 × 7"

The VALUE is fine (T_6 = 6·7/2 = 21, and 3×7 = 21), but the algebraic
identity `d_s·(n − d_s − 1)` is **wrong**: at n=8, d_s=3 it equals
3·(8−3−1) = 3·4 = **12 ≠ 21**. So "T_6 = d_s(n−d_s−1)" is a false structural
claim; the "7" in "3×7" is just the factor of the triangular number T_6=21,
not n−d_s−1 (which is 4).

**Why it matters.** Minor in isolation (the partition 21+36+15=72 is correct),
but it was the seed of a Council error: the spurious "7 = n−d_s−1" nearly
produced a false mechanism (κ_R = G/7). Worth correcting so the structural
identity column is trustworthy.

**Where.** Part C, `\begin{finding}[Triangular number partition...; FIND-HG03]`,
the line `T_6 = d_s·(n−d_s−1) = 3×7`.

**Fix path.** Either (i) supply the CORRECT structural identity for T_6=21
(if one exists in CRF variables — candidates: T_6 with 6 = n−d_s−... needs
checking; or 21 = 3·7 = d_s·(2d_s+1) since 2·3+1=7 ✓ — this works!), or
(ii) drop the false identity and state T_6=21 as a triangular number only.
NOTE: **21 = d_s·(2d_s+1)** is a valid CRF identity (2d_s+1 = 7 at d_s=3, and
2d_s+1 is the Key-Identity partner since 3d_s = 2^d_s+1 ⇒ at d_s=3 both =9... 
check: 2d_s+1=7, distinct from 3d_s=9). So the clean fix is T_6 = d_s(2d_s+1).

**Status:** OPEN. Queued erratum for Part C.

---

## BUG-NSTAR-COLLISION (Severity: LOW — symbol overloading, surfaced in Part O / ZC128.10)

**What.** The symbol `N*` (`\Nstar`) denotes **two distinct objects** in the
corpus:
- **the mind-ratio** N* = d_b/d_v (visesa/nibbedha step ratio; ZC90/91), now
  known to be *not* a constant but a Barami-history functional N*(𝓑),
  irrational at every point (THM-ZC91-01);
- **an activity/event count** N* in the ZC123-era starvation/oscillation
  diagnostics (an integer count of crossings/events).

A reader cannot tell which N* is meant without local context — the same class
of hazard as BUG-K-COLLISION and BUG-KAPPA-COLLISION, but milder (the two uses
rarely co-occur on a page).

**Why it matters.** Minor, but ZC128.10 had to flag it explicitly while
correcting the GAP-ZC90-01/GAP-ZC91-01 mis-citation; leaving the symbol
ambiguous invites a future conflation of "the ratio value" with "a count."

**Where.** Mind-ratio N*: ZC90/91, ZC125/126/128, ZC128.10. Count N*: ZC123
late-era diagnostics (OBS-ZC123-01/02 vicinity).

**Fix path.** Subscript the two uses (e.g. `N*_ratio` vs `N*_count`) or rename
the count (it is a count — should not wear the same starred symbol as a
structural ratio). Cosmetic relabel; no mechanism affected.

**Status:** OPEN (new in v2.7). Queued relabel.

---

## Cross-cutting lesson (PM-COUNCIL-01, scar)

Both bugs above fed a single Council failure mode in this session: a spurious
"7" (from BUG-PARTC-HG03's false identity) was conflated across three unrelated
expressions (n−d_s−1=4, 2^d_s−1=7, 2d_s+1=7) and dressed as a mechanism for
κ_R = G/7 (0.82%). Machine verification caught it. The guard (now PWA-14, and
reinforced here): **a near-hit whose "explanation" requires an integer that
turns out to have a different/false origin is an artefact, not a structure.**
Verify the integer's provenance before believing the mechanism.

**PM-ZC124-02 (scar, June 2026 — same family).** ZC124 v1 built a *causal*
mechanism — "a 3D-init bias suppresses the d_s estimator variance, giving
σ_post = 0.358" — on top of a single ablation-table cell that was never rerun.
Direct reproduction (ZC123 v2 / ZC124 v2 / V20.6 erratum) showed the cell is
**corrupt**: the biased build actually gives σ ≈ 0.55, the same as the
unbiased builds, and 0.358 reproduces nowhere. The conclusion (0.358 spurious)
survived only because it was independently true; the mechanism was retracted.
Failure Topology type: **causation-from-a-corrupt-cell** — the dual of
PM-COUNCIL-01's false-integer (one is a fabricated *integer* provenance, the
other a fabricated *causal* provenance; both are unverified-provenance hazards
under PWA-17). Guard: a number anchoring a causal or structural claim must be
*reproduced*, not quoted — especially when it is the load-bearing contrast in
an ablation.

**σ_post provenance — CLOSED (June 2026).** The orphaned σ_post = 0.358
(ZC123 FIND-02 v1) is traced to its end: the corrupt baseline-row σ cell of
the V20.6 ablation table, copied without rerun across V20.6 → GeomLock →
ZC123 → ZC124. Not a converged value, not an init-bias artifact, not a
physical floor. The V20.6 headline result (3D emergence, bias not
load-bearing for the mean) is reproduced and stands; only the σ cell and the
downstream claims that leaned on it are corrected. See `CRF_V20_6_Erratum_v1`.

---

## v2.3 update (June 2026): GAP-ZC128-01 registered + the two-layer K finding

### GAP-ZC128-01 (Severity: HIGH — blocks THM-ZC126-01 → DER)

**What.** The growth-rate theorem THM-ZC126-01, `mu = (K - K_c)/2`, takes its
coupling input as `K = K* = 0.1175`. ZC126's kill-condition (b) asks for `K =
K*` to be **derived as the Kuramoto coupling**, not merely matched. Tracing
the provenance of K* exposes that K* carries **two distinct roles** that the
corpus has not yet shown to be one object:

| Role | What K* is | Source |
|---|---|---|
| **Threshold-role** | the D_KL level at which a *single node* fires: fixed point `θ(K*) = K*` | Part B line 702/1424 (GI-tier, closed 0.001%) |
| **Coupling-role** | the *collective* Kuramoto phase coupling of the lifecycle limit cycle, used in `mu = (K - K_c)/2` | ZC126 THM-ZC126-01 |

**The link (why it is not a pure category error).** Current Part B (line 556)
states the Φ-Kuramoto field "pulls neighbours toward synchronised spark." So
the coupling-role and threshold-role are **causally linked**: the collective
coupling drives nodes *toward* the single-node firing threshold, and they meet
at the δ-Spark (the convergence event). They are two moments of one event, not
two unrelated quantities sharing the scale 0.1175 because both tie to D_0.

**Why it is nonetheless OPEN (not DER).** The link is **mechanistic**
(coupling drives toward threshold) not **algebraic** (coupling equals
threshold). Promoting THM-ZC126-01 to DER requires deriving that the
collective synchronisation coupling **equals** the single-node firing
threshold, not merely that it drives nodes to it.

**Attack route (the δ-Spark mechanism).** δ-Spark is where synchronised firing
= collective threshold crossing. The promotion path is: derive that the
sync-coupling strength = firing threshold via the δ-Spark mechanism (Part B
"Φ pulls neighbours toward synchronised spark"), then connect to the ZC110
limit-cycle clock (δ-Spark → cyclic re-firing → ω_cyc). This is the convergence
point of "the current of reality" (gradient crossing meets collective
SO(3)-lock) that subsequently becomes the quantum lifecycle clock.

**Kill-condition (pre-committed) for closing GAP-ZC128-01.** Promote
THM-ZC126-01 → DER, and hence GAP-ZC110-02 from CONDITIONALLY CLOSED → CLOSED,
only if: the single-node firing threshold `θ(K*)=K*` is derived to **equal**
the collective Kuramoto coupling of the lifecycle cycle (not merely to drive
nodes toward it), from δ-dynamics — OR an independent E4 second quantity
confirms the identification. Penrose guard: the corpus has a precedent for
mistaking a near-coincidence for a theorem (the n=8 / `|β|=d_s/(2 ln 2)`
near-coincidence, refuted by the n-scan: n=4 gives d_s≈3.58, not 2). Do **not**
promote on numerical proximity alone.

**Status:** Registered (HIGH), OPEN. June 2026, from the ZC128 v2 treasure-dig
session. Blocks the DER promotion of THM-ZC126-01 and the full closure of
GAP-ZC110-02. Does not affect ZC128 v2's CONDITIONAL closure, which already
states it is conditional on exactly this promotion.

### Cross-era two-layer K finding (supporting GAP-ZC128-01)

The symbol K denotes couplings of **two different fields at two different
layers**, confirmed across the V20.3 era (uploaded source, March 2026) and the
current ZC era:

- **K_eff ≈ 0.0069** (matter-layer phase field Φ): the *operating* coupling;
  K_eff < K_c (sub-threshold) → decoherence/dephasing (ZC107, Part N; and the
  V20.3 "Kuramoto sub-threshold" that gives f12 = d_s/2 = 3/2).
- **K* ≈ 0.1175** (lifecycle layer): the *threshold/collective* scale, used as
  the coupling in ZC126's collective limit cycle (above its own threshold,
  coherent, μ>0, carries barami).

These are **not the same Kuramoto coupling read inconsistently**. The apparent
17× conflict (K*/K_eff) is an artefact of the shared symbol K
(BUG-K-COLLISION), not a physical contradiction. This is the matter-face /
mind-face two-state pattern: one structure (the n=8 phase field) appearing in
different states across layers. Cross-era confirmation strengthens
BUG-K-COLLISION's HIGH severity: the collision nearly caused a false inference
that the ZC126→128 chain was broken at its base (the dig's first-pass error,
corrected by reading which field each K is the coupling *of*).

**Guard added:** never compare a coupling across layers without first checking
which field it is the coupling of (kin to PWA-16: which population; here, which
*field/layer*). A coupling at the matter-phase layer and a coupling at the
lifecycle layer are not comparable and not substitutable.

*v2.3 filed by the ZC128 v2 session (Shadow Council, June 2026). GAP-ZC128-01
is the sharpest open statement of ZC126's kill-condition (b); δ-Spark is its
attack route. BUG-K-COLLISION remains HIGH/OPEN; this finding is additional
evidence for its severity, not a resolution.*

---

## v2.4 update (June 2026): the ZC129 two-wall session + the ZC128.2 coupling-projection session

### Part A — ZC129 two-wall session (merged from governance patch)

#### GAP-ZC113-01(iii) — the (D_KL, r) criterion upgrade: PARTIALLY CLOSED

**What.** PROBE-C left GAP-ZC113-01(iii) open: upgrade the entanglement
criterion from `D_KL(C1‖C2)→0` (necessary, phase-blind, capped at the classical
bound 2) to something sufficient, reusing the ZC107 order parameter r_jk.

**Disposition (ZC129 Part II).**
- **PARTIALLY CLOSED.** LEM-ZC129-01 adds r_jk and separates the D_KL-identical
  pair (singlet r=1 vs classical r=0). THM-ZC129-01 builds the cross-cut
  residual R = C_l1(ρ) − C_l1(ρ_A⊗ρ_B), which certifies entanglement for
  **all pure** two-qubit states (R>0 ⇔ entangled), fixing the |++⟩ false
  positive that r alone admits.
- **The mixed-state case is proven OUT OF REACH** for coherence objects
  (FIND-ZC129-01): on the Werner family the residual mislabels the entire
  sub-threshold band p∈(0,1/3]. No l1-coherence functional can place the
  classical/quantum cut; the Werner threshold p=1/3 is the falsification
  signature.

**Status.** PARTIALLY CLOSED (pure done, mixed impossible-for-coherence).
Machine-verified 5/5 (verify_zc129.py). Not a bug; gap-registry delta only.

#### GAP-PROBE-C-01 — composition from δ: SHARPENED (still OPEN)

**What.** Derive from δ how two possibility spaces compose (P1⊗P2). PROBE-C
treated the criterion-upgrade and the composition-derivation as two SEPARATE
route candidates.

**Sharpening (ZC129 OBS-ZC129-01).** They are ONE route. The pure-state
certifier (THM-ZC129-01) requires a tensor cut as input, and the mixed-state
wall (FIND-ZC129-01) is the classical/quantum boundary, which lives in the
composition algebra. Both are blocked by the same missing object. The gap is
re-stated concretely: **supply the ZC114 CRT factorisation
ℂ[ℤ₁₅]≅ℂ[ℤ₃]⊗ℂ[ℤ₅] as the tensor cut, recompute the residual on that cut, and
test whether the Werner threshold is reproduced from δ-structure.** ZC114 is
the only DERIVED two-subsystem statement in the corpus — the door through the
wall.

**Penrose guard (carried).** The ZC114 isomorphism is algebraic; before closure
it must be shown to be the PHYSICAL composition cut (a discharge in the spirit
of ZC116's (A-comp3)), not merely an isomorphism that fits. Do not promote on
the isomorphism alone.

**Status.** SHARPENED, OPEN. The next load-bearing target in the quantum line.

#### COR-ZC129-01 — cosmological-floor coupling identity (registered, not a bug)

**What.** ε_univ·(1+w_DE)² = (ln2)²φ²/[2n·d_s²(n−1)e], exact to machine zero.
Recorded here for the gap/identity registry, with the explicit note that it is
a **substitution corollary**, not a bug and not a new theorem: it composes two
exact pillars (EQ-K04/LEM-ZC76-02 and COR-ZC69-02) through the bridge K*, which
cancels. The corpus precedent is PM-ZC82-RETRACT-02 / PM-ZC81-RETRACT-01
(defined-pair substitution tautologies). The genuine content is FIND-ZC129-02
(the exponent 2 as a two-face signature), not the identity's holding. No bug;
recorded so a future paper does not re-discover the identity and over-claim it.

### Part B — ZC128.2 coupling-projection session (this session)

#### GAP-ZC128-01 — RESHAPED (still OPEN, target moved)

**What.** GAP-ZC128-01 asked: derive that the collective Kuramoto coupling K
**equals** the single-node firing threshold K* (algebraic equality), to promote
THM-ZC126-01 → DER.

**Disposition (ZC128.2).** ZC128.2 constructed the missing second projection P_2
(the post-spark self-consistent drive) and ran the pre-committed kill-condition:
- **P_2 is a DERIVED map (LEM-ZC128.2-01):** `K = Δ + √(Δ² + K*²) = 0.120018`,
  composing the θ-fixed-point K* with the Kuramoto coherent branch r²=1−2Δ/K via
  the drive condition Kr=K*. Non-circular (returns K≠K*, unlike the Jaynes
  route). Two prior candidates (θ'(K*)=0.939, a slope; local curvature=0.387)
  fail by category mismatch — killed on record as OBS-ZC128.2-01.
- **The residual is a closed-form finite-width tax (FIND-ZC128.2-01):**
  `(K−K*)/K* = x + √(1+x²) − 1` with x=Δ/K*=0.02565, giving 2.597% to machine
  zero. The 2.6% that ZC128.1 called "small but stubborn" is now a quantity with
  a closed form and a physical reading (the surcharge for non-zero frequency
  spread).
- **The PROJECTION reading FAILS the deformation test (THM-ZC128.2-01):** under
  deformation of D_0 (hence K*) at fixed Δ, the residual is NOT an invariant
  angle — it drifts 0.56% → 16.2%, tracking x=Δ/K*. Test A (projection) fails.
- **The ATTRACTOR-LOCK reading SURVIVES:** K and K* are distinct objects locked
  by Kr=K*, which forces K>K* strictly; equality K=K* is recovered only in the
  zero-spread limit Δ→0. This is consistent with every ZC128.1 observation
  (consistent-not-forced; small-but-stubborn; surfaces only at transitions).

**Effect.** GAP-ZC128-01's target MOVES: the old target (derive K=K*, algebraic)
is shown NOT to hold under the drive lock for any Δ>0 — it was unreachable as
stated. The new target is GAP-ZC128.2-01 below. THM-ZC126-01 remains **not-DER**.
Machine-verified 5/5 (verify_zc128_2.py). Disposition: HYP-ZC128.1-01
projection-reading DOWNGRADED; attractor-lock reading is the survivor (itself HYP,
with its own kill-condition = the Δ-derivation). Not a new bug; gap-registry
reshape + the Kc-split append to BUG-K-COLLISION (see that entry).

#### GAP-ZC128.2-01 — derive the frequency spread Δ from δ (OPEN, inherits GAP-ZC128-01)

**What.** Derive Δ, the Ott–Antonsen half-width of the lifecycle oscillators'
frequency spread, from δ-structure. ZC126 gives the candidate form
Δ=σ_Ψ²/(1−p) (one of three), undischarged.

**Why load-bearing.** By THM-ZC128.2-01, Δ is the SOLE undetermined input to the
collective coupling: once Δ is derived, K=Δ+√(Δ²+K*²) is derived, the residual is
derived, the attractor-lock reading promotes from HYP, THM-ZC126-01 → DER, and
GAP-ZC110-02 (lifecycle clock) closes downstream. It is also the first step of the
K-block structural-family prophecy (FIND-ZC128.2-02): Δ is the mind-face K_c^Δ/2.

**Penrose guard (carried from GAP-ZC128-01).** Do not promote on numerical
proximity (precedent: the n=8 / |β|=d_s/(2 ln2) near-coincidence, refuted by the
n-scan). Any derived Δ must be shown to be THE Ott–Antonsen half-width, not merely
a constant of the right size; the ZC128.2 deformation test is the model for the
required check.

**Status.** Registered, OPEN. The next load-bearing target in the lifecycle line.

### Part C — ZC128.3 convergence session (this session, continued)

#### GAP-ZC128.2-01 — RESHAPED again: "constant Δ" → "Δ is Δ(r)" (still OPEN, target moved)

**What.** GAP-ZC128.2-01 (from the ZC128.2 session, Part B above) asked: derive
the constant Δ from δ, as the sole missing input to the collective coupling.

**Disposition (ZC128.3).** ZC128.3 pursued this and found — via the author's
spiral/not-circle observation — that **there is no constant Δ to derive**:
- **Three independent faces of Δ (OBS-ZC128.3-01):** selection/OU
  (Δ_A=σ_Ψ²/(1−p)=0.00300), order-parameter (Δ_B=K*(1−r²)/2), drive-lock
  (Δ_C=(K²−K*²)/(2K)). Each reached by tearing free of a different wall; each a
  distinct mechanism.
- **The faces cohere (THM-ZC128.3-01):** the order-parameter and drive-lock
  faces close a self-consistent loop — r_obs=0.997 → Δ=0.000350 → K=0.117331 →
  r_impl=0.997009, deviation +0.0009%. NON-tautological: the drive-lock K differs
  from the naive K*/r (0.11733094 vs 0.11733200). This is the E4 cross-domain
  second quantity that ZC126/127 lacked (the natural √μ-vs-σ_post check was
  forbidden by ZC124).
- **Δ is RUNNING, not constant (FIND-ZC128.3-01):** Δ(r)=K*(1−r²)/2. F1 (0.00300)
  is Δ at an EARLIER r≈0.974; the late-era 0.00035 is Δ at r=0.997. Both correct
  at their own r. The "form-selection problem" (ZC127) dissolves: F1 is not a
  rival to the order-parameter expression — it is the same Δ(r) sampled when the
  field was less coherent. This is also WHY Δ cancels in ZC128's μ(r)=K* r²/2.

**Effect.** GAP-ZC128.2-01's target MOVES from "a constant Δ" to "the running law
Δ(r)", which is now DERIVED. The residual content — deriving r(t), the
synchronisation dynamics — is logged as GAP-ZC128.3-01. **Δ is promoted
Candidate → DERIVED**, not by selecting a form, but by face-convergence (E4).
Machine-verified 5/5 (verify_zc128_3.py).

#### GAP-ZC128.3-01 — derive the synchronisation dynamics r(t); the geometric F3 form (OPEN)

**What.** Two open items inherited:
(1) Δ(r) is derived, but r is a dynamical/observed quantity (OBS-ZC123: r swings
0.07→1.0). The right remaining question is "what sets r(t)" — the
synchronisation dynamics, a distinct and explicitly open problem.
(2) F3 = √φ_g/(n·T_avg) (ZC127's third form, spark-timing jitter) is GEOMETRIC,
not an OU quantity; it belongs to a different family and is left as an open
companion — it is NOT subsumed by the Δ(r) running law (which is the OU/Face-A
and order-parameter/Face-B object).

**Status.** Registered, OPEN. The amplitude line's next target (r-dynamics)
sits at R_1→R_max.

#### PM-ZC128.3-01 — the OU convention trap, EXPLAINED (scar preserved, PM-ZC128-02 lineage)

**What.** ZC128 Route 1 (PM-ZC128-02) derived Δ=σ_Ψ²/(1−p) via OU→phase-diffusion
but stalled on a 3-fold convention ambiguity (one-sided Green-Kubo / cumulative
long-run variance / two-sided Green-Kubo, span 10×); matching the observed 333 sw
was convention-fixing by data. **This session independently re-walked the
identical step** (an instance of the spiral, caught by the corpus-precedence PWA).

**The explanation (ZC128.3).** The convention trap is now diagnosable: it arises
from asking for a TRANSPORT COEFFICIENT (which carries a one-sided/two-sided
convention) when Δ is in fact a BRANCH QUANTITY Δ=K*(1−r²)/2 fixed by the order
parameter, where no convention enters. F1 is a correct SAMPLE of Δ(r) at an early
r, reached by a route that happens to carry a convention artifact. The trap is
the symptom of asking the wrong face's question — not a flaw in F1.

**Status.** Scar preserved and explained, NOT re-opened. Do not promote the OU
route as an independent derivation of Δ. Failure Topology type: convention-by-data
(PM-ZC128-02 / PM-ZC128.2-02 lineage; kin to substitution-tautology).

#### OBS-ZC128.3-02 — spectral-floor match (held at OBS, NOT load-bearing)

**What.** Δ_A=0.00300 to 0.004% needs the spectral floor ε_can=0.007550; the
bridge floor ε_univ=0.007599 gives +1.31%. Since σ_Ψ=ε_0(n+2)/√(2n+3), the match
selects the R_0 spectral/Fiedler face of the two-layer floor (PWA-8), consistent
with Ψ being a static-spectral identity field.

**Why OBS, not used.** Selecting ε_can BECAUSE it matches is convention-fixing by
data — precisely the PM-ZC128-02 error. Recorded as a corroborating curiosity
(suggestive that the frequency spread lives on the spectral, not cosmological,
floor); the promotion of Δ rests on the loop closure (THM-ZC128.3-01), NOT on
this number. Status: OBS. A clean coincidence worth remembering, not leaned on.

*v2.4 Part C filed by the ZC128.3 convergence session (Shadow Council, June 2026).
No new bug; one gap reshape (GAP-ZC128.2-01 → Δ(r)) + one new gap (GAP-ZC128.3-01,
r-dynamics + geometric F3) + two preserved scars (PM-ZC128.3-01 convention trap
explained; OBS-ZC128.3-02 floor match held at OBS). Δ promoted Candidate→DERIVED
by face-convergence. BUG-K-COLLISION and BUG-PARTC-HG03 remain OPEN. All
append-only; prior entries preserved as history.*

---

*v2.4 filed by the ZC129 + ZC128.2 sessions (Shadow Council, June 2026). No new
bug registered; ZC129 contributes two gap deltas + one identity registration;
ZC128.2 contributes one gap reshape + one new gap + the Kc-split APPEND to
BUG-K-COLLISION (one bug, 3→4 members). BUG-K-COLLISION and BUG-PARTC-HG03 remain
OPEN, unaffected in severity. All additions append-only; prior entries preserved
as history.*

---

### Part D — ZC128.4 firing-gated-dynamics session (this session)

#### GAP-ZC128.3-01 — ADVANCED: r(t) derived as firing-gated relaxation (target reduced, still partially OPEN)

**What.** GAP-ZC128.3-01 (from the ZC128.3 session, Part C above) asked: derive
the synchronisation dynamics r(t), the quantity ZC128.3's running Δ(r) rides on.

**The advance (ZC128.4).** The Ott–Antonsen slow manifold (THM-ZC126-01),
ṙ = −Δr + (K/2)r(1−r²), with Δ read as a running RATE Γ(t)=σ_Ψ²/ν_fire(t) and the
coupling at its drive-lock value K→K*, becomes the firing-gated flow
ṙ = (K*/2)r(1−r²) − Γ(t)r. Three machine-verified properties (5/5,
verify_zc128_4.py): (i) its adiabatic fixed point IS ZC128.3's branch
r²=1−2Γ/K* (tracked to 1e−6); (ii) it self-terminates at the observed r=0.997
once Γ floors at the finite-N activity residual Γ_∞=0.00035 (= Face-B late-era
Δ), shape-robustly; (iii) the OBS-ZC123-02 anomaly corr(K_eff,r)=−0.905 is
DERIVED in sign (model −0.99; drive-driven control +0.70 — textbook coupling
onset falsified for the late era). FIND-ZC128.4-01: Δ is a running rate, and the
published F1=σ_Ψ²/(1−p) is exactly Γ at FULL activity (ν_fire=1−p), to 1.4e−16 —
the "form-selection problem" was a snapshot of a moving rate.

**Effect.** GAP-ZC128.3-01's target MOVES from "an entire trajectory r(t)" to
"one boundary-pinned scalar function ν_fire(t)" — endpoints fixed
(ν_fire(0)=1−p; ν_fire^∞=σ_Ψ²/Γ_∞), shape open. Logged as GAP-ZC128.4-01.
r(t) is now KNOWN to be firing-gated relaxation (not coupling-driven onset);
this is the structural close, with one residual function.

**Status.** ADVANCED (partially closed). The dynamics are characterised at
Near-Formal (R_1); the residual ν_fire(t) sits at R_1→R_max.

#### GAP-ZC128.4-01 — derive the firing-rate decay ν_fire(t) (OPEN, inherits GAP-ZC128.3-01)

**What.** The single unforced input to the firing-gated flow is ν_fire(t), the
per-sweep R-event (firing) rate. Both endpoints are pinned by structure:
ν_fire(0)=1−p=0.1 (full activity, ZC109) and ν_fire^∞=σ_Ψ²/Γ_∞ (finite-N
activity floor set by r_obs=0.997). Only the decay SHAPE between them is open;
the self-termination result is shape-robust, so the endpoint physics does not
wait on it.

**Where.** ZC128.4 §6 (the reframe box); the flow integrates in
verify_zc128_4.py. Belongs to the firing/transition (bridge-layer) structure,
not the wave layer.

**Fix path.** Derive ν_fire(t) from the R-event statistics of the rejuvenation
cycle (candidate: the OU first-passage / firing-rate decay as the cycle charges).
Companion: the geometric F3 form remains a SEPARATE open item (R_0 family) — see
PM-ZC128.4-02; it is NOT the floor and does NOT close this gap.

**Status.** Registered, OPEN. R_1→R_max.

#### PM-ZC128.4-01 — the OU convention trap, a SECOND diagnosis (scar preserved, PM-ZC128-02 lineage)

**What.** PM-ZC128.3-01 (Part C) explained the OU convention trap as asking for a
TRANSPORT COEFFICIENT when Δ is a BRANCH QUANTITY. ZC128.4 sharpens that
diagnosis without re-opening it: the one-sided / cumulative / two-sided
conventions disagree because Δ is a RUNNING RATE Γ(t)=σ_Ψ²τ_c(t), and each
convention corresponds to a DIFFERENT TEMPORAL SAMPLE of that rate (a different
effective τ_c). A transport coefficient is one number; a running rate is a
function — reading the function as the number forces a choice of sample, which is
exactly the convention ambiguity.

**Status.** Scar preserved and explained (second diagnosis), NOT re-opened. Do
not promote the OU route as an independent derivation of Δ. Failure Topology
type: rate-read-as-coefficient (PM-ZC128-02 / PM-ZC128.3-01 lineage).

#### PM-ZC128.4-02 — the "F3 = activity floor" gift, FALSIFIED by forward derivation (scar)

**What.** A tempting cross-gap bridge: read the geometric spark-jitter
F3=√φ_var/(n·T_avg) as the late-time activity floor Γ_∞, making F1 and F3 one
running rate at its two ends. An INVERSION (solve the floor for T_avg) gives
T_avg=244 sw, landing inside the independently measured late-era oscillation
period 237–315 sw (OBS-ZC123-01) — a clean, seductive coincidence.

**The forward test (PWA-19 / PM-ZC128-02 guard).** Computing F3 FORWARD from
forced constants — φ_var=½−√d_s/n²=0.47294 (K7′, Part B, Derived) and
T_avg=2nK*/((n−1)ε₀)=35.5 sw (Part B, GI-tier, Derived) — gives F3=0.00242 vs
Γ_∞=0.00035, a +587% miss (≈7×). The canonical inter-event time is 35–39 sw, NOT
244; the 244 was an inversion artifact. The coincidence does not come from
structure.

**Verdict.** F3 is NOT the activity floor. F1/the-floor are OU re-randomisation
rates (R_1, wave layer); F3 is a geometric jitter (R_0, the K7′ phase variance).
The layer mismatch (R_0 vs R_1) is the structural reason the gift fails. F3 stays
OPEN in its own family, the companion of GAP-ZC128.4-01. The guard fired exactly
as designed: a numerical coincidence dissolved under a forward derivation.
Recorded in giftchase_F3_floor.py.

**Status.** Scar preserved. Failure Topology type: coincidence-by-inversion /
convention-by-data (PM-ZC128-02 lineage). A clean coincidence worth remembering,
explicitly NOT leaned on.

*v2.5 Part D filed by the ZC128.4 firing-gated-dynamics session (Shadow Council,
June 2026). No new BUG. One gap ADVANCED (GAP-ZC128.3-01 → r(t) derived as
firing-gated relaxation) + one new gap (GAP-ZC128.4-01, derive ν_fire(t);
endpoints pinned, shape open) + two preserved scars (PM-ZC128.4-01 convention
trap second diagnosis; PM-ZC128.4-02 F3-as-floor gift falsified forward,
+587%). All results machine-verified 5/5. BUG-K-COLLISION and BUG-PARTC-HG03
remain OPEN. All append-only; prior entries preserved as history.*

---

### Part E — ZC128.5 three-clocks session (this session)

#### GAP-ZC128.4-01 — CLOSED for nu_fire (firing rate is a closed delta-form); RESHAPED to the coupling law

**What.** GAP-ZC128.4-01 (Part D) asked: derive the firing-rate decay nu_fire(t).

**Closed (ZC128.5/THM-ZC128.5-01).** The firing rate is the Poisson
threshold-crossing of the mind-level threshold K*sqrt(phi) (Part B, K6, m=phi),
giving the closed delta-form
   nu_fire = sqrt(phi)/(n T_avg) = sqrt(phi)(n-1)eps0/(2 n^2 K*) = 0.004470 /sweep,
   tau_fire = 1/nu_fire = 2 n^2 K*/((n-1) eps0 sqrt(phi)) = 223.7 sw,
ZERO free parameters (forward, source-grounded; derive_nu_fire_v2.py,
giftchase_tau_fire.py). The firing-rate scale and origin are settled.

**Reshaped.** What remains is NOT nu_fire but the Gamma–nu_fire COUPLING LAW:
the decorrelation time tau_c = Gamma/sigPsi^2 must FALL (10 -> 1.17 sw) as the
population orders, the OPPOSITE direction to tau_fire (which RISES, 10 -> 224 sw).
So tau_c != tau_fire; the map between them (presumably through r) is unpinned.
=> GAP-ZC128.5-01 (below).

**Status.** CLOSED for nu_fire; RESHAPED. The dynamics' firing input is now a
closed delta-form; the coupling that builds Gamma(t) from it is the new residual.

#### GAP-ZC128.5-01 — derive the Gamma–nu_fire coupling law (OPEN; period-exact rides here)

**What.** How Gamma(t) is built from nu_fire(t) across the whole transient. The
decorrelation time tau_c falls (10->1.17 sw) while the inter-firing time
tau_fire rises (10->224 sw): two different clocks. The coupling presumably runs
through the order parameter r, but the law is not pinned. A naive guess
tau_c=(1-r^2)tau_OU gives Gamma=F1(1-r^2), which is NOT the ZC128.3 branch
K*(1-r^2)/2 (coefficients differ ~20x), so the branch law is not recovered that
way. The period-exact derivation (OBS-ZC128.5-02) rides on this same gap.

**Where.** ZC128.5 sec.7 (the reshape box); the three clocks in
FIND-ZC128.5-01. Purely R_1 (within-wave-layer: how firing clock and
decorrelation clock relate through r).

**Fix path.** Candidate: derive tau_c(r) from the OA linewidth as a function of
coherence; combine tau_fire (pacing) with the inter-branch relaxation time to
name the period exactly. Hook to ZC128.6.

**Status.** Registered, OPEN. R_1.

#### PM-ZC128.5-01 — ZC128.4's tau_c = 1/nu_fire is a three-timescale conflation (scar)

**What.** ZC128.4 wrote Gamma = sigPsi^2 * tau_c with tau_c = 1/nu_fire, and set
nu_fire = 1-p at full activity. This FUSED three distinct clocks:
   tau_OU   = 1/(1-p) = 10 sw    (OU persistence; sets F1 linewidth)
   tau_R    = T_avg   = 35.6 sw  (system relaxation, one frequency)
   tau_fire = 1/nu_fire = 224 sw (inter-firing; paces late oscillation)
The fusion was of tau_OU and tau_fire, which COINCIDE NUMERICALLY only at full
activity (where 1-p and the per-T_avg firing mean align). That is exactly why F1
read correctly there and why the conflation passed the ZC128.4 5/5 verification:
every check sat at the early, fully-active state where the three clocks agree.

**Why NOT a sign error.** Gamma=sigPsi^2/nu_fire would give the wrong late sign,
but the root cause is that "nu_fire" in that relation was secretly tau_OU^{-1}
(a constant), not the running firing rate.

**Why NOT a two-view duality.** (An external reviewer suggested the inverse and
direct forms are two valid representations meeting at a boundary.) They meet ONLY
at nu_fire=1-p and diverge in opposite directions away from it; a genuine duality
would need a regime where Gamma RISES as nu_fire falls (more disorder as activity
dies), which contradicts r->0.997. No such regime exists. One correct early
value + one mislabelled clock, not a duality.

**What survives.** ZC128.4's headline results (F1=Gamma early, branch as
adiabatic fixed point, self-termination at 0.997, the -0.905 anomaly) are
evaluated at/near full activity and are UNTOUCHED. Only the interpretation of
tau_c as 1/nu_fire is withdrawn, replaced by the three-clock separation
(FIND-ZC128.5-01). ZC128.4 is NOT edited; this is its scar, preserved.

**Status.** Scar preserved. Failure Topology type: timescale conflation (kin to
PWA-14 wrong-quantity; PM-ZC126-01 single-node-vs-collective-rate lineage).

#### OBS-ZC128.5-02 / OBS-ZC128.5-03 — pacing + Genesis bridge (recorded)

**OBS-ZC128.5-02.** tau_fire ~ 224 sw PACES the late-era oscillation (band
237-315 sw, ratio 0.81 to centre) — the second quantity mu could not supply
(OBS-ZC127-01). This is the disciplined FORWARD return of the coincidence
PM-ZC128.4-02 rejected: there T_avg=244 came from inverting the floor; here
tau_fire=224 comes from forward delta-arithmetic, admissible at OBS. NOT claimed
to EQUAL the period (period folds in tau_fire AND branch-relaxation).

**OBS-ZC128.5-03.** nu_fire is gated by the mind/3D crystallisation threshold
K*sqrt(phi) (K6) — the same threshold that locks d_s to 3. The wave-layer clock
is gated by a Genesis-layer threshold. Sharpens the GAP-GA03 lead (Genesis
sec.18.4d) but held at OBS under over-weld ban (DEF-RN06; PWA-19): a shared
threshold is not a derivation that nu_fire(t) IS w_cycle.

*v2.6 Part E filed by the ZC128.5 three-clocks session (Shadow Council, June
2026). No new BUG. One gap CLOSED-for-nu_fire + RESHAPED (GAP-ZC128.4-01) + one
new gap (GAP-ZC128.5-01, the Gamma–nu_fire coupling law; period-exact rides
here) + one preserved scar (PM-ZC128.5-01 three-timescale conflation; ZC128.4
not edited) + two OBS (pacing, Genesis bridge). nu_fire is a closed delta-form,
zero free parameters. BUG-K-COLLISION and BUG-PARTC-HG03 remain OPEN. All
append-only; prior entries preserved as history.*
