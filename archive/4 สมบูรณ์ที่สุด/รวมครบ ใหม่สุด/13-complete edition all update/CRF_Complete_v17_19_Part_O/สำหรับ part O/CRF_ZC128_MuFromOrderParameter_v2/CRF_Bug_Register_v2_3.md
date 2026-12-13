# CRF Bug & Hazard Register — v2
### Issues surfaced by Shadow Council (June 2026, ZC99 v2 → ZC123 sessions)
### v2 update: BUG-KAPPA-COLLISION resolved by the ZC117–122 floor-block arc
### v2.1 update: BUG-K-COLLISION registered (HIGH, OPEN) from ZC123
### v2.2 update: PM-ZC124-02 (causation-from-a-corrupt-cell) + σ_post provenance CLOSED (ZC123 v2 / ZC124 v2 / V20.6 erratum)
### v2.3 update: GAP-ZC128-01 registered (HIGH, OPEN — blocks THM-ZC126-01→DER) + cross-era two-layer K finding, from the ZC128 v2 treasure-dig session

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
