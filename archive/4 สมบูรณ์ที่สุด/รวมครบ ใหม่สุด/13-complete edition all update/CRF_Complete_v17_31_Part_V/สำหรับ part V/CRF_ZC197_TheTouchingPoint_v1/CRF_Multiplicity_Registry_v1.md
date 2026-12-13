# CRF Multiplicity Registry v1

**Status:** working draft, not ratified. Assembled by reading only; no engine run.
**Purpose:** collect, in one place, every CRF object that exists in more than one
form — so that the tools the corpus already built for handling multiplicity can
actually be applied to it.
**Governing rules:** PWA-48 (an assembly is what reveals an absence), PWA-43
(convergence categories), DEF-RN07 (over-weld ban), PWA-45 (era discipline).

**Reading scope (G4).** Rows sourced from: Part A, Part B, Part U (ZC183–190),
ZC191, ZC192 v2, ZC195.0/.1/.2, Index v17.29. Parts C–T were not swept for
further members. **The registry is therefore a lower bound on every count below,
and no row's list may be treated as complete.** ZC192 v2's own scar is exactly
this: v1 said "four allocations" and the fifth was in a source v1 had read.

---

## 1. The registry

### 1.1 — Seventy-two: five allocations, two species

Source: ZC192 v2, census table (rows A–D from v1, row E new in v2).

| | statement | source | species |
|---|---|---|---|
| A | 72 = 2·T₈, T₈ = 36 | Part A, K35 discovery | comparison |
| B | 72 : 56 = (n+1) : (n−1) | Part B, K35–K38 | comparison |
| C | 72 = 0 + 21 + 36 + 15 | Part B, form structure | split |
| D | 72/d_s = 7 + 17 | ZC191 | split |
| E | 72 : 30 = n(n+1) : n_m(n_m+1) | Part B, sector budgets | comparison |

**Species test (ZC192 v1's own):** does the right-hand side sum to the left?
D: 21 + 51 = 72 ✓ split. E: 72 − 30 = 42, not a share of anything registered
→ comparison.

**Identity of the object:** 𝒢²/ε₀ = n(n+1) = 72 — the gravity coupling
combination (Part B; entry point of ZC191).

**Census status:** OPEN — GAP-ZC192-02. Closing it needs a derivation of what
*form* an allocation can take, not a longer search.

### 1.2 — Twenty-one: three appearances, one object

Source: THM-ZC185-01, OBS-ZC185-02.

| | reading | neighbourhood |
|---|---|---|
| 21a | T₆ = 21, inclusive pairing of the six non-units of ℤ₁₅ | selector 1 (via ZC134 counting bridge) |
| 21b | Killing-form entry count of grade-2 bivectors, C(6,2)+6 | selector 5 |
| 21c | grade-1 form weight, 3×7 | selector 3 |

**Verdict:** the agreement is **forced**, reducing to 2^(d−1) = d+1, unique at 3.
The three are one object counted three ways — **deflationary**: fewer independent
witnesses, not more.

**Fence carried (BUG-OVERREAD):** 21c is 3×7 by its own bookkeeping; 21a is
**not** 3×7. Twenty-one is a shared *corner*, not a shared *factorisation*.

### 1.3 — d_s = 3: six selectors, disjoint machinery

Source: OBS-ZC185-01 — "in one registry for the first time".

| # | selector | machinery | status |
|---|---|---|---|
| 1 | SO(3) instability | non-commutativity (n≥3) ∧ rank-one Casimir (n≤3) | THM, Part B |
| 2 | simulator | measured spectral dimension 3.031 | OBS, GeomLock lineage |
| 3 | form-consistency curve | L(d) = d/2 + 3/2 crosses n = d only at 3 | THM-ZC138-01 |
| 4 | Key Identity | 3d = 2^d + 1 | THM, T-canonical |
| 5 | Lorentz-closure balance | grade-1 = grade-2 of Cl(d,0), d = C(d,2) | verified ZC185 (was latent-OBS, ZC134) |
| 6 | half-powerset | 2^(d−1) = d+1; forces the partition-72 coincidences | ZC157 + THM-ZC185-02 |

**NOT YET DONE:** none of the six has been classified under PWA-43. See §3.

### 1.4 — Thirty-six: two forms, coinciding only at the gauge

| | reading | source |
|---|---|---|
| 36a | T₈ — the triangular number of the mode count | Part A (row A of §1.1) |
| 36b | w₂ — the grade-2 form weight | Part B (row C of §1.1) |

**NOT-ZC192-01:** w₂ = T_n is **not** an identity. There is one quadratic
2w₂ = 2T_n whose roots at the crystallised dimension are {d_s, 2^(d_s)} = {3, 8}
— the matter-free configuration and the realised mode count. The two thirty-sixes
are distinct objects that meet on one line.

Further form on record (ZC191–195 arc): 36 = 6², with 6 = 2d_s = n_m + 1.

### 1.5 — Fifteen: group order and top-grade weight

| | reading | source |
|---|---|---|
| 15a | \|ℤ₁₅\| = d_s · n_m — the group order | COR-ZC159-01, family-wide |
| 15b | w_{d_s} — the top-grade form weight (term 4 of row C) | Part B |
| 15c | T_{n_m} = T₅ — triangular number of the matter count | ZC195.1 |

**COR-ZC195.1-01:** w_{d_s} = \|ℤ₁₅\| **iff** the Key Identity. 15a = 15b holds
on one line only. That 15a is *additionally* T₅ (15c) holds on that same line.
The weight is borne by the two fifteens **being the same number**, not by either
of them separately.

### 1.6 — Thirty: the matter sector's own budget

30 = n_m(n_m+1) (row E) = 2T₅, with four equivalent forms on record including
2·d_s·n_m. Members not yet separated by species.

### 1.7 — Seventeen: several coats, one quantity

Source: OBS-ZC191-01.

Readings: 2n + 1, and n + d_s². Their difference vanishes **identically** under
n = d_s² − 1. Not competing hypotheses; one quantity seen from several
constructions. **This row is the template for the whole registry** (see §2.1).

### 1.8 — The mirror: a second coordinate on every grade position

Source: THM-ZC195.2-01.

σ: k ↦ n − k sends the grade block [0, d_s] to [n_m, n]. Separation
= n − 2d_s − 1 = 1 at the gauge (half-powerset). Every entry of row C therefore
has a reflected position, and the reflected positions have **not** been given
readings.

---

## 2. The installed applications

Each of the following is a general-purpose method the corpus built, wrote down,
and — so far as this registry's reading scope shows — **ran exactly once, in the
paper that installed it.**

### 2.1 — "The difference is an equation" (ZC191, OBS-ZC191-01)
When one quantity has several closed forms, do not ask which is correct. Set two
forms equal; the resulting condition is a theorem about what forces them to be
the same object.
**Run on:** 17. **Never run on:** 72's five allocations (ten pairs), 36's two,
15's three, 30's members.

### 2.2 — "Object or notation?" (ZC193)
Ask whether any downstream statement changes depending on which member is used.
If none does, the multiplicity is a property of the writing, not of the object.
**Run on:** the scalar grade's zero (verdict: notation). **Never run again.**

### 2.3 — Species taxonomy (ZC192)
Classify each statement as split (composition) or comparison (relation to another
object), by the test "does the right-hand side sum to the left?"
**Run on:** 72. **Never run on:** 21, 36, 15, 30, d_s.

### 2.4 — PWA-43 convergence categories
(1) independent domains, separate objects; (2) independent domains, one object
= cross-formalism robustness; (3) multiple paths, shared root = reach of the root.
**Run on:** nothing yet. **Its designed input — the six d_s = 3 selectors —
sits collected and unclassified in OBS-ZC185-01.**

### 2.5 — The selector registry (ZC185)
A statement "this equation about d holds only at d = 3" is a *selector*; membership
is promoted by a second independent domain (THM-ZC185-02's move for 2^(d−1)=d+1).
**Run on:** collection. **Never run on:** promotion of the remaining five.

### 2.6 — The mirror σ (ZC195.2)
**Run on:** the grade block. **Never applied to** the allocations of §1.1, whose
entries all live on grade positions that now have reflected addresses.

---

## 3. What the assembly shows is absent

Stated per PWA-49 — each gap given an address, i.e. what pre-existing structure
fixes its position:

**GAP-M-01 — the six selectors are unclassified.** PWA-43 exists precisely for
a set of paths converging on one value. OBS-ZC185-01 gathered them and stopped.
Until each of the six is typed (1/2/3), "six independent reasons" is a count of
*appearances*, not of *witnesses* — and THM-ZC185-01 already demonstrated, for
the three twenty-ones, that appearances can collapse. Address: OBS-ZC185-01
table, one column short.

**GAP-M-02 — 72's ten pairwise differences are uncomputed.** §2.1's method plus
§1.1's five rows define ten conditions, none written. Address: the census table
of ZC192 v2 has rows but no pair structure.

**GAP-M-03 — the mirror positions have no readings.** Row C assigns a weight to
each of k = 0,1,2,3; σ gives each a partner in [n_m, n]; the partners are unread.
Address: THM-ZC195.2-01 supplies the map, row C supplies the entries, and nothing
joins them.

**GAP-M-04 — no object-or-notation verdict outside ZC193.** Every row above is
currently reported as though its multiplicity were structural. §2.2 is the test
that would decide, and it has not been applied to any of them.

---

## 4. What this registry does NOT claim

- It does not claim any row is complete. Every count is a lower bound (see scope).
- It does not claim the multiplicities are structural. §2.2 has not been run.
- It does not propose that any two rows are related. No cross-row statement is
  made here; DEF-RN07 governs any that is later proposed.
- It is not a finding. It is the input a finding would need.
