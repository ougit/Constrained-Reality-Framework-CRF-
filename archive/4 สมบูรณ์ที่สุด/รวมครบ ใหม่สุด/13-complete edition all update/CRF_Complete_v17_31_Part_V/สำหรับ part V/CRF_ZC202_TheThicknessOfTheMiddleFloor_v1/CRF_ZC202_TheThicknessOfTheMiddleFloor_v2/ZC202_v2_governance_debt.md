# ZC202 v2 — Governance Debt (draft; NOT yet integrated)

Per Start-Session note: governance documents require notification **before**
integration. The items below are raised for your approval. Nothing here has been
written into the master documents. v1 is preserved intact (No-Loss); v2 is a new
file, not an overwrite.

---

## 1. Bug Register (append candidates)

**BUG-ZC202-DEFSLIP** — *definitional*
- **Symptom:** ZC202 v1 defined its object as *order-independent signed product*
  and identified it with XOR = ∅ (THM-ZC202-01). The two are distinct: XOR = ∅
  (*returning*) is a condition on the destination, read by the counting layer in
  full; order-independence is a condition on the sign, the finer act.
- **Extent:** counts in v1 are all correct **as a census of returning sets**;
  only the name and the "act the counting layer cannot perform" reading were
  wrong (in fact inverted — XOR is the quotient's own arithmetic).
- **Fix:** v2 splits the two censuses (THM-01/02/03 returning; THM-04
  order-independent) and adds KILL-DEF to the Pre-Work Audit.
- **Scar:** PM-ZC202-03. **Species:** name inherited from the motivating
  question rather than established on the object (PWA-50 violation).

**BUG-ZC202-SESSION-STEP5** — *reproducibility*
- **Symptom:** Session-journey Step 5 records maximal-commuting-set counts
  d=4 → 35, d=5 → 155. Re-running the **same snippet** gives 15 and 15;
  35 = all 2-dim subspaces of 𝔽₂⁴, 155 = all 3-dim subspaces of 𝔽₂⁵ (the values
  when the isotropy filter does not apply).
- **Extent:** does not affect any compiled paper (ZC202 v1 did not cite these
  numbers). Affects only the session record and any downstream reasoning that
  trusted 35/155.
- **Fix:** correct to 3, 15, 15 = ∏(2ⁱ+1), m = ⌊d/2⌋. The conclusion
  "three systems ≠ three axes" is unchanged; only the accompanying figures were
  wrong.
- **Note:** the Output block in the session file disagrees with its own code —
  flag as a copy/paste artefact, not a computation error.

---

## 2. PWA Note (append candidate)

**PWA-51 (proposed) — Name-After-Count, not Name-After-Question.**
Before naming a census/collection, establish the counted set's identity by a
direct count of *every* candidate reading of the defining phrase, and attach the
name to the reading the numbers actually match — never to the reading the
motivating question used. Trigger: any object whose name is a phrase carried in
from "what we were looking for." This is the count-layer instance of PWA-50
(Identity Before Connection); ZC202 v1 is its first registered failure
(PM-ZC202-03).

*(If you prefer not to open a new PWA number, PM-ZC202-03 can cite PWA-50
directly and this proposal is dropped.)*

---

## 3. GAP register (status change)

**GAP-ZC202-01** — re-addressed, still Open.
- v1 address: "the three selectors' common under/peak-at-3/decay shape."
- v2 address: the shared shape is sharpened to **"a fixed feature meets a moving
  feature exactly once, at d_s = 3"** (fixed rank 4 vs moving middle n/2), the
  same form as ZC197's family-line touch. The structures q, β, Arf belong to the
  **order-independent** census (THM-04), which is where ancestry should be
  tested — not the returning-set profile, which depends only on n = 2^d
  (NOT-ZC202-04 / PM-ZC202-04).

---

## 4. Correspondence Ledger (append candidates)

| CRF object | standard counterpart | tag |
|---|---|---|
| returning set (XOR = ∅) | codeword of the sum-zero code on 𝔽₂ᵈ | ANALOGOUS |
| profile p[k] | weight distribution of that code | ANALOGOUS |
| generating function F(x) | MacWilliams identity for the code | ANALOGOUS |
| order-independent set | pairwise-commuting Pauli-type set; maximal = Lagrangian | ANALOGOUS |
| the three maximal T_i | mutually unbiased / complementary bases of Cl(3,0)≅M₂(ℂ) | ANALOGOUS |

---

## 5. New buildable object (for the forward-vision pass, not a debt)

**Proposed ZC203 — "The Order-Blind Acts Are the Contexts."**
- Object: the order-independent census (THM-ZC202-04), in its own terms.
- What it buys: q, β, Arf finally have a load-bearing role (they generate *this*
  census, unlike the returning-set profile), so GAP-ZC202-01 can be asked with
  the right invariants in hand.
- Address already derivable: census B = (1,8,16,12,3) at d=3; C = (1,1,0,L,L)
  with L = #Lagrangians; the tie to the measurement contexts is exact.
- Guard: the external "22 vs 24" sign-section gap is **not** verified — do not
  import it into ZC203 without an independent check.
