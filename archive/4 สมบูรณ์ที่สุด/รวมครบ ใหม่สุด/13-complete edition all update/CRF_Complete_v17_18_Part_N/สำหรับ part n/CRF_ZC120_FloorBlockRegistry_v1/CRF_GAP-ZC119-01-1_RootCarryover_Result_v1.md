# CRF Result Note — GAP-ZC119-01(1): The Root Carryover Acquires Its Route
**(C2) moves from "carried, no mechanism" to "carried with a named, falsifiable route"**
*Session: June 2026. Gauge: T-canonical. Probe: `probe_GAP_ZC119_root.py` (JSON attached).*

---

## 0. Pre-committed kill conditions

- **K1** Value-blind forcing: divisor selected by *units and corpus tier*, never by
  value; the scan is a falsification check only (PWA-14 guard).
- **K2** Sector-blind: one divisor must serve κ_C and κ_R simultaneously.
- **K3** Result must keep κ_R dimensionless in the THM-ZC95-01 bridge.
- **K4** E4: promotion stops below DER while any premise remains.

**All respected; K2's test produced the session's strongest number.**

## 1. The route (dimensional closure through the event's entropy unit)

**Step 1 — the unit mismatch.** κ_R is dimensionless by construction (the
affine slope of the ZC95 bridge). But THM-ZC119-01's evaluation delivers
ln 15/15 in **nats per event**. Closing the unit requires division by a
quantity that is *also* nats-per-event — and is corpus-derived, not invented.

**Step 2 — the corpus already owns one.** K3 (Part B Master System, Derived,
0.003%): the mean of the pre-event and post-event entropies of a Resolution
event is (H_a + H_b)/2 = √d_s. With K12 (D₀·H_b = π/2, Hypothesis, 0.041%),
both entropies are over-determined from (D₀, d_s) alone:
H_b = π/(2D₀) = 1.67102, H_a = 2√3 − H_b = 1.79309 (gaps 0.041% / 0.033%
vs measured). So the corpus's intrinsic **entropy scale of one event is √d_s**.

**Step 3 — the closure.** κ = (per-event toll) / (per-event entropy scale):

  κ_C = (ln 8/8)/√3 = 0.15007  κ_R = (ln 15/15)/√3 = 0.10423

The toll is information *spent* per event; √d_s is information *carried* per
event; their ratio is the dimensionless fraction of an event's entropy budget
that the process's toll consumes. **The carryover is automatic because the
unit belongs to the event — the atom of the Axiom-2 measure — not to either
sector.** Both kappas divide by the same √d_s because both are metered by the
same clock whose ticks carry the same entropy.

**Step 4 — why the *mean* (the remaining soft step, named (C3)).** An event is
a transition, not a point; the counting measure assigns it one weight, and the
value of an endpoint-defined quantity *on* the event is the two-sided average
of its boundary values (the same measure-forces-the-average logic as
THM-ZC119-01 §3.1, now applied across a single event instead of a cycle). The
event's two boundaries — pre and post — are its two faces; its entropy scale
is the face average. This reading is motivated and consistent but not yet
formally grounded: **registered as premise (C3).**

## 2. Machine results

| Check | Result |
|---|---|
| V1 K3 corpus identity | mean = 1.7321 vs √3 = 1.73205 (0.003%) |
| V2 K12 over-determination | H_b 0.041%, H_a 0.033% — both from (D₀, d_s) |
| V3 unit closure | κ_C identity-consistent; κ_R → 0.227% (= GAP-ZC101-02, unchanged) |
| **V4 sector-blind demand** | **κ_C extraction demands x within 0.047%; κ_R extraction demands x = 1.72812 (0.23%); both → √d_s; no other shared divisor exists** |
| V5 divisor scan (falsification only) | only √d_s passes both sectors; H_a or H_b alone fail (~3.4–3.6%); ln n, d_s, α, β, 1 fail (17–150%) |
| V6 disambiguation | dividing by √|G| (the ZC117 MUB amplitude scale) misses by 55% — √d_s and √|G| are different objects; the conflation guard held |

**Honesty marker on V4:** the κ_C-side 0.001% agreement is partially
tautological (the registered value *is* the K7 formula). The non-tautological
content is: each sector's **extracted** value demands √d_s within its own
known residual (κ_C: 0.047%; κ_R: 0.227%), and the scan shows the demand is
unique — H_a and H_b individually bracket √3 from opposite sides and each
fails both sectors; only their mean lands.

## 3. Status moves (E4-compliant — honest stop below DER)

| Item | Before | After |
|---|---|---|
| GAP-ZC119-01(1) | open, no mechanism | **ADVANCED** — route named (event-entropy unit closure); sector-blind confirmation; sharp falsifiables |
| (C2) of THM-ZC118-01 | carried, bare | **carried with named route**: HYP-strengthened / DER-candidate |
| THM-ZC119-01 dependency set | (C2) bare | unchanged in tier; its carried factor now has a mechanism candidate |
| New sub-items | — | **(1a)** ground (C3) (the two-face mean as the event's scale); **(1b)** lift K3 from simulation-identity (0.003%) to first-principles |

**Not adopted as derived** — the pattern of ZC118 repeats deliberately: form +
mechanism + uniqueness, promotion withheld until (C3) and K3's grounding are
earned. The route's death conditions are stated below; if they survive, the
next promotion lifts (C2) and makes κ_R fully derived with no carried factor.

## 4. Falsification signature

1. **The mean must hold.** Refined simulation (V21-type) or a first-principles
   derivation of H_a, H_b must keep (H_a+H_b)/2 = √d_s at sub-0.1%;
   specifically H_b = π/(2D₀) = 1.67102 and H_a = 1.79309. Any drift kills
   the route cleanly.
2. **No second shared divisor may appear.** If a future corpus quantity with
   nats/event units lands both sectors within their residuals, uniqueness —
   half the route's evidential weight — collapses.
3. **The σ-link is a free test.** The old open hypothesis
   σ_pre/σ_post = √d_s (Part B, 3% gap, "each spatial dimension contributes
   equal geometric variance at threshold") asserts the same per-dimension
   quadrature scale in a third domain (variance). If V21-type runs tighten it
   toward √3, the route gains an E4 domain; if it settles elsewhere, the
   "per-dimension" reading of √d_s weakens.

## 5. The thread worth keeping (observation, untiered)

The session's arc keeps meeting the same shape: ZC117 found **two faces, one
floor** (position/charge); this probe finds the event itself has **two faces,
one scale** (pre/post, mean √d_s). If (C3) is ground-able, the reason the
floor-block's two constants share one root may be that *every* Resolution
event is a two-faced object whose information budget is read at the seam.
Recorded as an observation for the (1a) session; no status assigned.

*Filed by Ougit Jarittum. Instruments: source-read (Part B Master System
K2/K3/K11/K12, σ-pattern; ZC117 MUB context), probe with pre-committed kill
conditions; Ougit end→origin (the sector-blind inversion); Dirac formal track
(dimensional closure argument).*
