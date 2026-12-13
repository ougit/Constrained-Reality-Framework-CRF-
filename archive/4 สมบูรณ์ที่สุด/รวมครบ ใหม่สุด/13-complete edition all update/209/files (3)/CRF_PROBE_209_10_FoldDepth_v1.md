# PROBE-209-10 — Result v1
## The Fold Depth: the stopping rule ZC209 never stated, and a δ-native reason for $n = 2^{\ds}$

**18 August 2026.** Direction: **generate**. Exact integer arithmetic.
**Pre-commit:** `PRECOMMIT_PROBE_209_10.md`. **Instrument:**
`probe_209_10_folddepth.py`, prints `ALL CHECKS PASS`.

---

## 1. Verdicts

| gate | verdict | evidence |
|---|---|---|
| **G-NU2** | **FIRED** | depth $=\nu_2(n)$, terminus $=$ odd part; $0$ mismatches over $n \le 4096$ |
| **G-RESIDUE** | **FIRED** | terminus $=1 \iff n=2^m$; $0$ counterexamples |
| **G-DC** | **FIRED** | $(3,5)$ satisfies $\nu_2(p+q)=p$ |
| **G-DCUNIQUE** | **did not fire** | $\sim1{,}500$ solutions below $q<10^6$ |
| **G-CHERRY2** | **did not fire** | **$0$ of $12$** valuation conditions give a unique pair |
| **G-Z15** | **FIRED** | $\mathrm{depth}(15)=0$; $\mathrm{depth}(\varphi(15))=3$ |

---

## 2. The stopping rule — and it belongs in ZC209

The fold $n \mapsto n/2$ is defined **only while $n$ is even**, because $k = n-k$
has an integer solution only then. **So the ladder stops at the first odd value**,
and therefore

$$\mathrm{depth}(n) = \nu_2(n), \qquad \mathrm{terminus}(n) = \frac{n}{2^{\nu_2(n)}}.$$

**ZC209 v1 asserts a depth of three at $n=8$ and never states why the fold
stops.** It is correct — $8 \to 4 \to 2 \to 1$ — but it is asserted rather than
derived, and the general statement is $\nu_2$, not $\log_2$. Those coincide only
when the terminus is $1$. This is an omission in the paper's own THM-ZC209-03
and it is registered as such; an amendment is owed.

---

## 3. THE RESULT — a reason for $n = 2^{\ds}$ that does not borrow

> **Terminus $=1 \iff n = 2^m$.**
>
> A terminus greater than $1$ is an **odd residue**: a part of the mode count on
> which Distinction has no fixed grade, and therefore cannot act at all.
> **$n$ is a power of two exactly when the mirror consumes the possibility space
> entirely, leaving no part it cannot address.**

This is the first statement in the whole arc that speaks to GAP-ZC209-01 in the
mirror's **own** language, without importing the Key Identity and without
importing Sector Closure. It is a closure condition of the kind $\delta$ can
plausibly be made to force, because it is about $\delta$'s own reach.

### 3.1 The gap therefore splits

GAP-ZC209-01 was: *derive Sector Closure from $\delta$.* It buys two things.
They separate:

| sub-gap | status |
|---|---|
| **(a) why $n = 2^m$** | **reduced** — equivalent to "the fold leaves no residue", which is a statement about $\delta$'s reach rather than about primes |
| **(b) why $m = 3$** | **still open.** Nothing here touches it |

*Reduced*, not closed: whether $\delta$ *forces* no-residue is still an argument
to be made. But (a) now has a $\delta$-native formulation, which it did not have
this morning.

---

## 4. Depth Closure fails, and the failure is informative

$\nu_2(p+q) = p$ has roughly fifteen hundred prime solutions below $10^6$.
Even the no-residue sub-case $q = 2^p - p$ with both prime is not unique:

| $p$ | $q = 2^p-p$ | prime? |
|---|---|---|
| 3 | **5** | **yes** |
| 5 | 27 | no |
| 7 | 121 | no |
| 11 | 2037 | no |
| **13** | **8179** | **yes** |
| 17 | 131055 | no |
| **19** | **524269** | **yes** |
| 23 | 8388585 | no |

Three ladders below $10^6$ consume their mode count entirely at depth $p$.
**Only $(3,5)$ also satisfies Sector Closure** — $\varphi(13\cdot 8179) = 98{,}136
\ne 8192$.

> $$(\mathrm{SC}) \Longrightarrow (\mathrm{DC}), \qquad (\mathrm{DC})
> \not\Longrightarrow (\mathrm{SC}).$$
> **Depth Closure is strictly weaker and adds nothing.** It is not a second arm;
> it is implied. Recorded so that nobody later mistakes it for corroboration.

---

## 5. G-CHERRY2 at zero — a methodological finding

**Not one of twelve** comparable valuation conditions returns a unique prime
pair. Against PROBE-209-08's $5$ of $22$ for the multiplicative family:

| family | conditions tested | unique-solution rate |
|---|---|---|
| $\varphi(pq) = f(p,q)$ | 22 | $22.7\%$ |
| $\nu_2(f(p,q)) = g(p,q)$ | 12 | $\mathbf{0\%}$ |

**A $2$-adic valuation cannot pin a prime pair; a totient can.** $\nu_2$ throws
away everything except one exponent, so its level sets are enormous;
$\varphi(pq) = (p-1)(q-1)$ retains the full multiplicative structure and its
level sets are thin. This is why (SC) works and (DC) cannot, and it is a
constraint on where to look for the closure of sub-gap (b): **not in a
valuation.**

---

## 6. G-Z15 — a restatement, tiered as one

| object | value | depth | terminus |
|---|---|---|---|
| $\Zfifteen$ | 15 | **0** | 15 |
| $\Aut(\Zfifteen)$ | 8 | **3** | 1 |

**The mirror cannot fold $\Zfifteen$ even once** — $15$ is odd, and an odd grade
count has no fixed grade — **but it folds $\Aut(\Zfifteen)$ to exhaustion.**
The object is unfoldable; its symmetries are foldable with no residue.

The corpus places $\Zfifteen$ in $R_{\max}$ and records its blindness to the
$9{+}6$ split on divisibility grounds. **This is the same fact in the fold's
vocabulary and is evidence for nothing.** It is reported because the vocabulary
is new, not because the content is.

---

## 7. By-catch — the depth column

**OBS only. Not promoted. Not welded (DEF-RN07).**

| object | value | depth | terminus |
|---|---|---|---|
| $n = 2^{\ds}$ | 8 | 3 | **1** |
| $\varphi(15)$ | 8 | 3 | **1** |
| $2^n$ blades | 256 | **8** | **1** |
| grade budget | 72 | 3 | 9 |
| $T_n$ | 36 | 2 | 9 |
| $\Isom(\beta_1)$ | 96 | 5 | 3 |
| $\binom84$ | 70 | 1 | 35 |
| mirror pairs, K35 | 35 | 0 | 35 |
| $\ds$, $\nm$, $w_1$, $w_3$, $3\ds$ | 3, 5, 21, 15, 9 | 0 | themselves |

**Exactly three objects have terminus $1$:** the mode count, its automorphism
count, and the blade count. Everything else in the corpus leaves an odd residue.
And $\mathrm{depth}(2^n) = n$ while $\mathrm{depth}(n) = \ds$ — the algebra folds
mode-count-many times, the mode count folds dimension-many times. Two levels of
the same rule. **Stated, not claimed:** no derivation is offered and none is
implied.

---

## 8. Owed

| item | route |
|---|---|
| the stopping rule, and $\mathrm{depth}=\nu_2$ not $\log_2$ | **ZC209 amendment** — THM-ZC209-03 states a depth without its mechanism |
| terminus $=1 \iff n=2^m$ as the no-residue condition | **ZC209 amendment**, and GAP-ZC209-01 **split** into (a) reduced / (b) open |
| $(\mathrm{SC}) \Rightarrow (\mathrm{DC})$, strictly | **NOT-block** — Depth Closure is not a second arm |
| valuations cannot pin a prime pair ($0/12$ vs $5/22$) | **PWA proposal** — a selector must retain multiplicative structure; a valuation discards it |
| the depth column | **OBS**, carried |

---

*PROBE-209-10, August 2026. The mirror's fold is defined only on even mode
counts, so it stops at the first odd value and its depth is the $2$-adic
valuation — a mechanism ZC209 asserted without stating. The terminus is $1$
exactly when $n$ is a power of two, which says the mirror consumes the
possibility space with no part left that Distinction cannot address; this
reduces sub-gap (a) of GAP-ZC209-01 to a statement about $\delta$'s own reach,
and leaves sub-gap (b), why $m=3$, untouched. Depth Closure was tested as a
candidate selector and fails: roughly fifteen hundred solutions, three of them
with no residue, and Sector Closure implies it rather than the reverse. No
valuation condition in a twelve-member family returns a unique prime pair,
against five of twenty-two in the multiplicative family — which says where not
to look next.*
