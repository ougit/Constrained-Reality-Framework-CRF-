# CRF Result Note — GAP-ZC120-01(1): The Bridge Dissolves, the Anchor Remains
**E→T bridge half: CLOSED (gauge-clean import) · K3 first-principles half: ADVANCED (one-nat-per-dimension diagonal route) · PoD bound proved · BUG-DELTAH-COLLISION registered**
*Session: June 2026. Gauge: T-canonical. Probe results inline (machine).*

---

## 0. Pre-committed discipline

Value-blind forcing where claimed; every numerical scan demoted to
falsification duty (PWA-14 guard); promotion stops below DER while any
premise remains (E4). All respected.

## 1. The bridge half — CLOSED, almost for free

**What the source says (Part C, Gauge Fix Rule v1.0 + Convergence Axiom):**
E-gauge is correction notation, d_s^(E)(N) = 3 + ε_N with ε₅₀₀ = 0.031 ± 0.076
and **ε_N → 0 as N → ∞**. T-canonical is therefore not a different place the
divisor must travel to — it is the N→∞ limit E-gauge converges to.

**The machine test (taxonomy's own criterion — "tightest where?"):** the
measured Entropy-Double mean (H_a+H_b)/2 = 1.7321 sits on the **T-value**
√3 = 1.73205 at **0.0028%**, and on the E-value √(3+ε₅₀₀) = 1.74097 at
**0.51%** — two orders of magnitude looser. By the corpus's own
classification criterion, K3 *behaves T-home*. Consequences:

1. **The import of √d_s into the T-canonical floor-block is gauge-clean.**
   The divisor's certified value is already the T-value; no phase correction
   is owed at the K3 node. The bridge half of GAP-ZC120-01(1) is **closed**.
2. **Reclassification candidate (erratum, LOW):** the Part C home table lists
   K3 as E (source-of-measurement reading); under the behavioral criterion it
   is T-home (or GI). Queued for the next Part C touch; no derivation
   depended on the label.

## 2. The PoD bound — a small theorem, sector residuals separated

A shared multiplicative shift in the divisor moves every floor-block member
by the **same relative amount**. The members' residuals differ: κ_C at
0.047%, κ_R at 0.227%. Therefore a common divisor-phase component can
account for at most min(0.047, 0.227) = **0.047%**, and

  **κ_R's sector-intrinsic residual ≥ 0.227 − 0.047 = 0.18%.**

(Stated as a magnitude bound; directional alignment can only tighten it.)
This sharpens GAP-ZC120-01(4): the 0.227% lives overwhelmingly in the
*running sector itself* (higher-order candidate), not in the shared root —
the next residual session should dig at the mass-sector side, not the
divisor. OBS-ZC120-01's decomposition test is hereby half-executed: the
phase component is bounded small.

## 3. The first-principles half — ADVANCED: one nat per dimension, on the diagonal

The corpus prose for K3 reads "one bit of entropy per spatial dimension" —
numerically wrong (3 ln 2 = 2.079 ≠ 1.732). The 2×2 falsification scan over
{nat, bit} × {quadrature, additive} per-dimension readings leaves exactly one
survivor:

| Reading | Value | vs. measured mean |
|---|---|---|
| **1 nat / dim, quadrature (= diagonal of unit d_s-cube)** | **√3 = 1.73205** | **0.003%** |
| 1 bit / dim, additive | 2.07944 | 20.1% |
| 1 bit / dim, quadrature | 1.20057 | 30.7% |
| 1 nat / dim, additive | 3.00000 | 73.2% |

**The route (named):** a Resolution event carries exactly **one nat per
spatial dimension**, and the seam's scale is the **norm** of that
per-dimension vector — the diagonal of the unit d_s-cube, |(1,1,1)| = √3 —
not its sum. The quadrature law says the seam quantity is a *displacement
magnitude* in entropy-per-dimension space (consistent with the old open
σ_pre/σ_post = √d_s hypothesis: "each spatial dimension contributes equal
geometric variance"). **The diagonal appears for the third time** in this
arc: the CRT diagonal carries the mass walk (ZC114/115); the unit-cube
diagonal carries the event's entropy; OBS-ZC120-02's "priced at the seam"
shape gains a geometric face.

**What remains (the narrowed keystone):** *why one nat per dimension* — the
anchor that an R-event resolves one e-fold of possibility per spatial
dimension — and the formal grounding of the norm (vs. sum) combination law.
Status: **HYP-strengthened**; the scan is falsification-side, the anchor is
the premise.

## 4. BUG-DELTAH-COLLISION (registered; severity LOW–MED)

Part B separates "Two Hb Concepts" explicitly, but the symbol δH still
denotes **two distinct objects**:

| Object | Definition | Value |
|---|---|---|
| δH (bracket/β offset) | H_a − H_b^br = κ_C²/ln 2 | 0.0325 |
| δH (Entropy-Double split) | H_a − H_b^K12 | 0.1208 |

Distinct (ratio 3.718; **no relation claimed** — PWA-14 guard). Same hazard
class as BUG-KAPPA-COLLISION. **Fix path:** subscripts δH_br and δH_split at
next touch of the host sections; ZC120's GAP item (2) ("derive δH") refers to
**δH_split = 0.1208**. Provenance note: the collision surfaced while
verifying a garbled external-memory claim — the second time this session-arc
that filtering produced a source gift the claim itself didn't contain.

## 5. Status moves

| Item | Before | After |
|---|---|---|
| GAP-ZC120-01(1), bridge sub-half | open | **CLOSED** (gauge-clean import; Convergence Axiom + behavioral T-home) |
| GAP-ZC120-01(1), K3 sub-half | open | **ADVANCED**: route named (one-nat diagonal); keystone narrowed to the one-nat anchor |
| THM-ZC120-01 | DER-cond. on (K3 f.p. + bridge) | **DER-cond. on the one-nat anchor only** |
| (C2) / THM-ZC118-01 | conditional (two-part) | conditional, **narrowed to one premise** |
| GAP-ZC120-01(4) | open | **sharpened**: κ_R intrinsic ≥ 0.18%; dig in the running sector |
| OBS-ZC120-01 (PoD test) | named | **half-executed** (phase component bounded ≤ 0.047%) |
| K3 home label | E | **reclassification candidate** (behaves T-home) — erratum queued |
| BUG-DELTAH-COLLISION | — | **registered**; fix path stated |

## 6. Falsification signature

1. **The pin must hold in the limit.** As ε_N → 0 (V21-type refinement), the
   measured mean must stay pinned to √3, not drift toward √(3+ε_N); drift
   reopens the bridge and demotes the import.
2. **The anchor's scaling test.** One-nat-per-dimension predicts the seam
   scale √d_s under any d_s; any future cross-d_s diagnostic (synthetic or
   structural) landing elsewhere kills the route.
3. **The two δH's must stay distinct** under refinement; a collapse into one
   object would signal the bracket machinery and the Entropy Double measure
   the same thing, contradicting the Two-Hb clarification.
4. **The bound must not invert.** If improved extractions push κ_C's residual
   above κ_R's, the PoD bound's assignment (intrinsic lives in the running
   sector) flips and §2 must be re-derived.

*Filed by Ougit Jarittum. Instruments: source-read (Part B TLS v2 bracket
machinery; Part C Gauge Fix Rule v1.0, Convergence Axiom, home taxonomy);
machine probe; Ougit end→origin (the taxonomy criterion turned on K3 itself);
Dirac formal track (the shared-shift bound).*
