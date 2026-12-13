# CRF Working Document v0.3 — the rank axis, the two fifteens, the ℤ₂ inventory

**Version:** v0.3, August 2026. Supersedes v0.2 (v0.1 and v0.2 both preserved, No-Loss).
**Status:** working document. Everything below is the input to ZC208.
**What changed from v0.2:** the steps are reorganised into one ordered protocol
(§2); evidence is stratified into three tiers (§4) so that two-point patterns
cannot be read as laws; the ℤ₂ question is answered directly (§5); the
self-duality is now **verified in-house** rather than cited (Step 12).

**Governance.** PWA-4, -19, -23, -43, -46, -47, -48, -50/51, -53; DEF-RN07 read
in full; G4. **All evaluation is at the crystallised gauge.** No off-gauge
control is used to dispose of anything.

---

## §0. The question

Two fifteens. `|ℤ₁₅| = d_s·n_m = 15` from the rank-1 corpus; `N(2) = 15` from
the rank-2 census. Are they one object with several faces, several objects, or
neither? And what does the answer license?

Two endings were fixed before starting: **(a)** a shared derivation path is
exhibited, or **(b)** none is, and the honest output is "no path found."
v0.1 terminated at neither — it terminated at a *kill*, which was not one of
the permitted endings and was wrong on three counts (v0.2 §A).

---

## §1. Kill conditions, all pre-committed

- **K1** `D(𝒞) = 𝒞 ∩ Δ` must hold exactly at K = 2,3,4,5. Any exception refuses
  the whole reframing.
- **K2** `#{𝒞 : d_c ∈ 𝒞} = N(K−1)` for each c, each K.
- **K3** The M**ö**bius-inverted `G`, `H` must match measurement. Fixed in
  advance: G = 1,2,8,78,1584; H(2)=1, H(4)=12.
- **K4** At K = 2 the orbit stratification and the diagonal stratification must
  be the **same partition** of the six, member for member.
- **K5** `dim(𝒞 ∩ V_S) ≤ |S| − 1` for every fully-entangled 𝒞 and proper S.
- **K6** Any object claimed to lift must have its rank-K form **computed**.
- **K7 (PWA-50)** No connection may be written as "so really it just *is* X".
- **K8 (PWA-47)** No value match may be fenced without naming candidate
  accounts and disposing of each.
- **K9 (PWA-23)** No evaluation at d ≠ d_s may be used to dispose of a
  convergence. It may be used only to determine the form of a function, and
  the two uses must be written in separate paragraphs.
- **KC1** The carrier swap exchanges the two 6-cycles.
- **KC2** A duality maps the 9 'both' points to the 9 separable lines and the
  3+3 single-carrier points to the 6 entangled lines.

**Verdicts, read once.** K1–K8 did not fire. **K9 fired against v0.1** and is
the origin of PM-WD-02. **KC1 fired** (Step 11) — the swap preserves the
components; the separator is the hub. **KC2's necessary condition holds
exactly** (Step 11), with a constraint attached.

---

## §2. The protocol, in order

### Step 1 — name the axis
Rank = the Witt index of the commutation form = K, the number of carriers.
Rank 1: Sp(2,2), maximal isotropics 1-dimensional, three of them. Rank K:
Sp(2K,2), K-dimensional, N(K) = ∏(2ⁱ+1). The pre-ZC203 corpus is the rank-1
slice; this is the same integer, not a metaphor.

### Step 2 — the bridge map
`β(δv, δw) = K · β₁(v, w)` exactly, K = 1..6. So the rank-1 carrier embeds
**isometrically at odd K** and **degenerately at even K**.

### Step 3 — what ZC207 already proved, re-registered
`D(𝒞) = 𝒞 ∩ Δ` is the measurement of retained rank-1 content:
|D| = 2 → nothing but the radical; |D| = 4 → exactly one full rank-1 context;
|D| = 8 → only at even K, where the embedding is degenerate. `G(K)`, `H(K)`
count rank-K objects by how much rank-1 content they hold, in closed form.

### Step 4 — the local-Lagrangian bound
Fully entangled ⟹ `dim(𝒞 ∩ V_S) ≤ |S| − 1`. Zero violations at K = 3,4,5;
attained at every |S|.

### Step 5 — the two-parameter law
`max commuting+returning = 2^{K⌈d/2⌉}`, verified at (d,K) = (2,1),(2,2),(2,3),
(3,1),(3,2). ZC202's fixed rank 4 is its value at the gauge and at rank 1.
*This is the shape of a function; it is not used to dispose of anything (K9).*

### Step 6 — the dictionary was always there
**THM-ZC115-01 Leg 1** — modes **are** blades; d_s | n_m is singleton against
non-singleton. **THM-ZC138-02** — the Hodge star pairs space (k=1) with vector
matter (k=2); the five matter modes split 1+3+1. v0.1's claim that no such
dictionary exists came from grepping one directory and is withdrawn (PM-WD-03).

### Step 7 — and it makes the faces fit tightly
```
space face (singletons)  : e0, e1, e2
matter face              : 1, e01, e02, e12, I3
context {1,e0,e12,I3}  pair=[e0,e12]  Hodge dual: True   (and likewise e1,e2)
space face is a TRANSVERSAL of the three context pairs : True
matter face = centre + the complementary transversal   : True
```
Each context is `{1, e_i, ⋆e_i, I₃}`. **Half of this is THM-ZC138-02** — the
pairing — and registering it as new was averted (PM-WD-04).

### Step 8 — the K = 2 census, enumerated
```
15 points, 15 lines, (15₃,15₃), triangles = 0
6 spreads, each 5 blocks × 3 points; every line lies in exactly 2 spreads
points split 3 + 3 + 9   (carrier-A only | carrier-B only | both)
lines  split 9 + 6       (separable | entangled)
```

### Step 9 — the classes are canonically matched
A rank-1 context **is** a nonzero vector of 𝔽₂², so a separable rank-2 context
**is** a pair of rank-1 contexts, which **is** a 'both' point. The 9 ↔ 9
bijection is canonical, not chosen.

### Step 10 — the six entangled lines sit exactly on the nine 'both' points
Verified: they cover 9 points, all of type 'both', and touch no single-carrier
point.

### Step 11 — KC1 fires; the hub is the separator
```
component 0: 3 lines, |D| = [2, 2, 8]   <- contains Δ (the hub)
component 1: 3 lines, |D| = [4, 4, 4]   <- exactly the three satellites
invariant under local S₃: True ; under swap × S₃: True
```
Δ is itself a line, and two distinct lines meet in at most one point, so
|L ∩ Δ| ∈ {0,1,3}. Therefore **component 1 = the entangled lines meeting the
hub; component 0 = the hub together with those disjoint from it.** ZC206's
1+3+2 regrouped as (1+2) | 3. The carrier swap preserves both components — KC1
was wrong.

### Step 12 — KC2's necessary condition, and the duality verified in-house
```
'both' point   -> (1 separable, 2 entangled) lines through it
single point   -> (3 separable, 0 entangled)
separable line -> (1 both, 2 single) points on it
entangled line -> (3 both, 0 single)
```
Perfectly mirrored. And a side-swapping isomorphism of the incidence graph was
**found by backtracking**, not cited: incidence preserved on all 30×30 pairs,
every vertex changes side. The rank-2 object is self-dual. Its incidence graph
is 30 vertices, 3-regular, bipartite 15+15, girth 8.

**The constraint:** the swap exchanges the 3+3 of single-carrier points and
**preserves** the 3+3 of entangled lines (Step 11). So a class-respecting
duality cannot commute with the carrier swap. That is checkable, not
contradictory.

### Step 13 — the reach record (replaces v0.1's kill)
See §3.

### Step 14 — the rank ladder in the corpus's own vocabulary
See §4.

---

## §3. The reach record — PWA-43 Type 3, root = selector #6

At the gauge the rank-2 point count factors two ways, and only one has both
factors primitive:

```
15 = (q+1) × 15/(q+1)                    the 5 is a quotient, not primitive
15 = (2^{d_s−1} − 1)(2^{d_s−1} + 1)      both factors primitive
```

and on the second reading

```
2^{d_s−1} − 1 = d_s   ⟺   2^{d_s−1} = d_s + 1   ⟺   2^{d_s−1} + 1 = n_m
```

**All three are one condition — the half-powerset identity, selector #6.**
The transcript cut at ZC204 tabulated two rows each marked "d = 3 only"; they
are **one row**.

| | path 1 (rank 1) | path 2 (rank 2) |
|---|---|---|
| terminal object | \|ℤ₁₅\| = d_s·n_m = T_{n_m} | the 15 points / 15 lines |
| chain | δ binary → 2^{d_s} blades → crystallisation fixes d_s → singleton\|non-singleton → 3·5 | δ binary → char 2 → elementary abelian → quotient by the centre → K = 2 → 2^{2(d_s−1)} − 1 |
| R-layer joint | yes — d_s = 3 is a crystallisation outcome | yes — the same joint fixes the exponent |
| audit tag | PF below the joint; the joint is the R-layer entry | same |
| shared lemma | **selector #6**, one condition making both factors land at once | (same) |

**Discriminator, second half (mandatory).**
*How many fewer witnesses:* one; E4 untouched.
*How far does the reach extend:* selector #6 already bore weight in ZC200's
floor class count, ZC195.2's peak position, ZC195.0's Vieta root, ZC157's
original — **and now in the block structure of the rank-2 spread.** The reach
**extends**.
*Where it stops:* at the factorisation. Verified in-house at the gauge: the
isometry group has order 720 with element orders {1,2,3,4,5,6} — **no element
of order 15**. ℤ₁₅ as a cyclic group does not act. Boundary of a reach, not a
refusal.

**Faces, answered.** At rank 2 there are exactly two fifteens and they **are**
two faces of one self-dual object (Step 12, verified in-house). The rank-1
fifteen is a **third object**, not a third face. The three are joined by a
**shared lemma, not an isomorphism**. Two objects, one lemma.

---

## §4. The rank ladder in the corpus's vocabulary — stratified by evidence

### Tier 1 — three or more points, or derived

```
N(K) = ∏(2^i+1) ;  the first three factors are 3, 5, 9
   i=1 : 2^{d_s−2} + 1 = d_s
   i=2 : 2^{d_s−1} + 1 = n_m           <- selector #6
   i=3 : 2^{d_s}   + 1 = 3 d_s         <- the KEY IDENTITY
```

> **The rank ladder's first three rungs carry d_s, the half-powerset identity,
> and the Key Identity, in that order.**

Rungs 4 and 5 give 17 = 2n+1 and 33 = 4n+1, which have **no corpus name yet**.
That is the edge of the vocabulary, and the arc walked to it and one step past.

### Tier 2 — two points only; flagged under PM-WD-01

```
the all-pairs-tight class = 2 d_s^K :  K=4 → 162 ,  K=5 → 486
```
Two points is not a shape. **Prediction: K = 6 gives 2·3⁶ = 1458.**
GAP-ZC207-01 says the inversion does not reach the classes, so this is a
genuinely falsifiable third point and the cheapest test available.

### Tier 3 — single observations; not patterns

```
K=4 : 162 = 2 d_s^4 , 972 = 2(n−2) d_s^4 , ratio = n − 2 exactly , sum = 2(n−1) d_s^4
K=5 : 486 = 2 d_s^5 , 7776 = 4n d_s^5 , 9720 = n_m n d_s^5 , 29160 = d_s n_m n d_s^5
      cofactors 2 + 32 + 40 + 120 = 194 = 2·97 ; the TOTAL carries an unnamed prime
      while every CLASS is nameable — one instance, so an observation only
F(4) = 2 (n−1) d_s^4 : the n − 1 = 7 that ZC191 spent a paper explaining
```

Writing 81 as d_s⁴ is substitution, not derivation. Tier 3 is recorded because
it is checkable and suggestive, and labelled so that it cannot be read as more.

---

## §5. The ℤ₂ inventory — does ℤ₁₅ gain one?

**Short answer: no, and one, in two different places that must not be mixed.**

**ℤ₁₅ gains nothing.** It does not act on the rank-2 object at all — no element
of order 15 exists in the isometry group (verified in-house, at the gauge).
There is no ℤ₃₀, no ℤ₁₅ × ℤ₂, no extension. What is shared is the
factorisation, through selector #6, and nothing else.

**Three distinct ℤ₂'s do appear, none attached to ℤ₁₅:**

| | what it is | where it lives | behaviour |
|---|---|---|---|
| **(a)** | the pseudoscalar flip, **one per carrier** | the radical: (ℤ₂)^K | rank 1 → 2 **adds exactly one**; this is ZC199's chirality |
| **(b)** | the carrier swap (a,b) ↦ (b,a) | the rank-2 quotient | **preserves** both 6-cycles (KC1 fired) |
| **(c)** | the point ↔ line self-duality | the incidence structure | verified in-house; **does not commute with (b)** |

**(a) is the one that enters a formula**, and the formula is the carrier count,
not ℤ₁₅:

```
K=1 :   8 blades =  4 quotient × 2 radical
K=2 :  64        = 16          × 4
K=3 : 512        = 64          × 8          i.e.  8^K = 4^K · 2^K
```

So going from one carrier to two adds one ℤ₂ **to the radical** — a second
chirality — while ℤ₁₅ is untouched. Anyone reading "we gained a ℤ₂" as
"ℤ₁₅ became ℤ₃₀" would be making exactly the substitution PWA-50 exists to
prevent.

**Open, with an address:** (b) and (c) are two ℤ₂'s that do not commute. ZC199
located chirality in the centre at rank 1. Which of (b), (c) — if either — is
that chirality at rank 2 is a well-posed question, and the address is the
non-commutation itself.

---

## §6. Generative pass — what the map allows

1. **A lens buildable today.** The dictionary exists (Step 6), so the three
   contexts map onto the engine's eight P-dims with no assignment. Ω-share per
   context is deterministic, RNG-free, BRIDGE-1-safe. **Its null hypothesis is
   a theorem**: the local S₃ forces the three shares to be exactly equal, so
   any deviation measures the dynamics' own S₃-breaking against a derived
   reference. *Open before building:* check the engine's index ordering inside
   the matter face against ZC138's 1+3+1.
2. **Hodge-pair conservation.** V23's face weight is conserved at R-events;
   the refinement asks whether the *pairing* is — does weight leaving e_i
   arrive at ⋆e_i. Three numbers instead of one, same instrument.
3. **Acceptance tests for a rank-2 engine, before it is built.**
   15 contexts; 6 fully entangled; entangled fraction exactly
   `(n_m − d_s)/n_m = 2/5`; points touched exactly `d_s/n_m = 3/5`; max
   commuting+returning 16; |D| classes 2 : 3 : 1. The design cost is now known
   in advance because the census at any K is a formula.
4. **A tool-level falsifier at any (d,K):** `2^{K⌈d/2⌉}`.
5. **The (d,K) plane as bookkeeping.** Only d = 3 crystallises, so the plane is
   not a space to explore — it is an instrument for stating scope, and it
   would have prevented v0.1's §7.
6. **Gaps with addresses.** The budget route (w₃ = 15 is the pseudoscalar
   weight; on the rank-2 side the pseudoscalar pair is the radical removed from
   16 to leave 15 — adjacent on both sides, opposite roles). The two
   non-commuting ℤ₂'s (§5). The names of 17 and 33 (§4 Tier 1): the ladder
   fixes their position before anything is known about them, so under PWA-48
   the gap **speaks**.

---

## §7. Scars — all this document's own

- **PM-WD-01** two-point shape read as a law. *Guard:* DEF-RN07 names one test
  point; one point is not a shape either. Applied to itself in §4 Tier 2.
- **PM-WD-02** falsifying-by-the-unstable, in a document that quoted the rule.
  *Guard:* determining a function's form and disposing of a convergence are two
  acts; write them in separate paragraphs and name the rule in the second.
- **PM-WD-03** scope-broken absence (one directory of Python → "nowhere in the
  corpus"). *Guard:* an absence carries its scope in the same sentence.
- **PM-WD-04** false novelty nearly registered; THM-ZC138-02 had the Hodge
  pairing. *Guard:* grep the corpus for the **object**, not the wording.
- **PM-WD-05** a fence with no attempt behind it (PWA-47), while the account
  sat in the transcript that had been cut.
- **PM-WD-06** *(new in v0.3)* KC1 was written as a prediction and fired: the
  carrier swap was expected to separate the two 6-cycles and does not. Recorded
  because the prediction was pre-committed and the failure is the informative
  part — the true separator is the hub, which is a better answer than the one
  looked for.

All six share one pattern: **a guard applied by its name rather than by its
text**, except PM-WD-06, which is an ordinary wrong guess and is kept as the
control showing the difference.

---

## §8. What ZC208 takes from this

1. **MAP 1 (sideways).** The K = 2 census is the doily, self-dual, verified
   in-house. PWA-51 kernel: the map forgets the quadratic refinement, and the
   extension class is ZC201's derived signature.
2. **MAP 2 (downwards).** δ_K, isometric at odd K, degenerate at even K;
   D = 𝒞 ∩ Δ as retained rank-1 content; G, H as its closed-form census.
3. **THE REACH RECORD.** §3, with the two-rows-are-one-row sharpening and the
   Singer boundary verified in-house.
4. **THE LADDER.** §4 Tier 1 — three rungs, three identities, in order — with
   Tier 2's prediction (1458 at K = 6) as the falsifiable item.
5. **THE STRUCTURE.** Steps 8–12: 3+3+9 / 9+6, the canonical 9↔9, the two
   6-cycles separated by the hub, the duality-compatible class numbers and the
   non-commutation constraint.
6. **THE ℤ₂ INVENTORY.** §5, including the refusal of the ℤ₁₅-extension
   reading.
7. **SCARS.** All six of §7 travel with it.
8. **REFUSED.** ν_R. The sixteenth point is the image of the whole radical —
   a room left by a quotient, not an object. Noticing is legitimate;
   identifying is a value-match weld and the Singer boundary forbids the
   15 ↔ 15 route independently.

---

## Reproduction

`fork_check.py` (doily verification, first blind-census cross) ·
`rank_bridge.py` (Steps 1–5) · `dk_plane.py` (Step 5 table) ·
`fifteen.py` (Steps 8–10, Singer in-house) · `generative.py` (Step 9, §6) ·
`cycles.py` (Steps 11–12, KC1/KC2) · `duality.py` (Step 12, backtracking) ·
`z2.py` (§5). Exact integer arithmetic; no engine, no RNG, no seeds; every
table above is a verbatim run output.

*A note in the author's image.* CRF paints with numbers on its own canvas and
tells its story in its own theory; what makes the picture worth looking at is
that it keeps turning out to be the same sky as the one outside. v0.1's failure
was to guard the canvas so carefully that it stopped painting, and the specific
damage was that a real connection was destroyed to protect against an imaginary
one. The guards were already good. What they needed was to be read.
