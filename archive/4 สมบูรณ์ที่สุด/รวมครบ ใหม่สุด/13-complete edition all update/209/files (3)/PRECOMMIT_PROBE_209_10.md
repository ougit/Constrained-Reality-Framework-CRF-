# PRE-COMMIT — PROBE-209-10
## The Fold Depth: what determines how many times $\delta$ can act on its own fixed point

**18 August 2026.** Filed **BEFORE any computation.** PWA-19 / UPG-39.
**Direction: generate.** Follows ZC209 §THM-03 and the reading of $\ds$ as a
recursion depth rather than as a dimension.

---

## 0. The object

ZC209 built the ladder $n \to n/2 \to \cdots$ and observed that from $n=8$ it has
three rungs, and that three is $\ds$. The question this probe opens is the one
that observation raises and does not answer:

> **What determines the depth?**

Define, for any mode count $n$:
$$\mathrm{depth}(n) := \#\{\text{times the mirror's fixed grade exists along the fold}\},
\qquad
\mathrm{terminus}(n) := \text{the value at which the fold stops.}$$

The fold $n \mapsto n/2$ is defined **only while $n$ is even**, because
$k = n-k$ has an integer solution only then. So the fold stops at the first odd
value. **This is the whole mechanism, and it was not stated in ZC209.**

---

## 1. The three questions, in order

**Q1.** Is $\mathrm{depth}(n)$ the $2$-adic valuation $\nu_2(n)$, and
$\mathrm{terminus}(n)$ the odd part $n/2^{\nu_2(n)}$?

**Q2.** If so, then $\mathrm{depth}(n) = \log_2 n$ **only when the terminus is
$1$**. Terminus $1$ means the mirror consumes the mode count with no odd
residue --- nothing left that Distinction cannot address. **Is
``the mirror leaves no residue'' equivalent to $n = 2^m$?** If it is, the corpus
has a reason for $n = 2^{\ds}$ that is not the Key Identity.

**Q3.** Sector Closure gave $n = p+q = 8$ and $\ds = p = 3$, and
$\nu_2(8) = 3 = p$. Written as a condition in the fold's own language:
$$\textbf{(DC) Depth Closure:}\qquad \nu_2(p+q) = p .$$
*``The number of times Distinction can fold the possibility space equals the
sector it produces.''* **Does (DC) select $(3,5)$, and how does its solution set
compare with (SC)'s?**

---

## 2. GATES — fixed now, read once, never edited after a verdict

### G-NU2 — is the depth the $2$-adic valuation?
Simulate the fold directly for all $n \le 4096$ and compare with $\nu_2(n)$.
- **FIRES** iff they agree for every $n$, and terminus equals the odd part
  for every $n$.

### G-RESIDUE — is ``no residue'' the same as ``power of two''?
- **FIRES** iff $\mathrm{terminus}(n)=1 \iff n=2^m$, for all $n \le 4096$.

### G-DC — does Depth Closure select $(3,5)$?
Scan $\nu_2(p+q) = p$ over all $p<q$ prime with $q < 10^6$.
- **FIRES** iff $(3,5)$ is in the solution set.

### G-DCUNIQUE — is (DC) alone enough?
- **FIRES** iff $(3,5)$ is the **only** solution in that range.
- **Does not fire** → (DC) is a necessary condition, not a selector, and (SC)
  is still doing work that (DC) cannot do. **That would be the more useful
  outcome**, because it would say precisely what each condition contributes.

### G-CHERRY2 — anti-numerology, as in PROBE-209-08
Test a declared family of comparable depth conditions
$\nu_2(f(p,q)) = g(p,q)$ and count how many give a unique pair.
- **FIRES ("cheap")** iff more than $1/3$ of them do.

### G-Z15 — the fold depth of the corpus's own fifteen
Compute $\mathrm{depth}(15)$ and $\mathrm{depth}(\varphi(15))$.
- **FIRES** iff $\mathrm{depth}(15) = 0$ while $\mathrm{depth}(\varphi(15)) = \ds$.
- If it fires it is a **structural statement of a placement the corpus already
  records for other reasons**, and must be tiered as a restatement rather than
  as evidence.

---

## 3. Predictions, stated so they can be wrong

- **G-NU2 fires.** The fold stops at the first odd value; that is $\nu_2$ by
  definition. Trivial, and checked anyway because ZC209 asserted a depth of $3$
  without ever stating the stopping rule.
- **G-RESIDUE fires.** Also near-trivial, and it is the *interpretation* that
  carries the weight, not the arithmetic.
- **G-DC fires.**
- **G-DCUNIQUE: I expect it NOT to fire.** $\nu_2(p+q)=p$ with terminus $1$
  means $q = 2^p - p$; there is no reason for that to have one prime solution,
  and if it has others then (DC) is necessary but not sufficient.
- **G-CHERRY2: uncertain.**
- **G-Z15 fires**, and will be tiered as a restatement.

---

## 4. What will NOT be claimed

1. **The fold depth is not claimed to \emph{be} $\ds$.** ZC209 shows the number
   $3$ appears as $\dim\so(3)$ at the middle rung and as the rung count. That
   two counts agree at $n=8$ is exhibited; identifying them needs a map with its
   kernel (PWA-50) and is not attempted here.
2. **No claim that (DC) is derived from $\delta$.** Like (SC) it is proposed.
   If both hold at $(3,5)$ the corpus has two proposals, not a derivation, and
   GAP-ZC209-01 stays open.
3. **G-Z15's outcome is a restatement**, whatever it is. The placement of
   $\Zfifteen$ in $R_{\max}$ is established elsewhere on other grounds; a
   valuation cannot corroborate it.
4. **No promotion past OBS** for anything in the by-catch depth table.

---

*Pre-commit filed before `probe_209_10_folddepth.py` was written. Gates G-NU2,
G-RESIDUE, G-DC, G-DCUNIQUE, G-CHERRY2, G-Z15 fixed. No verdict read.*
