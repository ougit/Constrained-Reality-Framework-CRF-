# CRF PWA Warning Note: ความรู้กระจัดกระจายใน Complete Edition

**วันที่สร้าง:** May 2026  
**สร้างจาก:** Pattern ที่พบซ้ำๆ ใน ZC32, ZC33, ZC44, ZC46 sessions  
**สถานะ:** Active — ให้อ่านก่อนเริ่ม ZC task ทุกครั้ง

---

## ปัญหา: CRF มี machinery ที่กระจายอยู่ใน Parts ต่างๆ

Session ที่ผ่านมาพบซ้ำๆ ว่า:
- สร้าง object ใหม่ทั้งที่ object นั้นมีอยู่แล้วในอีก Part
- claim uniqueness โดยไม่ check joint conditions ที่ Part อื่นกำหนด
- ใช้ formula ที่ simplified version ของ formula ที่ถูกต้องใน Part อื่น

---

## รายการ Objects ที่กระจาย — เช็คก่อนสร้างใหม่

### 🔴 HIGH RISK: เจอ scar tissue จากการไม่เช็ค

| Object | Parts ที่อยู่ | Scar ที่เกิดขึ้น |
|--------|------------|----------------|
| **ε₀ derivation** | Part B (TLS), Part E (FIND-ZC38-03), Part F (ZC45) | ZC38 probe ใช้ Wald chain; ZC45 probe พบ 0.16% gap ระหว่าง canonical กับ chain formula |
| **n_m = 2d_s-1 vs 2^d_s-d_s** | Part B (LEM-Z302), Part C (THM-Z301) | ZC46 probe P4 fail เพราะใช้ formula ผิด — ที่ d_s=3 ให้ผลเท่ากัน แต่ที่ d_s อื่นต่างกัน |
| **Key Identity uniqueness** | Part B (THM-Z101), Part B (THM-FormStr) | ZC46 probe P1 fail เพราะ Key Identity มีสองคำตอบ (d_s=1 ด้วย) — ต้องใช้ FormStructure ด้วย |
| **CLM-DS02** (S_dep ⟹ □δ) | Part B/XIII (DepStab paper) | ZC45 — ไม่รู้ว่า Foundational Trilogy อยู่ใน Part B มาตั้งแต่ v17.0 |
| **DEF-MB01-07** (MB v1) | Part F (XXXII) แต่ pointer อยู่ Part C (XV) | ZC44 session: บอกว่า MB v1 ไม่มีใน Complete Edition — จริงๆ อยู่แล้ว |
| **SO(3) attractor** | Part B (V20.5/V20.6 simulation) | ZC46 — พบหลังจาก probe แล้วเท่านั้น ไม่ได้ search ก่อน |
| **FIND-ZC38-03** | Part E (ZC38, Part XXIX) | ZC45 — foundational chain มีอยู่แล้วก่อน ZC45 สร้างขึ้น |
| **ε₀,Agent cites Law 4** | Part F (CLM-AX11-01 eq.s10d) | ZC45 — smoking gun อยู่ใน Axiom 11 Upgrade ไม่ใช่ MB papers |
| **R = d_s·n_m/n** | ZC44 (FIND-ZC44-01), Part C (FIND-ZC18-B03) | ZC44 — สี่ representations มีอยู่แล้วใน ZC18-B section |
| **Casimir deficit** | Part B (SO(3) section), NotebookLM | ZC46 probe — ไม่มีใน formal papers เป็น atomic unit |

---

## Location Map: ของสำคัญอยู่ที่ไหน

```
Part A  → Axioms 0-12, Law 4, Key Identity (THM-Z101)
Part B  → TLS Layer, SO(3) attractor, Foundational Trilogy (Part XIII),
          Matter Split (DEF-Z202), LEM-Z302, ε₀ chain constants
Part C  → Z-Programme ZC14-ZC19, Part XV (Self-Applying), 
          Part XVIII (Bridge Spont→Agent), MB v1 pointer
Part D  → Lie Bridge, α_EM, R₁ layer, CLM-DS02 (via DepStab)
Part E  → ZC31-ZC40, FIND-ZC38-03 (ε₀ chain), K14 exact
Part F  → ZC41-ZC46, MB v1 (full), MB v2, Axiom 11 Upgrade,
          Gifts HIJ, Gift K
```

---

## Protocol เพิ่มเติมสำหรับ ZC task

### ก่อนเขียน paper ใหม่:

**Step 0 (ใหม่ — PWA-6 candidate):**
> ถ้า paper ใช้ constants หรือ formula เกี่ยวกับ:
> - ε₀ / derivation chain → search "FIND-ZC38-03" และ "Law 4 embodied"
> - d_s uniqueness → search "FormStructure" + "Key Identity" BOTH
> - n_m formula → ระวัง: LEM-Z302 ใช้ n_m=2d_s-1, Matter Split ใช้ n_m=n-d_s = 2^d_s-d_s (ที่ d_s=3 เท่ากัน แต่อื่นต่างกัน)
> - SO(3) attractor → search "V20.5" "V20.6" "isotropic 8D" ใน Part B
> - S_dep → DepStab paper อยู่ใน Part B/XIII ไม่ใช่ Part D เพียงอย่างเดียว
> - MB units → v1 อยู่ Part F XXXII, v2 อยู่ Part F XXXII, pointer อยู่ Part C XV

**Step 1 (PWA-3 existing):** อ่าน CRF_Complete_Index ก่อนเสมอ

**Step 2 (PWA-4 existing):** scan PM registry ของ parent papers ก่อน flag child paper

---

## NotebookLM Role

NotebookLM มีข้อมูล CRF รวมทั้งของเก่า (v1-v16) ที่ไม่ได้อยู่ใน `/mnt/project/`
ใช้ได้ดีสำหรับ:
- ดึง intuition / physical picture ที่อาจหายไปจาก current formal papers
- ตรวจสอบ "น่าจะมีอยู่แล้ว" ก่อน search
- เตือนว่ามี machinery ที่ยังไม่ได้ integrate

**แต่ระวัง:**
- NotebookLM อาจ synthesize / interpolate — ต้องตรวจสอบกับ project files เสมอ
- Objects ที่ NotebookLM mention อาจเป็น interpretation ไม่ใช่ formal atomic unit
- ถ้า NotebookLM บอกว่ามี → search project ก่อน accept

---

---

## PWA chain extension — PWA-14, PWA-15, and the toolchain triplet (June 2026)

*Added when Part N (ZC107–122) was integrated. PWA-7 through PWA-13 are held
in the upstream handoff chain (v17.8–v17.16); the entries below are the ones
exercised and proposed across the ZC99→ZC122 sessions and are recorded here so
the operational note is self-contained from PWA-14 onward.*

### PWA-14 — Verify the quantity a theorem runs on, before extracting from it

**Origin.** PM-ZC99-EXTRACT-01: ZC99 v1 fit `(n_m−1)·c`, not the cost `c`
itself, inflating κ_R by a factor of 4. The error was not in the theorem but
in *which quantity* the extraction read off it.

**Rule.** Before pulling a constant out of a theorem, confirm the exact
quantity the theorem is a statement about. A theorem about a *per-rung* cost
and a theorem about a *total* cost differ by a factor of the rung count; the
formula will happily return either.

**Status in Part N.** Triggered and **decisive** repeatedly: it caught the
B(t)-vs-lift distinction in ZC107, the K_d counting subtlety in ZC113, and the
χ-map exactness in a later paper — in several cases the subtlety it surfaced
*became the theorem* rather than merely guarding it.

### PWA-15 — Read the workstream's status table before registering a search-GAP

**Origin.** ZC112: GAP-ZC111-01 item (ii) registered an open search for an
object that another Part had already derived and tabulated (a
scattered-knowledge scar — the same family as PWA-1/PWA-2).

**Rule.** Before registering a search-type GAP that names a workstream, read
that workstream's programme/status table (e.g. Z1–Z5) *in the same session*.
The table is one keybox; the check costs minutes; the miss costs an open gap
carried across sessions for a question the corpus closed two major versions
earlier.

**Status.** Proposed in ZC112, applied as standard from ZC113 onward. Adopted
into the operational chain with Part N.

---

## Toolchain triplet — PWA-TC-01/02/03 (merged from the ZC120 compile session)

*Three failures surfaced in one ZC120 compile session (≈ five debug cycles,
resolved by empirical bisection). The "damage surfaces far from the cause"
signature is the common thread — elegant diagnosis failed each time; bisection
won.*

### PWA-TC-01 — Never begin a longtable row with a parenthesis
A Master Status Table row beginning `(C2) of THM-... &` produced a cascade of
118 XeLaTeX errors (`\cmrsideswitch` undefined; xcolor `\XC@calc@` "Extra
\else"; "Illegal unit of measure") reported at *later, unrelated* environments
(layerbox, genealogybox). **Rule:** in `longtable` (defensively any tabular),
never let a row's first token be `(`; prefix a word (`Premise (C2) …`) or wrap
it (`{(C2)} …`). **Recognition:** errors naming `\cmrsideswitch`,
`MT@find@file`, or `\XC@calc@` at innocent-looking table or `\end{<box>}`
lines → suspect a row-initial `(` upstream.

### PWA-TC-02 — microtype + amssymb fonts inside longtable
With `\usepackage[protrusion=false,expansion=false]{microtype}`, a paper that
also uses `\mathbb` (amssymb msa/msb fonts) inside table-bearing content
triggers microtype's lazy per-font config loading in fragile groups,
contributing to the TC-01 cascade. **Rule:** for ZC papers using `\mathbb`
near long tables, omit microtype entirely (protrusion/expansion were disabled
anyway, so typography is unchanged); annotate the omission.

### PWA-TC-03 — `\dH` is not a free macro name
`\providecommand{\dH}{\delta H}` silently fails (T1/fontenc reserves the
`\dh`/`\DH` eth family; the mixed-case neighbour collides in practice).
**Rule:** never use `\dh`, `\DH`, or `\dH` as math macro names; use `\dHm`,
`\dHsplit`, etc. General form: check single/double-letter macro names against
the fontenc/babel text-command space before use. *(This is why the Part N
net-new set uses `\dHm`, `\dHbr`, `\dHsp` — never `\dH`.)*

*Toolchain triplet filed by Ougit Jarittum; merged into the main PWA Note with
Part N integration. The standalone addendum `CRF_PWA_Addendum_Toolchain_v1.md`
is now SUPERSEDED by this section.*

---

## Scars ที่ควร remember ตลอด

1. **ZC32 scar (PWA-1):** ไม่อ่าน adjacent ZC papers ก่อน → สร้าง machinery ซ้ำ
2. **ZC33 scar (PWA-2):** ไม่อ่าน Part B/C ก่อน → สร้าง τ_i ทั้งที่ T_avg + Jaynes มีอยู่แล้ว
3. **ZC46 scar (PWA-PM-01):** ใช้ formula n_m=2^d_s-d_s แทน n_m=2d_s-1 ใน LEM-Z302
4. **ZC45/MB scar:** ไม่รู้ว่า Foundational Trilogy อยู่ใน Part B มาตั้งแต่ v17.0
5. **ZC46 scar (P1):** Key Identity เพียงอย่างเดียว ≠ uniqueness — ต้องใช้ FormStructure ด้วย

---

*Generated: May 2026 | Last extended: June 2026 (PWA-14/15 + toolchain triplet, Part N)*
*Cross-reference: HANDOFF_NOTE_v17_8.md, CRF_Complete_Index_v17_8*
