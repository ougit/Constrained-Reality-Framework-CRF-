# CRF PWA Addendum — Toolchain Rules from the ZC120 Compile Session
*For merge into CRF_PWA_Scattered_Knowledge_Note at next touch. June 2026.*

---

## PWA-TC-01 — Never begin a longtable row with a parenthesis

**Failure observed.** A Master Status Table row beginning `(C2) of
THM-ZC118-01 & ...` produced a cascade of 118 XeLaTeX errors
(`\cmrsideswitch` undefined; xcolor `\XC@calc@` "Extra \else"; "Illegal unit
of measure") whose reported locations included *later, unrelated*
environments (layerbox, genealogybox) — the damage surfaced far from the
cause. Elegant diagnosis failed; empirical bisection located it.

**Rule.** In `longtable` (and defensively in any tabular), never let a row's
first token be `(`. Prefix a word: `Premise (C2) ...`. If a parenthetical
must lead, wrap it: `{(C2)} ...`.

**Recognition signature.** Errors mentioning `\cmrsideswitch`,
`MT@find@file`, or `\XC@calc@` at table rows or at `\end{<tcolorbox>}` lines
that look innocent → suspect a row-initial `(` upstream, not the reported
line.

## PWA-TC-02 — microtype + amssymb fonts inside longtable

**Failure observed.** With `\usepackage[protrusion=false,expansion=false]
{microtype}` (the ZC118/ZC119 standard line), a paper that *also* uses
`\mathbb` (amssymb msa/msb fonts) inside table-bearing content triggered
microtype's lazy per-font config loading (`mt-msa.cfg`, `mt-msb.cfg`,
`mt-cmr.cfg`) in fragile groups, contributing to the cascade above. ZC119
escaped only because it never used `\mathbb`.

**Rule.** For ZC papers that use `\mathbb` (or other amssymb-font math)
inside or near long tables: omit microtype entirely (protrusion/expansion
were disabled anyway, so typography is unchanged). Annotate the omission:
`%% microtype removed: MT lazy cfg load breaks in longtable with amssymb
fonts`.

## PWA-TC-03 — \dH is not a free macro name

**Failure observed.** `\providecommand{\dH}{\delta H}` silently failed to
define (T1/fontenc reserves `\dh`/`\DH` for the eth character family and the
mixed-case neighbor collides in practice), producing encoding-machinery
errors at use sites.

**Rule.** Never use `\dh`, `\DH`, or `\dH` as math macro names; use `\dHm`,
`\dHsplit`, etc. (General form: check single/double-letter macro names
against fontenc/babel text-command space before use.)

## Provenance

All three surfaced in one compile session (ZC120, June 2026), cost ≈ five
compile-debug cycles, resolved by empirical bisection. Recording them here is
the cheaper half of the lesson.

*Filed by Ougit Jarittum.*
