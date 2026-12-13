# Part U Integration Record — including a machine error and its correction

## The error (reported, not hidden)

**Root cause, stated plainly:** the Manifest's `อ่านอะไรก่อนเริ่มงาน` section
names, by task type, exactly which documents govern (a) writing a ZC standalone
and (b) upgrading the Complete Edition with a new Part. The machine read the
Manifest for governance *status* but never for *procedure*, and so used earlier
papers as models instead of opening `CRF_Complete_Edition_Upgrade_Protocol_v1_3`
and `CRF_Integration_Execution_Script_v1_2` — both present in the project the
whole time.

Part U was first assembled **without the macro patch and without the Manifest's
assembly procedure**, because neither had been supplied to the machine and the
machine did not ask. Three consequences:

1. **No `\input{macro_patch}`** — the Edition's standing requirement (single
   consolidated file, no `\input` chain, upgraded at every assembly) was not met.
2. **Three boxes were re-invented** (`correctionbox`, `conmapbox`, `inheritbox`)
   with non-canonical colours, when all three already exist in the Part-level
   inline preamble.
3. **No PWA-11 macro accounting** (Integration Script v1.2 STEP A2 set-diff)
   was run.

**Species:** the same as PM-ZC190-01 — the answer was in a list that already
existed and was never read. Here the list was the Manifest's own assembly
section. Proposed scar: **PM-PARTU-01 — read the assembly procedure before
assembling; a Part is not a long paper, and its preamble is inherited, not
authored.**

## Second pass — running the actual procedure

After the author pointed to the Manifest, TASK A (STEP A1–A8) was run as
written. Findings beyond the first correction:

- **Reader's On-Ramp was MISSING** (Protocol §U2 / UPG-25: mandatory for every
  Part, `keybox` titled "If you are just arriving", after
  `\tableofcontents\newpage`, before the first `\part{}`, four required
  elements, no atomic IDs, no unglossed symbols). The machine had written an
  invented "Reader's Orientation" section instead. Replaced with a compliant
  On-Ramp modelled on Part T's.
- **Duplicate `\setcounter{part}{81}`** left over from the first assembly —
  removed; one remains, in the preamble, before `\begin{document}`.
- STEP A6 checklist now passes all eleven items.

## The correction

Rebuilt from the canonical base:

- **Preamble** = Part T's inline preamble verbatim (16 boxes), title block
  replaced, `\setcounter{part}{81}` (continuing Part T's 79 → LXXX, LXXXI).
  Box definitions verified **byte-identical to Part T** by diff.
- **`\input{CRF_v17_30_macro_patch.tex}`** — patch upgraded per standing rule.
- **Labels namespaced** `-zc183 … -zc190` per the Manifest's Part L/M precedent;
  90 multiply-defined labels → 0.

## Macro patch v17.30 (PWA-11 set-diff, STEP A2)

Run against v17.29 (420 `\providecommand` + 17 boxes) and the Part-level inline
preamble (16 boxes):

| | count | detail |
|---|---|---|
| net-new macros | **7** | `\fwc`, `\fvm`, `\Rs`, `\anull`, `\tesc`, `\Dgr`, `\rr` |
| net-new boxes | **0** | every box used by ZC183–190 already existed |
| total at v17.30 | **427** `\providecommand`, 17 `\newtcolorbox` | accounting header updated in-file |

All seven are `\providecommand` (upstream chain wins on embed, No-Loss). Each
carries an inline comment recording the governance point it protects — notably
that `\fwc`/`\fvm` name **two distinct families** (never interchange), that
`\Dgr` is a **hop count unrelated to $d_s$**, and that `\rr` is written plainly
because ZC187 *derives* $r = \rho$ rather than assuming two quantities.

## Compile result (zero-error standard, 3 XeLaTeX passes)

| check | result |
|---|---|
| errors | **0** |
| undefined references | **0** |
| multiply-defined labels | **0** |
| overfull > 10pt | **0** (max 6.0pt) |
| missing characters | **0** |
| pages | **106** |
| STEP A6 checklist | **11/11 PASS** |
| Reader's On-Ramp (§U2) | present, compliant |
| papers embedded | **8** (ZC186 = **v2**, both Forward Corrections carried) |

Part numbering verified: LXXXII–LXXXIV for the three groupings, LXXXV
(Synthesis), LXXXVI (Cross-Part Map) — continuing correctly from Part T.

## Files
`CRF_Complete_v17_30_Part_U.tex` / `.pdf`; `CRF_v17_30_macro_patch.tex`.


## Scar proposed

**PM-PARTU-01 — procedure is a document, not a pattern.** Assembling a Part by
imitating previous outputs reproduces their *appearance* while silently
skipping their *procedure*: the macro-patch upgrade, the PWA-11 set-diff, and
the mandatory On-Ramp are all invisible in a finished Part but required to
build one. **Discriminator:** when a task has a named executor document
(Integration Script, Upgrade Protocol), open it before starting — a model
output is evidence of what the rules produced, never a substitute for the
rules. Kin to PM-ZC190-01 (the answer was in a list nobody re-read) and to
PWA-34 (open the rule, not the example).
