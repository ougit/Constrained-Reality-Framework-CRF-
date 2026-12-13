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

## Scars ที่ควร remember ตลอด

1. **ZC32 scar (PWA-1):** ไม่อ่าน adjacent ZC papers ก่อน → สร้าง machinery ซ้ำ
2. **ZC33 scar (PWA-2):** ไม่อ่าน Part B/C ก่อน → สร้าง τ_i ทั้งที่ T_avg + Jaynes มีอยู่แล้ว
3. **ZC46 scar (PWA-PM-01):** ใช้ formula n_m=2^d_s-d_s แทน n_m=2d_s-1 ใน LEM-Z302
4. **ZC45/MB scar:** ไม่รู้ว่า Foundational Trilogy อยู่ใน Part B มาตั้งแต่ v17.0
5. **ZC46 scar (P1):** Key Identity เพียงอย่างเดียว ≠ uniqueness — ต้องใช้ FormStructure ด้วย

---

*Generated: May 2026 | Update whenever new scar is found*
*Cross-reference: HANDOFF_NOTE_v17_8.md, CRF_Complete_Index_v17_8*
