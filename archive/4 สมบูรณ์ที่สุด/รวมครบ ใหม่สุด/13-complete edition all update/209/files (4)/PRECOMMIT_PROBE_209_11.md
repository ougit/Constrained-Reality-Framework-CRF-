# PRE-COMMIT — PROBE-209-11
## Sub-gap (b): why $m=3$ — and where $\Aut(\Zfifteen)$ lives

**18 August 2026.** Filed **BEFORE any computation.** PWA-19 / UPG-39.
**Direction: generate.**

---

## 0. Two questions that may be one

**(b)** PROBE-209-10 reduced sub-gap (a) — why $n=2^m$ — to a $\delta$-native
statement ("the fold leaves no residue"), and told us where *not* to look for
(b): **not in a valuation**, since $0$ of $12$ valuation conditions can pin a
prime pair against $5$ of $22$ multiplicative ones.

**The author's reading.** $\Zfifteen$ is placed in $R_{\max}$; but
$\mathrm{depth}(15)=0$ while $\mathrm{depth}(\varphi(15))=3$ — **the object
cannot fold at all and its automorphism group folds to exhaustion.** The author
reads this as something still hidden on the descent side, in $\max R_1$ or
$\max R_0$.

If the ladder — and therefore $\ds$ and $I^2=-1$ — lives in $\Aut(\Zfifteen)$
rather than in $\Zfifteen$, then $m$ is a property of the **automorphism group**,
and (b) and the placement question are the same question.

---

## 1. The candidate answer to (b), stated before testing

ZC209 sorts every rung into exactly three kinds:

| kind | where | what it is |
|---|---|---|
| **boundary** | $n' > 4$ | fixed grade real, unpopulated (ZC195.2/ZC198) |
| **$\so$-rung** | $n' = 4$ | fixed grade $=$ grade $2$; $\Lambda^2_+ = \so(3)$ |
| **complex** | $n' = 2$ | $\hodge^2 = -\mathbb{1}$ |

For $n = 2^m$ the counts are $m-2$, $1$, $1$.

> **(OE) One-of-each:** *the ladder carries exactly one rung of every kind.*

Since $\delta$ is a **single** primitive, a ladder that produces two of some kind
and none of another is either degenerate or redundant. **(OE) is a parsimony
condition stated entirely in the mirror's own vocabulary** — no primes, no
totient, no valuation. That is its whole interest: unlike (SC) it is the kind of
thing $\delta$ might force.

---

## 2. GATES — fixed now, read once, never edited after a verdict

### G-ONEOF — does (OE) select $m$?
Enumerate rung kinds for $m = 1 \ldots 20$.
- **FIRES** iff $(m-2, 1, 1) = (1,1,1)$ holds for **exactly one** $m$, and that
  $m$ is $3$.

### G-MINIMAL — is $m=3$ also the *shortest* complete ladder?
- **FIRES** iff $m=3$ is the least $m$ at which all three kinds are present.
- If G-ONEOF and G-MINIMAL both fire, (OE) is simultaneously a minimality and a
  non-redundancy condition, which is stronger than either alone.

### G-FERMAT — what $N$ can sit under a no-residue ladder?
$N$ odd with $\varphi(N) = 2^m$.
- **FIRES** iff the set is exactly the products of distinct Fermat primes,
  **and** $\varphi(N)=8$ with $N$ odd has the unique solution $N=15$.

### G-AUTPLACE — is the author's reading structurally correct?
Compute $\mathrm{depth}(N)$ and $\mathrm{depth}(\varphi(N))$ for odd $N$.
- **FIRES** iff for every odd $N$, $\mathrm{depth}(N)=0$ while
  $\mathrm{depth}(\varphi(N))$ can be positive — i.e. **the ladder is never a
  property of the object and always a property of its automorphism group.**
- This settles the *structural* half. The **placement** half — whether
  $\Aut(\Zfifteen)$ sits in $\max R_1$ — is **not computable here and will be
  tiered HYP whatever this gate does.**

### G-GROUPTYPE — is $\Aut(\Zfifteen)$'s isomorphism type doing work?
There are five groups of order $8$. Count subgroups by order in each.
- **FIRES** iff $\Aut(\Zfifteen) \cong \mathbb{Z}_2\times\mathbb{Z}_4$ is the
  **unique** group of order 8 whose subgroup counts at orders $2$ and $4$ are
  $(3,3)$.
- Firing is **OBS only.** Any resemblance to the $\so$-rung's $3+3$ is a
  numerical match between a subgroup count and an eigenspace dimension, which
  are not the same kind of object. **DEF-RN07: it will be reported and not
  welded**, and the note saying so is written here, before the count.

### G-CHERRY3 — anti-numerology on (OE)
Test a declared family of comparable "structural census" conditions on the
ladder and count how many select a single $m$.
- **FIRES ("cheap")** iff more than $1/3$ of them do.

---

## 3. Predictions, stated so they can be wrong

- **G-ONEOF fires.** $m-2 = 1$ has one solution; this is close to arithmetic
  and I expect no surprise. Its value is not the arithmetic but that the
  condition is $\delta$-native.
- **G-MINIMAL fires.**
- **G-FERMAT fires**, and $N=15$ is unique at $m=3$ — which would mean **$m=3$
  forces $\Zfifteen$**, the reverse of the corpus's usual direction.
- **G-AUTPLACE fires trivially** (odd $N$ has depth $0$ by definition), and that
  triviality is the point: it is a *theorem* that the ladder cannot live in an
  odd object.
- **G-GROUPTYPE: uncertain.** I have not counted.
- **G-CHERRY3: uncertain, and it is the gate that decides what (OE) is worth.**

---

## 4. What will NOT be claimed

1. **(OE) is not derived from $\delta$.** Like (SC) it is *proposed*. What it has
   over (SC) is that it is stated in the mirror's vocabulary rather than in the
   integers', so it is a candidate for derivation rather than an import. If it
   holds, GAP-ZC209-01 is **reduced twice, not closed.**
2. **No R-layer placement is computed.** Whether $\Aut(\Zfifteen)$ sits in
   $\max R_1$ or $\max R_0$ is a question about the Resolution Fold, which this
   probe does not open. Ceiling **HYP**, and the author's reading is recorded as
   the author's.
3. **No claim that $\Aut(\Zfifteen)$'s subgroup lattice \emph{is} the
   $\so$-rung.** See G-GROUPTYPE's own note.
4. **Nothing here revisits (SC).** THM-ZC209-06 stands as proved.

---

*Pre-commit filed before `probe_209_11_subgap_b.py` was written. Gates G-ONEOF,
G-MINIMAL, G-FERMAT, G-AUTPLACE, G-GROUPTYPE, G-CHERRY3 fixed. No verdict read.*
