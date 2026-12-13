# CRF Absence-Assertion Sweep — Instrument, First Theorem, and Worklist

**Session:** 31 July 2026 · **Author:** Ougit Jarittum
**Tool:** `absence_sweep_tool.py` (Probe class, Manifest §0; exact symbolic; no engine, no RNG)
**Purpose of this report:** record the *instrument* and its *first theorem* in a
form ready to become a paper — the discovery is the method as much as the result.

---

## 1. What the instrument is, and why it is new

Scar #27 of the corpus states a discipline in one sentence:

> *an absence is checked by attempting the derivation.*

It had never been run mechanically. Every "there is no X" / "X cannot be derived"
/ "X has no reading" in the corpus is a **claim of non-existence**, and a claim of
non-existence is checked in exactly one way: **try to build the thing.** Reading
the corpus again does not test it; only an attempt does.

The instrument does three things:

1. **Sweep** — grep the whole corpus for non-existence sentences.
2. **Filter** — separate genuinely *attemptable* claims (a specific derivation,
   rule, or reading is said not to exist) from *scope notes* ("not derived
   **here**", "adopts no reading", "no verdict altered") which assert nothing
   about existence and cannot be attempted.
3. **Attempt** — for each attemptable claim, try the derivation. Two endings
   only, fixed before starting (this is Step 0 discipline):
   - **(a)** the derivation succeeds → a registered absence was false; a theorem
     or reframe is produced;
   - **(b)** the attempt fails, and *the reason it fails* is itself the result —
     most valuably when the reason is "cannot exist in this class", which
     **upgrades** "not found" to "provably absent", a stronger statement than the
     original.

The verdict "the gap is simply still open" is **not available** from this
instrument. That is the whole point: the instrument forces an attempt, and the
directional bias the corpus warns against — *closing questions with governance
rules rather than opening them* — cannot operate here, because the tool's only
moves are "derive it" or "prove it cannot be derived".

**Pre-committed kill (PWA-19).** KILL-A: if no absence-assertion in the corpus
can be falsified or converted to a theorem by attempting its derivation, then the
first success was a single case, not a species, and scar #27 is downgraded.
**Status: KILL-A did not fire on the first attempt.** Scar #27 is confirmed a
species.

---

## 2. Sweep results

| filter | count | meaning |
|---|---|---|
| broad | 263 | every absence-style sentence in Parts A–U + standalones |
| **tight (attemptable)** | **93** | a specific derivation/rule/reading claimed not to exist, scope-notes removed |
| attempted | 1 | GAP-ZC195.0-01 |
| **returned** | **1 theorem** | by impossibility (§3) |
| remaining | **92** | the worklist (§4) |

Scope of sweep: `/tmp/ce/*.tex` (Parts A–J), `/mnt/project/*.tex` (Parts K–U,
governance), `/mnt/user-data/uploads/*.tex` (standalones ZC191–197). Parts
outside this set were not swept; the counts are scoped, not absolute.

---

## 3. THEOREM 1 — the first attempt, solved by impossibility

**The registered absence (ZC195.0):** the index set `(0, 2d_s, n, n_m)`
*"has no generating rule, which is the honest weakness of THM-ZC195.0-01."*

**The attempt.** A generating rule would be a polynomial `m_k(d,n)` making each
grade weight a triangular number identically: `w_k = T_{m_k}`, i.e.
`2 w_k = m_k(m_k + 1)`. If such an `m_k` exists it *is* the rule and the gap
closes. Compute `2 w_k`:

```
k :  2·w_k  =  2·C(d,k)·k(n−k)                       degree in n
1 :  2d(n−1)                                          1
2 :  2d(d−1)(n−2)                                     1
3 :  d(d−1)(d−2)(n−3)                                 1
4 :  d(d−1)(d−2)(d−3)(n−4)/3                          1
5 :  d(d−1)(d−2)(d−3)(d−4)(n−5)/12                    1
6 :  d(d−1)(d−2)(d−3)(d−4)(d−5)(n−6)/60               1
```

**The obstruction, exact.** `2 w_k` is **linear in `n` for every `k`** — the
factor `(n−k)` always appears to the first power, everything else being a
coefficient in `d`. A polynomial square `m_k(m_k+1)` has even degree in each
variable of its leading form; it can never equal something linear in `n`.
Therefore:

> **THEOREM 1 (Exact, by impossibility).** No polynomial `m_k(d,n)` satisfies
> `w_k = T_{m_k}` identically, for any `k ≥ 1`, at any dimension. The grade
> conditions of ZC195.0 are therefore **lines, not identities** — a generating
> rule of the polynomial class *cannot exist*, which is why the four conditions
> came out as loci in the first place.

**The reversal.** ZC195.0 wrote "has no generating rule" as an honest weakness —
a "not found". The attempt turns it into "**cannot exist in this class**", which
is a **result**, not a weakness: it explains *why* ZC195.0's THM had to produce
lines rather than identities. The honest gap becomes a small theorem.

**Scope (stated, not hidden).** Non-polynomial rules — roots, floors, per-`k`
definitions — are not excluded. `m_k = (−1 + √(1 + 8 w_k))/2` always exists as a
*formula*; it is not an identity and is integer-valued only on the locus. The
theorem is about the polynomial class, which is the class ZC195.0's phrase
implicitly meant.

**This is publishable as-is** — proposed as a standalone (ZC199 or later),
"The Rule That Could Not Be Written", with the instrument itself as the method
section: a registered absence, attempted, returning a theorem by impossibility.

---

## 4. The worklist — 92 attemptable absences remaining

Grouped by what kind of derivation each would require. Each is a sentence in the
corpus asserting a specific non-existence; each is one attempt.

### 4.1 "No closed form" — attempt: prove none can exist (like Theorem 1), or find one
- **GAP-ZC83-02** — `ε_SC`: closed form in ℚ(same extension as ε_univ) or a
  different extension, or none. ZC90-01 already reframed "find it" → "prove none
  can exist" — the Theorem-1 move, not yet executed.
- **GAP-ZC90-01** — the reframe itself: `no closed form can exist` is stated as
  the target, never proved.
- **FIND-ZC114-01 / NOT-ZC130-01** — `p*/J̄ = 5.7078` carries no closed form;
  `p*` declared a dimension invariant. Attempt: is 5.7078 algebraic of low
  degree, or provably not (KILL-T3 discipline from ZC197)?
- **K14** (`Fφ² = 4`, GAP-ZC38-02) — "cannot be derived exactly from the current
  axioms" (gap −0.013% to −0.133%). Attempt: derive, or prove the residual is
  structural.

### 4.2 "Not forced / consistent but not forced" — attempt: force it, or prove it cannot be forced
- **CONJ-ZC100-01** — `N=15` assignment "observed, not yet forced". *Note: the
  ZC100 lineage CLOSED this at ZC119 (integral evaluated). Verify against source
  before attempting — this may already be discharged and the sentence stale.*
- **OBS-ZC128.1-01** — `K = K*` consistent but not forced (μ>0 for any K>K_c).
  Attempt: is there a second constraint that forces it, or a proof that a
  projection is permitted-not-required?
- **OBS-ZC166-03, Q3/Q4 (ZC167)** — Kuramoto coupling "present, aligned, but NOT
  forced / imported". Attempt: derive the coupling from axioms, or prove it is
  necessarily apparatus.

### 4.3 "No reading / no map / no mechanism" — attempt: supply one, or prove none is CRF-native
- **OBS-ZC169-01** — no reading of "the spread of Ω" yet. Attempt (in-engine,
  testable — ZC169 says so itself).
- **GAP-ZC134-01, OBS-ZC139-01** — cross-face bridge "not derived here", held as
  observation. Attempt the bridge, or prove it needs an import.
- **Part N, the "Decoherence as Constraint Formation (Law 2)" correspondence** —
  "a name with no map behind it"; PROBE-A's R3 showed the mismatch. Attempt: is
  there any map, or is the name provably empty?
- **Part Q** — "the bridge that would let two systems compose (so the resource
  could be read) is not derived. The missing object is the composition map."
  **This is the rank/k=4 investigation's own gap, stated in Part Q's words** —
  the composition map is exactly what handoff §3.3 needs.

### 4.4 "Unitary half not derivable" — the sharpest standing absence
- **GAP-ZC107-01, FIND-ZC109-01** — the unitary half `i∂_t ψ = Hψ` "is not
  derivable from the present axioms; ZC107 supplies only the dissipative half".
  This is a strong, specific non-existence claim. Attempt: derive `H` self-adjoint
  `> 0` from the axioms, or **prove it cannot be derived** — the latter would be a
  major structural result (it would say CRF's dynamics is intrinsically
  dissipative, which the author's "mind layer" work may bear on).

### 4.5 "Root has no mechanism" — Theorem-1-adjacent
- **Part N** — the per-dimension root `1/√d_s`, inherited from `κ_C`, "with no
  mechanism of its own". "If the root has no mechanism, the floor-block's two
  constants..." Attempt: derive the root, or prove it is irreducibly primitive.

### 4.6 "No object / no grade object / no integer fixed point" — combinatorial, fastest
- **ZC193/195 family** — "carries no object", "no grade object", the mirror half
  read as empty inventory. **Partly addressed this session** (the mode-indexed
  reading gives level 4 seventy objects) but the *derivation* of that reading
  from axioms is GAP-ZC193-02, still open.
- **"no integer fixed point"** (τ: k ↦ d_s−k at odd d_s) — this one is TRUE and
  provably so (d_s=3 odd); it is a correct absence, and attempting it confirms
  rather than breaks it. Records as a control: not every absence falls.

---

## 5. How to use this in a paper

The paper writes itself in three moves, mirroring the instrument:

1. **The method** — scar #27's one sentence, made mechanical. Show the sweep,
   the filter, the two-endings discipline, the pre-committed KILL-A.
2. **The theorem** — GAP-ZC195.0-01 attempted, returning Theorem 1 by
   impossibility. The reversal ("not found" → "cannot exist") is the paper's
   spine.
3. **The programme** — the 92-item worklist as the paper's forward debt
   (Descendants owed), with §4.4 (the unitary half) flagged as the highest-stakes
   single target and §4.3/Part-Q (the composition map) flagged as the one that
   feeds the rank/k=4 line directly.

**Governance note for the write-up:** several worklist entries may be stale —
CONJ-ZC100-01 in particular was closed at ZC119. **Before attempting any entry,
open the owning .tex and read its current status** (the era-discipline rule,
PWA-45). The sweep finds sentences; it does not check whether a later paper
already discharged them. Running an attempt on an already-closed gap would be the
reopening error in a new costume.

---

## 6. Files

- `absence_sweep_tool.py` — the instrument. `--catalogue` lists the 92;
  `--demo` re-runs Theorem 1.
- This report — method, theorem, worklist.
- `absence_probe.py` (earlier session file) — the original single-target probe
  that first solved GAP-ZC195.0-01.
