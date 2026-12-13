# PROBE-209-11 — Result v1
## Sub-gap (b) relocated, not closed; and the ladder proved to live in $\Aut$, never in the object

**18 August 2026.** Direction: **generate**. Exact integer and finite-group
arithmetic. **Pre-commit:** `PRECOMMIT_PROBE_209_11.md`.
**Instrument:** `probe_209_11_subgap_b.py`, prints `ALL CHECKS PASS`.

---

## 1. Verdicts

| gate | verdict | evidence |
|---|---|---|
| **G-ONEOF** | FIRED | $(m{-}2,1,1)=(1,1,1)$ at $m=3$ alone |
| **G-MINIMAL** | FIRED | $m=3$ is the shortest complete ladder |
| **G-FERMAT** | **FIRED** | odd $N$ with $\varphi(N)=2^m$ $=$ products of distinct Fermat primes; $\varphi(N)=8$ odd $\Rightarrow N=15$ **uniquely** |
| **G-AUTPLACE** | **FIRED** | $0$ odd $N<20000$ with nonzero fold depth; $\max\mathrm{depth}(\varphi(N))=13$ |
| **G-GROUPTYPE** | FIRED | $\mathbb{Z}_2\times\mathbb{Z}_4$ alone among the five groups of order 8 has $(3,3)$ |
| **G-CHERRY3** | **FIRED — against my own proposal** | $5/12 = 41.7\%$ of comparable rung-census conditions also select a single $m$ |

---

## 2. (OE) is dead, killed by its own gate

I proposed **One-of-each** — *the ladder carries exactly one rung of every kind*
— as a $\delta$-native selector for $m$. G-ONEOF and G-MINIMAL both fired, so it
does select $m=3$ and $m=3$ alone.

**G-CHERRY3 killed it anyway.** Five of twelve comparable conditions on the same
rung census also select a single $m$:

| condition | selects |
|---|---|
| **one of each** | $m=3$ |
| boundary $=2$ | $m=4$ |
| boundary $=\so+\mathrm{cx}$ | $m=4$ |
| total rungs $=2$ | $m=2$ |
| boundary $=m/2$ | $m=4$ |

**Uniqueness in this family is cheap, and (OE) has no unbidden payout.** Sector
Closure survived the same test because its unique solution returned
$n=2^{\ds}$, $\nm=2\ds-1$ and the Key Identity without being asked; (OE) returns
$m=3$ and nothing else. **A condition that yields only the thing it was written
to yield is a restatement.**

> **NOT-ZC209-05.** (OE) is not a derivation of $m=3$. It is $m=3$ written in
> ladder vocabulary. Sub-gap (b) is **not** closed by it.

*This is the second time this session an anti-numerology gate has fired against
a construction of mine rather than against the corpus. Both times the gate was
written before the count. That is the only reason it worked.*

---

## 3. G-AUTPLACE — the author's reading is a theorem

> **THM (the ladder is never the object's).** For odd $N$, $\mathrm{depth}(N)=0$
> identically, because an odd grade count has no fixed grade at any stage. The
> fold ladder is therefore **never** a property of a crystallised odd object and
> **always** a property of its automorphism count.

Verified: $0$ of the $10{,}000$ odd $N$ below $20{,}000$ has nonzero fold depth,
while $\mathrm{depth}(\varphi(N))$ reaches $13$ on the same range.

| $N$ | $\mathrm{depth}(N)$ | $\varphi(N)$ | $\mathrm{depth}(\varphi)$ | terminus |
|---|---|---|---|---|
| 3 | 0 | 2 | 1 | 1 |
| 5 | 0 | 4 | 2 | 1 |
| 9 | 0 | 6 | 1 | **3** |
| **15** | **0** | **8** | **3** | **1** |
| 17 | 0 | 16 | 4 | 1 |
| 21 | 0 | 12 | 2 | **3** |

**The author's picture was right and is sharper than stated.** $\Zfifteen$ sits
where it sits and cannot fold — not because of where it was placed but because
$15$ is odd. Everything the ladder produces — $\ds$ at the $\so$-rung,
$I^2=-1$ at the last — **is produced in $\Aut(\Zfifteen)$, not in
$\Zfifteen$.**

**Placement is HYP and stays HYP.** Whether $\Aut(\Zfifteen)$ sits in
$\max R_1$ or $\max R_0$ is a Resolution Fold question that no arithmetic here
touches. What is Exact is that **the object and its symmetries are on opposite
sides of the fold's reach**: one is unfoldable, the other folds to exhaustion.
That is the shape the author's reading requires, and it is now a theorem rather
than a picture.

---

## 4. G-FERMAT — the real result, and it reverses the usual direction

> Odd $N$ with $\varphi(N)$ a power of two are **exactly the products of
> distinct Fermat primes** $\{3,5,17,257,65537\}$ — the Gauss–Wantzel set.
> And $\varphi(N)=8$ with $N$ odd has the **unique** solution $N=15$.

**So $m=3$ forces $\Zfifteen$.** The corpus reaches $\Zfifteen$ from
$\ds\cdot\nm = 3\cdot5$; this reaches it from the ladder depth, downward.

### 4.1 And $m$ is a binary index on the Fermat primes

$\varphi(3)=2^1$, $\varphi(5)=2^2$, $\varphi(17)=2^4$, $\varphi(257)=2^8$,
$\varphi(65537)=2^{16}$. So for $N=\prod_{i\in S} F_i$,

$$m \;=\; \sum_{i \in S} 2^{\,i}, \qquad F = (3,5,17,257,65537).$$

**$m$ is the binary encoding of the subset $S$.** Verified on all $32$ subsets.

| $S$ | $N$ | $m$ | binary |
|---|---|---|---|
| $\emptyset$ | 1 | 0 | $0$ |
| $\{3\}$ | 3 | 1 | $1$ |
| $\{5\}$ | 5 | 2 | $10$ |
| $\{3,5\}$ | **15** | **3** | $\mathbf{11}$ |
| $\{17\}$ | 17 | 4 | $100$ |
| $\{3,5,17\}$ | 255 | 7 | $111$ |

### 4.2 What sub-gap (b) actually is now

Sub-gap (b) was *why $m=3$*. Through §4.1 it is exactly:

> **why does the crystallised object use the subset $\{3,5\}$?**

And $\{3,5\}$ is **the smallest subset with more than one element.**

$m=1$ and $m=2$ are singletons — one prime sector, nothing to distinguish
between. CRF's object has **two** sectors, $\ds$ and $\nm$, by the space–matter
split; a single Fermat prime cannot carry a split at all. **Given two sectors,
minimality forces $\{3,5\}$, hence $m=3$, hence $n=8$.**

> **The residue of GAP-ZC209-01(b) is therefore one sentence: why exactly two
> sectors?** That is a far smaller grant than "$m=3$", it is the kind of thing
> $\delta$ plausibly forces — Distinction needs two things to distinguish
> between — and it is stated without importing the Key Identity, Sector Closure,
> or any valuation.

**Reduced, not closed.** ``Two sectors'' is granted here, as $n=\ds+\nm$ grants
it throughout the corpus. Deriving it is the remaining work, and it is now the
*only* remaining work on this branch.

---

## 5. G-GROUPTYPE — reported, deliberately not welded

The five groups of order $8$, counted by subgroup order:

| group | order-2 subgroups | order-4 subgroups |
|---|---|---|
| **$\mathbb{Z}_2\times\mathbb{Z}_4 = \Aut(\Zfifteen)$** | **3** | **3** |
| $\mathbb{Z}_8$ | 1 | 1 |
| $\mathbb{Z}_2^3$ | 7 | 7 |
| $D_4$ | 5 | 3 |
| $Q_8$ | 1 | 3 |

$\Aut(\Zfifteen) = (\mathbb{Z}/15)^\times = \{1,2,4,7,8,11,13,14\} \cong
\mathbb{Z}_2\times\mathbb{Z}_4$ is the **unique** group of order 8 with $(3,3)$.

**The $\so$-rung splits $6 = 3+3$. This is not offered as a connection.** A
subgroup count and an eigenspace dimension are different kinds of object, and
joining them would need a map with its kernel registered (PWA-50). The
non-weld note for this row was written in the pre-commit, **before the count was
run**. DEF-RN07 respected.

> **GAP-ZC209-04, with an address:** exhibit or refuse a map from the subgroup
> lattice of $\Aut(\Zfifteen)$ to the $\pm1$ eigenspaces at the $\so$-rung.
> The address is the pair of $3$s; the map is what does not exist yet.

---

## 6. Status

| claim | tier |
|---|---|
| odd $N \Rightarrow \mathrm{depth}(N)=0$; the ladder lives in $\Aut$ | **Exact** |
| odd $N$, $\varphi(N)=2^m$ $\iff$ product of distinct Fermat primes | **Exact** |
| $\varphi(N)=8$, $N$ odd $\Rightarrow N=15$ uniquely | **Exact** |
| $m = \sum_{i\in S} 2^i$ — binary index on Fermat primes | **Exact** (all 32 subsets) |
| $\Aut(\Zfifteen)$ unique of order 8 with $(3,3)$ | **Exact**, **OBS** as to meaning |
| (b) $\equiv$ "why the subset $\{3,5\}$" $\equiv$ "why two sectors" | **Derived** |
| (OE) selects $m=3$ | **Refused** — NOT-ZC209-05, cheap |
| $\Aut(\Zfifteen)$ sits in $\max R_1$ / $\max R_0$ | **HYP** — not computed |

**Session ledger:** kill 8 : generate 12.

---

## 7. Owed

| item | route |
|---|---|
| ZC209 **v1.1**: stopping rule, $\mathrm{depth}=\nu_2$, no-residue as the reason for $n=2^m$ | amendment, now due |
| THM: the ladder is never the object's, always $\Aut$'s | **new atomic unit**, ZC209 v1.1 or ZC210 |
| the Gauss–Wantzel set as the space of possible $R_{\max}$ objects; $m$ as binary index | **new atomic unit** |
| (b) reduced to "why two sectors" | **GAP-ZC209-01(b) restated** |
| NOT-ZC209-05, (OE) refused | **NOT-block** |
| GAP-ZC209-04, the $(3,3)$ map | **new gap with address** |
| the $\max R_1$ placement question | **Resolution Fold**, not here |

---

*PROBE-209-11, August 2026. One-of-each was proposed as a $\delta$-native
selector for $m$, selected $m=3$ alone, and was killed by its own
anti-numerology gate at $5/12$ with no unbidden payout. What survived is
larger: an odd modulus has fold depth zero identically, so the ladder — and with
it $\ds$ and $I^2=-1$ — is never a property of the crystallised object and
always a property of its automorphism count, which makes the author's reading a
theorem rather than a picture. The odd moduli whose automorphism count folds
without residue are exactly the Gauss–Wantzel numbers, $m$ is the binary index
of the Fermat subset, and $m=3$ forces $\Zfifteen$ uniquely. Sub-gap (b) is
therefore not "why three" but "why the smallest subset with two elements",
i.e. why exactly two sectors — one sentence, and the only thing left on this
branch.*
