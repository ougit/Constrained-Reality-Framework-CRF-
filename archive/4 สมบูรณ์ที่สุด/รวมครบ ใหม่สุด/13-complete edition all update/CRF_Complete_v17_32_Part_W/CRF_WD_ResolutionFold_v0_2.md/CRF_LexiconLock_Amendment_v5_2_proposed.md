# CRF LexiconLock — Proposed Amendment v5.1 → v5.2

**The Resolution Fold: two further layers, a two-axis assignment test, and a
second price regime**

**Status:** patch-ready proposal. Nothing is applied. Ratification is the
author's.
**Basis:** CRF_WD_ResolutionFold v0.2 (reasoning), v0.1 (superseded, preserved).
**Form:** every item gives BEFORE (verbatim from v5.1) and AFTER (proposed), so
the diff is auditable.
**Order:** items are numbered in the order they must be applied; A1 is a
prerequisite for A2--A5.

---

## A0. Summary of the change

| # | target | change | kind |
|---|---|---|---|
| A1 | §6.1 DEF-RN06 | one-axis test → two-axis test | **corrects a known defect** |
| A2 | §2 DEF-RN02 | 3+1 layers → 3+2 layers; Instrument demoted from layer to imprint | structural |
| A3 | §2 cost column | gloss corrected: possibility paid, not price of collapse | wording |
| A4 | §2, new entry | $\mathrm{max}\beta$ named, with two terms; position fixed, content empty | **names a gap** |
| A5 | §3.1, new rows | vocabulary entries, Thai / English / Pali | vocabulary |
| A6 | §2, note | $\mathbb{Z}_{15}$'s layer placement | filing |

No theorem is revised by any item. What changes is where results are filed,
how the cost column is read, and which test assigns layers.

---

## A1. DEF-RN06 — Receiver-Independence Test, replaced

### Why

The test has two outcomes; the framework has five layers after A2 and had four
before it. Three quantities are known to be misfiled by it:

1. **Instrument quantities** (estimator null, finite-$N$ floor,
   seed-inflation, window choice) are not definable without $R$-events, so the
   test sends them to $R_{\max}$ — while §2.1 states they are
   *"ไม่ใช่กฎ และไม่ใช่ engine"*. §2.1 also records that this misattribution
   *"ยืนอยู่เจ็ดเปเปอร์เพราะไม่มีคำสำหรับมัน"*. **The word was added in v5; the
   test that assigns the word was not.**
2. **บารมี $\Phi$** — Genesis Addendum §14.3 runs the test and records
   *"ทั้งสองข้างเป็น $R_0$-structural … admissible"*, while DEF-MB04 defines
   Barami as an accumulated record of visesa/nibbedha choices, and choices are
   $R$-events. $R_0$ in role, $R_{\max}$ in content; the test has no box.
3. **$\mathbb{Z}_{15}$** — see A6; the test cannot place it either way.

### BEFORE (v5.1 §6.1, verbatim)

> ### 6.1 DEF-RN06 — Receiver-Independence Test *(v4 meaning, retained)*
>
> > ปริมาณนี้นิยามได้ชัดเจนหรือไม่ หากไม่มี R-event เกิดขึ้นเลย
> > **ได้** → ชั้น $R_0$ → ใช้คำ "Resolution / Constraint"
> > **ไม่ได้** → ชั้น $R_{\max}$ → ใช้คำ "Information" ได้

### AFTER (proposed §6.1, DEF-RN06-v2)

> ### 6.1 DEF-RN06-v2 — Layer Assignment Test *(two axes; replaces the v4 test)*
>
> ถามสองคำถาม ไม่ใช่คำถามเดียว
>
> **แกนที่ 1 — Receiver-Independence.** ปริมาณนี้นิยามได้ชัดเจนหรือไม่
> หากไม่มี $R$-event เกิดขึ้นเลย
>
> **แกนที่ 2 — Price Regime.** ปริมาณนี้ถูกตีราคาด้วยระบอบใด
> — $\beta$ (ก่อนถึง $R_{\max}$, ราคาของการเป็นความจริง)
> หรือ $\mathrm{max}\beta$ (หลัง $R_{\max}$, ราคาตามศักยภาพของวัตถุนั้น)
>
> | | นิยามได้โดยไม่มี $R$-event | ต้องมี $R$-event |
> |---|---|---|
> | **ระบอบ $\beta$ (ขาขึ้น)** | $R_0$ | $R_1$, $R_{\max}$ |
> | **ระบอบ $\mathrm{max}\beta$ (ขาลง)** | *(ว่าง — ดูหมายเหตุ)* | $\mathrm{max}R_1$, $\mathrm{max}R_0$ |
>
> **กฎคำศัพท์ ตามคอลัมน์ ไม่ใช่ตามช่อง:**
> คอลัมน์ซ้าย และ $\mathrm{max}R_0$ (เพราะมันบีบ) → ใช้ "Resolution / Constraint"
> $R_{\max}$ เท่านั้น → ใช้ "Information" ได้
>
> **หมายเหตุช่องว่าง.** ช่อง (นิยามได้โดยไม่มี $R$-event, ระบอบ
> $\mathrm{max}\beta$) ถูกเว้นไว้โดยตั้งใจ ปริมาณเช่นนั้นจะเป็นโครงสร้างที่มีอยู่
> ก่อนอะไรถูกตัดสิน แต่มีราคาเฉพาะหลังจากนั้น ยังไม่มีการสำรวจว่าคอร์ปัสมีหรือไม่
> **ผลลัพธ์ทั้งสองทางเป็นสิ่งที่ควรบันทึก**

### Retroactive effect

Applying DEF-RN06-v2 refiles three quantities and revises none:
Instrument $\to \mathrm{max}R_1$ (as imprint, A2); $\Phi \to \mathrm{max}R_0$;
$\mathbb{Z}_{15}$ (the group) $\to R_{\max}$ (A6).

---

## A2. DEF-RN02 — the layer table, extended and re-levelled

### BEFORE (v5.1 §2, structure)

| ชั้น | นิยาม | ต้นทุน $T$ |
|---|---|---|
| $R_0$ (Current) | ชั้นข้อมูลพื้นฐาน | $T=0$ |
| $R_1$ (Wave) | รูปแบบการแพร่ของ $D_{\rm KL}$ ก่อนยุบตัว | $\varepsilon_0^2\Sigma_{\rm inv}dt$ |
| $R_{\max}$ (Node) | ชั้นข้อมูลที่ตัดสินแล้ว | $\beta$ |
| **Instrument** | ชั้นที่กระบวนการวัดบังคับขึ้น | ไม่มี cost-$T$ |

### AFTER (proposed §2)

**The ladder folds at $R_{\max}$.** The ascent is becoming real; the descent is
being real and continuing. They meet at $R_{\max}$ and nowhere else. The
descent is **not the ascent reversed**: it is the same flow $S_{dep}\to S_{ind}$
running again under a ceiling the $R_{\max}$ event set.

$$
\underbrace{R_0 \to R_1 \to R_{\max}}_{\text{ขาขึ้น}}
\qquad
\underbrace{R_{\max} \to \mathrm{max}R_1 \to \mathrm{max}R_0}_{\text{ขาลง}}
$$

| ชั้น | นิยาม | ลักษณะเฉพาะ | ต้นทุน | ตัวอย่าง |
|---|---|---|---|---|
| $R_0$ (Current) | ชั้นข้อมูลพื้นฐาน | เป็นอิสระจากผู้สังเกต | $T=0$ — ยังไม่จ่ายอะไร | $\nabla\Pr$, $D_0$, สนามข้อจำกัด, จำนวนนับ |
| $R_1$ (Wave) | รูปแบบการแพร่ของ $D_{\rm KL}$ ก่อนยุบตัว | กำลังไหลไปหาการตัดสิน | $\varepsilon_0^2\Sigma_{\rm inv}dt$ — $\varepsilon_0$ อยู่ในสูตรฐานะ**เครื่องขับ** ไม่ใช่ยอด | โครงสร้างคลื่น, $F$, $\Psi$, $\Phi_{\rm wave}$ |
| $R_{\max}$ (Node) | ชั้นข้อมูลที่ตัดสินแล้ว | Born; จ่ายเต็ม | $\beta = 2.2121135$ | $R$-event, สารสนเทศแชนนอน, กลุ่ม $\mathbb{Z}_{15}$ (A6) |
| **$\mathrm{max}R_1$** *(new)* | **คลื่นของวัตถุเอง หลังจากมันเป็นความจริงแล้ว — อัตลักษณ์ของมันในรูปคลื่น** | **เป็นของวัตถุ ไม่ใช่ของผู้สังเกต; $R$-event ไม่เขียนมัน แต่มันมีพลวัตของตัวเอง** | $\mathrm{max}\beta$ (A4) | **HYP-ZC164-01: ช่องเฟส, *"its own dynamics preserve the birth pattern whole"*** |
| **$\mathrm{max}R_0$** *(new)* | **กระแสของวัตถุเอง — $S_{dep}\to S_{ind}$ ที่ยังไหลต่อ ใต้เพดานที่ $R_{\max}$ ตั้งไว้** | **เหมือน $R_0$ ทุกอย่าง ยกเว้นศักยภาพถูกจำกัด; นี่คือที่ที่วัตถุต่างกัน** | $\mathrm{max}\beta$ (A4) | **$\Omega_i=D_{\rm KL}(C_i\|P)$; บารมี $\Phi$; $N^*(B)$ ในฐานะ history functional** |

### §2.1 replaced — Instrument is not a layer

**BEFORE:** §2.1 introduces Instrument as a fourth layer, on the evidence that
roughly a third of $a(N,g)$ belongs to it (ZC188).

**AFTER (proposed):**

> ### 2.1 ชั้น Instrument คือรอยประทับ ไม่ใช่ชั้น (DEF-RN08-v2)
>
> เครื่องวัดคือ **วัตถุ** มันจึงมีคลื่นของตัวเอง ($\mathrm{max}R_1$) และคลื่นนั้น
> ปรากฏในข้อมูล สิ่งที่ v5 เรียกว่า "ชั้น Instrument" คือ **รอยประทับของ
> $\mathrm{max}R_1$ ของอุปกรณ์ ที่รั่วเข้ามาในบันทึก** — ไม่ใช่ชั้นที่ห้า
>
> ต้องแยกสามอย่าง:
>
> | | คืออะไร | สถานะ |
> |---|---|---|
> | คลื่นของวัตถุเอง | ภววิทยา มีราคา | **ชั้น $\mathrm{max}R_1$** |
> | คำอธิบายที่นักฟิสิกส์เขียน | ญาณวิทยา | **ไม่ใช่ชั้น** — เป็นเงาของชั้น |
> | สิ่งที่อุปกรณ์บังคับ | คลื่นของ*อุปกรณ์*รั่วเข้ามา | **หลักฐานว่า $\mathrm{max}R_1$ มีจริง** |
>
> **กฎการใช้เดิมยังคงอยู่ทั้งหมด** (PWA-37: ต้องสร้าง engine-free null ที่มี
> finite-$N$ และ pipeline เดียวกัน ก่อนบอกว่าสิ่งใดเป็นของ engine) สิ่งที่
> เปลี่ยนคือคำอธิบายว่าทำไมกฎนั้นถึงจำเป็น: ไม่ใช่เพราะ "เครื่องมือทำให้เพี้ยน"
> แต่เพราะ **เครื่องมือเป็นวัตถุที่กำลังไหลอยู่เหมือนกัน**

---

## A3. The cost column — gloss corrected

**BEFORE:** the column is headed "ต้นทุน $T$" with no gloss; in practice it has
been read as *the price of collapse*, which explains nothing.

**AFTER (proposed), inserted under the table:**

> **อ่านคอลัมน์ต้นทุนว่า: ความเป็นไปได้ที่ถูกจ่ายไป**
>
> $T(R_0)=0$ เพราะยังไม่มีอะไรถูกตัดสิน จึงยังไม่เสียความเป็นไปได้ใด
> $T(R_1)$ กำลังสะสม
> $T(R_{\max})=\beta$ เพราะตัดสินแล้ว จ่ายเต็ม
>
> น้ำกลายเป็นน้ำแข็ง จ่าย *การไม่เป็นของเหลว ไม่เป็นไอ*
> เชื้อเพลิงกลายเป็นเปลวไฟ จ่ายสิ่งที่มันเคยเป็น
> คนที่เลือก จ่ายทุกทางที่ไม่ได้เลือก
> คู่พัวพันที่ถูกสังเกต จ่ายความพัวพันของมัน
>
> ทั้งสี่คือบัญชีเดียวกัน

*(ZC191--208 counted, in closed form and at every carrier number, how many
kinds of entanglement there are to pay. That is the same column.)*

---

## A4. $\mathrm{max}\beta$ — the second price regime, named

### The two regimes

$$
\underbrace{\beta = 2.2121135}_{\substack{\text{อีเวนต์แรก}\\ \text{ราคาของการเป็นความจริงเลย}}}
\qquad
\underbrace{\mathrm{max}\beta}_{\substack{\text{หลังจากนั้น}\\ \text{ราคาตามศักยภาพของวัตถุนั้น}}}
$$

$\beta$ is a single constant because **crossing the line is the same act for
everything**. Afterwards the price depends on what was become.

### AFTER (proposed new entry in §2)

> **$\mathrm{max}\beta$ — ราคาตามศักยภาพ / standing price**
>
> **บรรทัดแรก และห้ามละ:** $\beta$ เป็น**จำนวน**; $\mathrm{max}\beta$ เป็น
> **ฟังก์ชันบนวัตถุ ไม่ใช่ค่าคงที่** ใครอ่านว่า "ค่าคงที่อีกตัวเหมือน $\beta$"
> คืออ่านผิด
>
> $$\mathrm{max}\beta \;=\; \underbrace{\mathrm{max}\beta_{\rm con}}_{\text{ตามสภาพ}} \;+\; \underbrace{\mathrm{max}\beta_{\rm sel}}_{\text{ตามการเลือก}}$$
>
> | เทอม | คือ | ใครมี |
> |---|---|---|
> | $\mathrm{max}\beta_{\rm con}$ *(constitutive)* | ราคาที่วัตถุจ่ายเพราะมันเป็นสิ่งนี้ — น้ำแข็งจ่ายการละลาย | **ทุกสิ่งที่ตกผลึกแล้ว** |
> | $\mathrm{max}\beta_{\rm sel}$ *(elective)* | ราคาที่ระบบจ่ายเพราะมัน**เลือก**ทางนี้ ไม่ใช่ทางอื่น ภายในศักยภาพที่มี | **เฉพาะระบบที่เลือก** |
>
> **สถานะ: ตำแหน่งถูกตรึง เนื้อหาว่าง** ยังไม่มีสูตรสำหรับเทอมใด นี่คือ
> gap ที่มีที่อยู่ตาม PWA-48 — ตำแหน่งถูกกำหนดก่อนที่จะรู้ว่าเนื้อหาคืออะไร

### Why the split is required, not decorative

An object does not select. Ice melts at the rate ice melts; its price follows
from what it became. A living system **chooses among** what its ceiling allows,
and pays for the choosing on top of the being.

**The corpus already carries the elective term under another name.** DEF-MB04
defines บารมี as *an accumulated record of visesa/nibbedha choices* — of
**choices**, not of states. So:

$$
\Phi \;=\; \text{ยอดสะสมของ } \mathrm{max}\beta_{\rm sel}
$$

and the living / non-living distinction becomes a statement about terms:

| | $\mathrm{max}\beta_{\rm con}$ | $\mathrm{max}\beta_{\rm sel}$ | accumulates as $\Phi$ | re-enters |
|---|---|---|---|---|
| non-living | ✓ | — | — | — |
| living | ✓ | ✓ | ✓ | ✓ |

**And this is consistent with FIND-GJ-01, which is the check.** That finding
records $\varepsilon_0$ as *the same floor* for matter (Spontaneous) and mind
(Agentive). Under the split, the **floor is shared and the price structure is
not**: both are conditioned to the same degree at the limit, but only one of
them pays a second term. Same $\delta$, same $\varepsilon_0$, different number
of terms.

**Where the elective term's mechanism already sits.** DEF-MB06's faculty-gates
(*"a forward choice is available only when all three faculties are present, and
the ease with which it is taken is set by how fully each is present"*) price
the taking; $N^*(B)$ is the history functional that accumulates it; $B$ is the
accumulation. Part L's finite-$B$ regime is where $\mathrm{max}\beta_{\rm sel}$
is live, and its $B\to\infty$ limit is where the history-dependence washes out.

*(This paragraph files existing results; it derives nothing and promotes
nothing.)*

---

## A5. §3.1 — vocabulary table, new rows

| ภาษาไทย | ภาษาอังกฤษ | บาลี / สัญลักษณ์ |
|---|---|---|
| **คลื่นของวัตถุ** | Object's Own Wave | $\mathrm{max}R_1$ |
| **กระแสใต้เพดาน** | Constrained Current | $\mathrm{max}R_0$ |
| **ราคาตามศักยภาพ** | Standing Price | $\mathrm{max}\beta$ |
| **ราคาตามสภาพ** | Constitutive Price | $\mathrm{max}\beta_{\rm con}$ |
| **ราคาตามการเลือก** | Elective Price | $\mathrm{max}\beta_{\rm sel}$ / บารมี (สะสม) |
| **การพับ** | The Fold | $R_{\max}$ |

**Naming note.** The prefix $\mathrm{max}$ means *on the far side of
$R_{\max}$*, matching the existing $\mathrm{max}R_1$, $\mathrm{max}R_0$. The
Pali column is left empty for the first four; for the elective price the corpus
already supplies **pāramī** in its accumulated form (DEF-MB04). No new Pali term
is proposed — that is the author's to assign, and doctrinal terms carry
commitments this document should not make.

---

## A6. $\mathbb{Z}_{15}$ — layer placement note

> **หมายเหตุ (ใหม่).** ต้องแยกสองสิ่งที่ใช้ชื่อเดียวกัน
>
> | | คือ | ชั้น |
> |---|---|---|
> | **จำนวน** $d_s\!\cdot\!n_m = 15$ | การนับ นิยามได้โดยไม่มี $R$-event | $R_0$ |
> | **กลุ่ม** $\mathbb{Z}_{15}$ พร้อม $Q_3$, $Q_5$ | โครงสร้างบนสปีชีส์ที่ตัดสินแล้ว | $R_{\max}$ |
>
> **ผลที่ตามมา และเป็นทฤษฎีบท.** สำมะโนบริบทอยู่ระหว่าง $R_1$ กับ $R_{\max}$
> (maximal commuting set คือ *อะไรตัดสินร่วมกันได้* ซึ่งไม่ใช่คลื่นและไม่ใช่ผล)
> ระบบใน $R_{\max}$ จึงมองขึ้นไปไม่ได้ รูปเชิงปริมาณคือ THM-ZC208-08:
> orbit ของ $\mathbb{Z}_{15}$ มีขนาดหาร $15$ คือ $\{1,3,5,15\}$; สำมะโนแบ่ง
> $9+6$ ย่อยเป็น $3,6,1,2,3$; และ $9$, $6$, $2$ ไม่หารสักตัว
>
> $$\text{การแยก separable}/\text{entangled มองไม่เห็นจาก } \mathbb{Z}_{15}
> \text{ โดยหลักการ}$$
>
> **การตรวจสนับสนุน.** ถ้า $\mathbb{Z}_{15}$ เป็น $\mathrm{max}R_0$ มันควรมี
> อำนาจบางอย่างเหนือโครงสร้างความเป็นไปได้ที่ rank 2 — มันไม่มีเลย: ไม่มีธาตุ
> อันดับ 15 จึงไม่มี subgroup อันดับ 15 (ตรวจในบ้าน; element orders
> $\{1,\dots,6\}$)
>
> **ผลต่อประจุ.** $Q_3$, $Q_5$ เป็นข้อความชั้น $R_{\max}$ นี่กำหนดขอบเขตว่ามัน
> อยู่ที่ไหน และ**ไม่แก้ไขอะไรเกี่ยวกับมัน** ไม่มีอะไรใน ZC203--208 ทำให้มัน
> อ่อนลง

---

## A7. What is NOT amended

- **No theorem is revised.** Every result cited stands.
- **PWA-37 stands unchanged.** The engine-free-null requirement is untouched;
  only its explanation is deepened (A2 §2.1).
- **The Information ban stands.** "Information" remains forbidden for $R_0$-side
  quantities, now extended to $\mathrm{max}R_0$ by the column rule (A1).
- **$\varepsilon_0$ gets no new role.** It is the "dep" in $S_{dep}$ — the
  amount of not-freeness that defines conditioned stability — and it is
  **not** a price. It appears in $T(R_1)$ as the driver of the flow, and as the
  floor $I_{\rm eff}=\ln 2+\varepsilon_0$, and those are the same fact seen from
  the two ends of the ladder. Its bare use remains banned (v5 §7).
- **No formula for $\mathrm{max}\beta$.** A4 names a gap and fixes its position.
  Free energy / exergy, entropy production and decoherence rate each satisfy
  three necessary conditions (zero at equilibrium; object-dependent; arise after
  the object exists) and **none is adopted**; PWA-47 requires each to be
  disposed of individually first.
- **Nothing about Phase 3 or Phase 4.** Part L's Phase-4 Observer and Part F's
  State 10 are cited as filing evidence only. Non-human life is the correct
  first case for that work and is not begun here.
- **$\Omega$ = accumulated $\mathrm{max}\beta$ is a reading, not an identity.**

---

## A8. Ratification checklist

- [ ] **A1 first.** Everything else needs layers to be assignable. Verify by
      re-running DEF-RN06-v2 on the three known victims and confirming each
      lands in the new box.
- [ ] **A2** applied; Instrument demoted with §2.1 replaced, PWA-37 preserved
      verbatim.
- [ ] **A3** cost gloss inserted.
- [ ] **A4** $\mathrm{max}\beta$ entered with the object-indexed warning as its
      first line, and the two terms marked **content-empty**.
- [ ] **A5** vocabulary rows added; Pali column left to the author.
- [ ] **A6** $\mathbb{Z}_{15}$ note added; the number/group split stated.
- [ ] Bug Register: DEF-RN06's seven-paper misattribution recorded as **cause
      identified** (a one-axis test in a two-axis framework), not merely as a
      symptom fixed.
- [ ] PWA Note: the guard from PM-RF-01 offered — *before assigning a layer,
      ask whose the quantity is: the object's or the observer's.*
- [ ] Index and Genesis Addendum §13 cross-reference: $\varepsilon_0$ as
      Tier 0's formal content (per WD v0.2 §1), pending author ratification.

---

## A9. Kill conditions attached to this amendment

- **KA-1** DEF-RN06 applied literally sends an Instrument quantity to
  $R_{\max}$. *(If not, A1 is void and A2--A6 lose their motivation.)*
- **KA-2** At least three distinct corpus quantities are object-indexed, need
  $R$-events for content, and function as constraints.
  *(Currently: $\Omega_i$, $\Phi$, $N^*(B)$.)*
- **KA-3** The elective term is non-empty only for systems that accumulate a
  record of taken transitions and feed it back. *(DEF-MB04's wording is the
  evidence; no independent test is offered here.)*
- **KA-4** $\mathrm{max}\beta$ must stay content-empty until a formula is
  derived or a candidate is disposed of by PWA-47 — **not matched by
  resemblance.**
- **KA-5** If $\mathbb{Z}_{15}$ is $R_{\max}$ it has no generative purchase on
  rank-2 structure. *Verified: no element and no subgroup of order 15.*
- **KA-6** No item in this amendment may change the truth value of any
  registered theorem. *Checked item by item; all six are filing, wording or
  test-replacement.*
