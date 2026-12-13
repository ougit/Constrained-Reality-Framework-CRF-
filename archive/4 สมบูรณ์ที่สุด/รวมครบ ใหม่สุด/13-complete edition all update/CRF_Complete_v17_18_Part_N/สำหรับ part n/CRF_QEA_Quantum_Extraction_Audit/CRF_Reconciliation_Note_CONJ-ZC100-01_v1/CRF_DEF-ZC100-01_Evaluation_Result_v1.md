# CRF Result Note — DEF-ZC100-01 Evaluated in the Event-Count Measure
**(C1) discharged · CONJ-ZC100-01 → DER · floor-block structural at the 1/N level**
*Session: June 2026. Gauge: T-canonical. Probe: `probe_DEF_ZC100_eval.py` (results JSON attached).*

---

## 0. Pre-committed kill conditions (set before any number was read)

- **K1** Zero free parameters; structural primitives only.
- **K2** The integral's per-event value MUST equal ln 15/15 = 0.18054
  (ZC118 sharp prediction). Any other value kills (C1) and CONJ-ZC100-01 together.
- **K3** 1/√d_s is carried (C2, from derived κ_C), never derived or tuned here.
- **K4** The cycle total must be forced by ≥ 2 independent corpus routes (E4).

**All four PASS.**

## 1. The evaluation (causes-first)

DEF-ZC100-01: κ_R = ∫_{R₁}^{R_max} (running of D_KL) · w · d|R_events|,
endpoint T(R_max) = β (K35).

**Measure (Axiom 2).** d|R_events| is the *counting* measure — every
Resolution event weighs exactly 1. This is the forcing step ZC100 asked for
("how heavily each tick counts"): a count admits no non-uniform weighting.
Consequence: the integral per full traversal equals the *cycle total* of the
integrand, and its per-event reading is the cycle average —
**distribution-independent** (no assumption about tick-to-tick increments is
needed; the average is fixed by total ÷ count alone).

**Event set (ZC114/ZC115, Exact).** The mass running walks the diagonal
generator of (ℤ₁₅,+); its orbit covers all 15 states in exactly 15 ticks.
Machine-verified for **every** one of the φ(15)=8 generators (relabeling
invariance, LEM-ZC115-01): 15 events per traversal, full coverage, no
exception. Events per cycle = **15, forced**.

**Cycle total (three independent routes, all exact to machine precision):**
1. *Mass-sector route* — coset product: Σ_chain log R_H = log 1 + log 3 + log 5
   = ln 15 (ZC101 structural identity Π R_H = |ℤ₁₅|).
2. *Quantum-arc route* — MUB saturation: a G-sharp state's character-basis
   entropy = ln 15 exactly (LEM-ZC118-01; DFT machine check, 2.70805020110221).
3. *Information-geometry route* — full localization: D_KL(point ‖ unif₁₅)
   = ln 15: the total divergence between the R₁ wave layer (D_KL = 0) and full
   resolution at R_max.

**Per-event rate.** κ_R is a per-event quantity by construction: the
THM-ZC95-01 bridge is affine in the *per-event* cost,
(log R_H)(1+r) = κ_R(log R_H − L₀). Hence the integral's reading for κ_R is
its per-event density:

  **per event = ln 15 / 15 = 0.18053668… = ZC118's predicted target, exactly (K2 PASS).**

**Comparison (root carried, K3 marked):** κ_R = (ln 15/15)·(1/√3) = 0.104233
vs extracted 0.10447 → residual 0.227% = GAP-ZC101-02, **unchanged, still open**.

## 2. Discriminator scan (the kill check that could have fired)

Had the corpus event set been anything else, the value misses badly:
3 chain crossings → 399% off; 2 prime crossings → 648%; 5 modes → 199%;
8 units → 87%; 30 → 50%. Only the 15-event traversal lands (0.23%). The
event count is not chosen to fit — it is the Exact orbit length — but the scan
confirms the test had teeth.

## 3. Status moves (E4-compliant)

| Item | Before | After |
|---|---|---|
| (C1) amortization premise | premise | **DISCHARGED** (counting measure + Exact traversal + forced total) |
| EXPOSED-ZC101-02 | issued this session | **DISCHARGED** (1/N level); √d_s still carried |
| CONJ-ZC100-01 | DER-conditional | **DER** — κ_R = f(15), with dependency note* |
| GAP-ZC100-01 | closed-conditional | **CLOSED** (index: ZC101; weight 1/N: this evaluation) |
| GAP-ZC118-01(1) | open, Priority 1 | **CLOSED** (this evaluation) |
| GAP-ZC117-01(i) | advanced | **CLOSED** (mechanism + discharge) |
| OBS-ZC100-01 / floor-block | OBS / vision | **Structural family at the 1/N level** — κ_C = f(8), κ_R = f(15), one mechanism: floor per cycle, count per event |
| THM-ZC118-01 | Near-Formal on (C1)–(C2) | **conditional on (C2) only** |
| GAP-ZC118-01(2) (√d_s carryover) | open | **open** (untouched, per K3) |
| GAP-ZC118-01(3) (why-8 Clifford half) | open | **open** |
| GAP-ZC101-02 (0.23%) | open | **open** (higher-order candidate) |

\* **Dependency note (honesty):** the discharge stands on ZC114/ZC115 results
(Exact tier) from the quantum arc, which is drafted but **not yet integrated**
(Part N pending). If those lemmas were ever overturned, the weight half reverts
to EXPOSED-ZC101-02. No other conditions.

## 4. The weld (the unexpected gift)

The three routes to ln 15 did not have to coincide. That the subgroup chain's
total cost (mass arc) = the conjugate-face floor (quantum arc) = the full
wave-to-reality divergence (axioms) is the weld ZC118 hoped for, now at the
*value* level with the measure doing the forcing. Read in lifecycle language:
the integral runs from R₁ (คลื่น) to R_max (ความเป็นจริง), and κ_R is the
per-tick toll of that crossing in Axiom-2 time (กระแส = the event stream).
The running constant of the mass tower is the wave-to-reality crossing fee,
amortized per tick of the universal clock.

## 5. Forward

- **Next paper (ZC119):** this evaluation + the reconciliation, in template v4,
  for Part N. Falsification signature going forward: sub-percent common-scale
  quark slopes must confirm κ_R at 0.10423 (excluding 0.10447 separations);
  the 0.23% residual must resolve as a derivable higher-order term or the
  family fractures.
- **Governance updates required at integration (per preface rule, flagged):**
  Index open-gaps rows (GAP-ZC100-01 → closed; GAP-ZC118-01 → items 2–3 only);
  Bug Register BUG-KAPPA-COLLISION fix path now runs through the structural
  floor-block; Manifest Part N row when the arc integrates.

*Filed by Ougit Jarittum. Instruments: source-read (Part M v17.17, ZC95/100/101
sections; ZC114/115/117/118 v1), probe with pre-committed kill conditions,
Ougit end→origin audit, Dirac formal track (measure-forcing argument).*
