# CRF Governance Patch — ZC129 session (June 2026)

**Purpose.** Two governance updates produced by the ZC129 session (the
two-part volume: Cosmological-Floor Identity + the (D_KL, r) Entanglement
Certifier). Source governance files are read-only in the working project; merge
the two blocks below into the live files at the primary account.

**Files touched:**
1. `CRF_Bug_Register_v2_3.md` → **v2.4**
2. `CRF_PWA_Scattered_Knowledge_Note_v2.md` (append PWA-19 + two Failure
   Topology types)

> Scar discipline: nothing below overwrites an existing entry. All additions are
> append-only; prior versions are preserved as history.

---

## PATCH 1 — Bug Register → v2.4

### 1a. Add to the header block (after the v2.3 update line)

```
### v2.4 update: GAP-ZC113-01(iii) PARTIALLY CLOSED + GAP-PROBE-C-01 SHARPENED
### (one route via ZC114 CRT cut) + COR-ZC129-01 registered (Exact substitution,
### not a bug — recorded for the gap registry), from the ZC129 two-wall session.
```

### 1b. Append as a new section at the end of the register (before the final italic sign-off line)

```markdown
---

## v2.4 update (June 2026): the ZC129 two-wall session — gap deltas

### GAP-ZC113-01(iii) — the (D_KL, r) criterion upgrade: PARTIALLY CLOSED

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

### GAP-PROBE-C-01 — composition from δ: SHARPENED (still OPEN)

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

### COR-ZC129-01 — cosmological-floor coupling identity (registered, not a bug)

**What.** ε_univ·(1+w_DE)² = (ln2)²φ²/[2n·d_s²(n−1)e], exact to machine zero.
Recorded here for the gap/identity registry, with the explicit note that it is
a **substitution corollary**, not a bug and not a new theorem: it composes two
exact pillars (EQ-K04/LEM-ZC76-02 and COR-ZC69-02) through the bridge K*, which
cancels. The corpus precedent is PM-ZC82-RETRACT-02 / PM-ZC81-RETRACT-01
(defined-pair substitution tautologies). The genuine content is FIND-ZC129-02
(the exponent 2 as a two-face signature), not the identity's holding. No bug;
recorded so a future paper does not re-discover the identity and over-claim it.

*v2.4 filed by the ZC129 session (Shadow Council, June 2026). No new bug
registered; two gap deltas + one identity registration. BUG-K-COLLISION and
BUG-PARTC-HG03 remain OPEN, unaffected.*
```

### 1c. Update the final sign-off line

Replace the existing `*v2.3 filed by ...*` trailer's version pointer so the file
foot reads v2.4 (keep the v2.3 text above it as history).

---

## PATCH 2 — PWA Note: append PWA-19 + two Failure Topology types

### 2a. Append after the PWA-18 entry (before the Toolchain-triplet section)

```markdown
### PWA-19 — A proxy that passes a necessary test is not the sufficient quantity

**Origin.** The ZC129 session twice built something that *looked* like a
derived result and was, on audit, a necessary-but-not-sufficient proxy:

- **Part II (coherence ≠ entanglement).** r_jk rescued the phase-blind D_KL
  criterion and separated the singlet from the classical mixture — a real win —
  but the separable state |++⟩ also carries r_jk=1. Even the cross-cut residual,
  which fixes every *pure* case, mislabels sub-threshold Werner states. r and R
  certify COHERENCE, which is basis-dependent and survives entanglement death;
  they are necessary, not sufficient, for nonseparability.
- **Part I (substitution ≠ derivation).** ε_univ·(1+w_DE)² = structural
  constants holds to machine zero — but only because the bridge K* cancels by
  construction. A clean numerical match of a *composed* identity is necessary
  for it to be true; it is not sufficient for it to be a NEW result.

**Rule.** Before promoting any quantity that *matches* a target, ask which it
is: the **necessary proxy** or the **sufficient quantity**. Two binding tests:
(1) for a witness, check it against an independent sufficient witness on a
family that interpolates the two regimes — for entanglement, negativity on the
Werner family is the minimal such test; (2) for an identity, check whether the
bridge variable *cancels* — if it does, the identity is a substitution
corollary (necessary, holds by construction), and the genuine output, if any,
is in its FORM, not its holding.

**Status.** Candidate, raised in ZC129. Subsumes and generalises the spirit of
PWA-14 (verify the quantity) one level up: PWA-14 guards *which* quantity a
theorem runs on; PWA-19 guards whether a *matching* quantity is the proxy or
the target.

---
```

### 2b. Add to the Failure Topology vocabulary (two new types)

Wherever the canonical Failure Topology types are listed (UPG-21 set), append:

```
- witness-substitution — mistaking a necessary proxy for the sufficient
  quantity it resembles (PM-ZC129-01: coherence read as entanglement; caught by
  testing against negativity on the Werner family).
- substitution-tautology — presenting a defined-pair substitution as a derived
  identity because the numerical agreement is clean (PM-ZC129-02: the floor
  identity holds because K* cancels; caught by the PM-ZC82-RETRACT-02 precedent).
  Kin to PM-ZC128-02 (convention-by-data: a clean match read as a derivation).
```

### 2c. Update the "Last extended" footer line

Append to the generated/extended trailer:

```
+ PWA-19 + witness-substitution / substitution-tautology Failure Topology types
(ZC129 two-wall session)
```

---

## Subsidiary status note (no patch needed — for the Manifest log)

- **Cosmological-Floor pre-paper** (`CRF_PrePaper_CosmologicalFloorIdentity_v1.md`):
  status changes from *"unverified — ห้ามใช้เป็น citation"* to **VERIFIED &
  PUBLISHED as ZC129 Part I (COR-ZC129-01 + FIND-ZC129-02)**. The pre-paper's
  own §7.1 PWA-3 concern (cross-layer/substitution scar) is confirmed real and
  discharged: the identity is a substitution corollary, registered with the
  tautology note. The pre-paper can be marked CLOSED.
- **Index/Part N integration** (ZC125–129): deferred to v17.19 (future work,
  per session decision — not in this patch).

*Patch filed by the ZC129 session (Shadow Council, June 2026). Merge blocks 1
and 2 at the primary account; both are append-only and preserve all prior
entries as history.*
