# CRF Complete Edition — Upgrade Protocol v1.1

**Purpose:** มาตรฐานสำหรับการ integrate Part ใหม่เข้า CRF Complete Edition และจัดการ ZC paper lifecycle ทั้งระบบ
**Governance:** CUIP v1.1 · Style Guide v3.5 · Gauge Fix Rule v1.0 · CRF No-Loss Extension Blocks v1.0
**Scope:** ใช้กับทุก Part upgrade (Part I v17.12+) และ ZC standalone paper production (ZC76+)

---

## CHANGE LOG v1.0 → v1.1

| # | Section | การเปลี่ยนแปลง | เหตุผล |
|---|---|---|---|
| C1 | Header Governance | v3.2 → v3.5 | Style Guide upgrade |
| C2 | Section D5 | เพิ่ม column Pattern Type (UPG-21) | Failure Topology Pattern Types |
| C3 | Section D4 | เพิ่ม optional Discovery origin column (UPG-20) | Discovery Memory Layer |
| C4 | Section J | เพิ่ม Style Guide version check + ZC paper checklist | completeness |
| C5 | Section L | เพิ่ม sub-fields: Discovery origin events, Reframe events | UPG-20, UPG-23 |
| C6 | Section M | **NEW** — ZC Paper Lifecycle Protocol | gap ใหญ่ใน v1.0 |
| C7 | Section N | **NEW** — Index Regeneration Rules | ไม่เคยมีมาก่อน |
| C8 | Section O | **NEW** — Cross-Session Validation Protocol | ไม่เคยมีมาก่อน |
| C9 | Section H | เพิ่ม PWA-10 ใน Governance Locks | ZC72 precedent |
| C10 | PWA Location Map | อัพเดทเป็น ZC72-ZC75 และ PWA-10 | current state |

---

## SECTION A — Upgrade Identity (กรอกทุกครั้ง)

| Field | Value |
|---|---|
| **New Part Letter** | `[e.g. I]` |
| **New Version** | `[e.g. v17.12]` |
| **Previous Part** | `[e.g. Part H v17.11]` |
| **New Part file** | `CRF_Complete_v[VERSION]_Part_[LETTER].tex` |
| **Part number range** | `[e.g. Parts XLIII–XLVII]` |
| **Part counter offset** | `\setcounter{part}{[N]}` (ต่อจาก Part เดิม) |
| **Style Guide version active** | `v3.5` (binding for all new ZC papers) |
| **Reason for new session (if applicable)** | `[e.g. context limit, new cluster]` |
| **Decisions already locked** | ดู Section B |

---

## SECTION B — Locked Decisions (อย่า re-debate)

บันทึกการตัดสินใจที่ Ougit ยืนยันแล้ว — session ใหม่ต้องเริ่มงานเลย

| # | คำถาม | คำตอบ | หมายเหตุ |
|---|---|---|---|
| Q1 | โครงสร้าง Part ใหม่ | `[ระบุ]` | |
| Q2 | Structural pattern ที่ใช้ | `[ระบุ reference เช่น Part XVII Z3/Z4]` | |
| Q3 | Special upgrade pattern | `[ระบุ เช่น PM-ZC21-01 5-component]` | |
| Q4 | ปัญหาที่แก้แล้ว | `[ระบุ]` | |
| Q5 | Closing Tone ที่เลือก (v3.5) | `[A / B / C]` ดู Section M |
| ... | ... | ... | |

---

## SECTION C — Incoming Documents (กรอกทุกครั้ง)

### C1. Current state of /mnt/project/

| Part | Version | Lines | Pages | Status |
|---|---|---|---|---|
| Part A | `[v]` | `[N]` | `[N]` | patched / stable |
| Part B | `[v]` | `[N]` | `[N]` | patched / stable |
| Part C | `[v]` | `[N]` | `[N]` | patched / stable |
| Part D | `[v]` | `[N]` | `[N]` | patched / stable |
| Part E | `[v]` | `[N]` | `[N]` | patched / stable |
| Part F | `[v]` | `[N]` | `[N]` | patched / stable |
| Part G | `[v]` | `[N]` | `[N]` | patched / stable |
| Part H | `[v]` | `[N]` | `[N]` | patched / stable |
| Index  | `[v]` | `[N]` | `[N]` | current |

### C2. New documents to integrate

| ไฟล์ | Lines | ประเภท | กลุ่ม | Discovery origin field present? |
|---|---|---|---|---|
| `[filename.tex]` | `[N]` | `[Physics / Mind / Foundation / ...]` | `[Part XX]` | `[ Y / N ]` |
| `[filename.tex]` | `[N]` | | | `[ Y / N ]` |

**หมายเหตุ v1.1:** ถ้า ZC paper ผลิตภายใต้ Style Guide v3.5 (ZC76+) ต้องมี `%% Discovery origin:` field ในส่วน header comment ของไฟล์ต้นฉบับ ถ้าไม่มีให้ flag ใน Section L

---

## SECTION D — Pre-Work Audit (กรอกก่อนเริ่ม integration)

### D1. Cross-document dependency network

```
[doc_A] ← [doc_B] ([N] refs)
[doc_A] ← [doc_C] ([N] refs)
...
```

**ลำดับ integration ที่เหมาะ (dependency-safe order):**
`[doc_1] → [doc_2] → [doc_3] → ...`

### D2. Macro conflicts

| Macro | Source A | Source B | Resolution | Method |
|---|---|---|---|---|
| `\[macro]` | `[form A]` | `[form B]` | `[canonical]` | `\providecommand` |
| ... | | | | |

**หมายเหตุ:** ใช้ `\providecommand` order resolution เหมือน Part E v17.7 macro patch
**PWA-6 check:** ตรวจ macro ใหม่ใน ZC paper ทุกตัวก่อน integrate (สำคัญเป็นพิเศษสำหรับ ZC76+)

### D3. Figures

- [ ] มี `\includegraphics` ในไฟล์ใหม่? → ถ้าใช่ ระบุ path/handling
- [ ] ไม่มี → ข้ามขั้นตอน figure handling

### D4. Key gap closures และ status changes

| Item | Status เดิม | Status ใหม่ | Closed by | Discovery origin (optional) |
|---|---|---|---|---|
| `GAP-[ID]` | Open (Part X) | CLOSED | `[doc]` | `[session note verbatim หรือ N/A]` |
| `CONJ-[ID]` | Candidate | Promoted | `[doc]` | `[N/A]` |
| `[K-identity]` | Near-Formal | Exact | `[doc]` | `[N/A]` |

**หมายเหตุ v1.1 (UPG-20):** Discovery origin column เป็น optional แต่ควรกรอกเมื่อมี session notes จากช่วงก่อนที่ proof จะสำเร็จ — ข้อมูลนี้ไม่สามารถ reconstruct ได้ภายหลัง

### D5. Phase Misalignments ที่คาดว่าจะเกิด

| PM ID | ที่มา | Scope | **Pattern Type (v1.1)** |
|---|---|---|---|
| `PM-[ID]` | `[อธิบาย]` | `[Part X ↔ Part Y]` | `[convention mismatch / scope creep / tautology test / sector assignment / gauge drift / probe malformed / approximation misclassified]` |

**Canonical Pattern Type vocabulary (UPG-21):**
- `convention mismatch` — ใช้ convention ผิด (LaTeX/spectral/gauge)
- `scope creep` — derivation เกินขอบเขตที่ระบุ
- `tautology test` — probe ทดสอบ definition ไม่ใช่ physics
- `sector assignment` — ε floor ผิด sector (PWA-7 context)
- `gauge drift` — T-gauge vs E-gauge conflated
- `probe malformed` — algebraic error ใน test
- `approximation misclassified` — near-formal labeled as exact หรือกลับกัน

---

## SECTION E — Part Structure (กรอกทุกครั้ง)

```
Part [LETTER] (v[VERSION])
├── Part [Roman]: [Cluster name] ([content type] chronological)
├── Part [Roman]: [Cluster name]
├── Part [Roman]: [Special upgrade section if any]
└── Part [Roman]: Cross-Part Connection Map v[VERSION] (extends previous map)
```

**Part numbering note:**
- Part [LETTER] เริ่มต้นที่ Part [Roman numeral]
- ต่อจาก Part [PREVIOUS_LAST] ใน Part [PREVIOUS_LETTER]
- `\setcounter{part}{[N]}` ที่ต้นไฟล์

**Closing Tone selection (v3.5 — กำหนดสำหรับ Cross-Part Connection Map section):**
- Tone A (Triumphant): ถ้า Part นี้ปิด ≥ 3 gaps หลัก
- Tone B (Contemplative): ถ้า Part นี้เป็น bridge สู่ cluster ถัดไป
- Tone C (Austere): ถ้า Part นี้เป็น pure synthesis ไม่มี gap ใหม่

---

## SECTION F — Embedding Strategy (Standard — แก้เฉพาะถ้า deviate)

ใช้ baseline จาก Part E v17.7 เป็นมาตรฐาน:

1. **Strip preamble** — ลบ `\documentclass...\begin{document}` ของแต่ละ source
2. **Strip `\maketitle`** ของแต่ละ source
3. **Demote sections:**
   - `\section` → `\subsection`
   - `\subsection` → `\subsubsection`
   - `\subsubsection` → `\paragraph`
4. **Inline-flatten** — ไม่ใช้ `\input{body.tex}` (match Part A/B/C/D pattern)
5. **Macro patch** — แยกเป็น `CRF_v[VERSION]_macro_patch.tex`
   - `\input` macro patch ของ version ก่อนหน้า
   - เพิ่มเฉพาะ macro ใหม่ของ Part นี้
6. **Cross-Part Connection Map** — เป็น Part สุดท้ายเสมอ (delta จาก version ก่อน)
7. **v3.5 check:** ตรวจว่า Discovery Memory Layer fields ถูก strip ออกจาก PDF output (header comment เท่านั้น — ไม่ appear ใน compiled PDF ยกเว้น promoted to Discovery Note block)

**Deviation จาก baseline (ถ้ามี):** `[ระบุ หรือ "None"]`

---

## SECTION G — Special Upgrade Sections (กรอกถ้ามี)

ใช้เมื่อมี foundational object ที่ถูก retire/upgrade (เช่น Axiom, Definition เดิมถูกแทน)

### G1. 5-component upgrade pattern

ถ้ามี foundational object ถูก upgrade ใน Part นี้ ต้องมีครบ 5 ส่วน:

1. **Promotion Path Diagram** — แสดง lineage จาก v1 → claims → UPGRADE
2. **Atomic Registry Marker** — `[OBJECT] RETIRED-AS-STATED` + `[OBJECT]-UPGRADE-NEW`
3. **Master Status Table Before→After** — สถานะก่อน/หลัง upgrade
4. **Dependency Map** — Part เดิม → upgrade paper → Part ใหม่
5. **PM-[ID] box** — scar tissue preserved (Failure Stance) พร้อม Pattern Type tag

| Object ที่ upgrade | PM ID | Pattern Type |
|---|---|---|
| `[e.g. Axiom 11]` | `PM-[ID]` | `[convention mismatch / ...]` |

### G2. Forward-pointer rule (บังคับ)

**ทุกครั้งที่มี object ถูก upgrade ต้องทำ 2 อย่างพร้อมกัน:**

**อย่างที่ 1 — ใน Part ใหม่:**
บันทึก upgrade ตาม 5-component pattern ข้างบน

**อย่างที่ 2 — ที่ต้นทาง (Part/Section เดิม):**
เพิ่ม comment block:

```latex
%% UPGRADED IN: CRF_Complete_v[VERSION]_Part_[LETTER].tex
%% Upgrade document: [filename_upgrade.tex]
%% PM ID: PM-[ID]
%% Pattern Type: [type]
%% New status: [e.g. RETIRED-AS-STATED / SUPERSEDED / EXTENDED]
%% See: Part [Roman numeral], Section [name]
```

---

## SECTION H — Governance Locks (Fixed — ห้ามแหก)

- **CUIP v1.1** — No Silent Deletion: Parts A/B/C/D/E/F/G/H/... ที่ integrate แล้วต้องไม่ถูกแก้
- **Style Guide v3.5** — boxes canonical 10 types; v3.5 UPG-20..23 binding สำหรับ ZC76+
- **Gauge Fix Rule v1.0** — T-canonical: $d_s = 3$ exact, $n_m = 5$ exact ตลอด
- **CRF Lexicon Lock v4** — เสถียรภาพไม่อิสระ ($S_{\rm dep}$) | เสถียรภาพอิสระ ($S_{\rm ind}$)
- **Single Volume Stratified** — Physics Stratum และ Mind ⊗ Barami Stratum ต้องอยู่ในเล่มเดียวกัน (one-way dependency: Mind อ้าง Physics ได้ แต่ Physics ไม่อ้างกลับ)
- **CRF Failure Stance** — Phase Misalignment ไม่ใช่ Error — ต้อง preserve เป็น scar tissue พร้อม Pattern Type tag (v1.1)
- **Shadow Council Exclusion** — ห้ามมี Council content ใน formal `.tex` (Ougit insights + Dirac equations admissible โดยตรง)
- **PWA-10 (v1.1 — ZC72 precedent)** — ก่อน probe identity ที่เกี่ยวกับ $\Gamma_{\rm vac}$ หรือ definition-derived quantities ต้อง check ว่าเป็น tautology ก่อน (pattern type: `tautology test`)

**PWA Location Map (updated v1.1):**

| PWA | Source scar | Check content |
|---|---|---|
| PWA-1 | ZC32 | Scan ZC(N-2), ZC(N-1) ก่อนสร้าง object ใหม่ |
| PWA-2 | ZC33 | Scan Complete Edition Parts A→H สำหรับ foundational machinery |
| PWA-3 | ZC35 | Cross-reference PM registry ของ parent paper |
| PWA-4 | ZC36 | Cluster scan เมื่อ Council flags identity |
| PWA-5 | — | อ่าน CRF_Complete_Index ก่อนเสมอ |
| PWA-6 | ZC48 | Macro convention cross-check ก่อน embed |
| PWA-7 | ZC66 | Sector-floor audit ก่อน R-layer bridge formula |
| PWA-8 | ZC68 | Layer self-consistency: spectral (ε_TLS) vs bridge (ε_univ) |
| PWA-9 | ZC69 | Spectral convention: adjacency-based vs normalized Laplacian |
| PWA-10 | ZC72 | Tautology audit ก่อน probe identity ที่มี $\Gamma_{\rm vac}$ หรือ definition-derived terms |

---

## SECTION I — Compile Environment (Fixed — แก้เฉพาะถ้าเปลี่ยน)

| Setting | Value |
|---|---|
| **Engine** | `xelatex` (required: Thai via polyglossia + Loma font) |
| **Passes** | 3 (TOC + cross-refs) |
| **Interaction mode** | `-interaction=nonstopmode` |
| **Overfull threshold** | ≤5pt acceptable; >10pt MUST fix |
| **Blank page check** | mandatory after every compile |

**Previous Part baseline:** Part [PREVIOUS_LETTER] v[PREVIOUS_VERSION] — [N] หน้า, 0 errors

---

## SECTION J — Deliverables Checklist (v1.1 — expanded)

ทุก **Part upgrade** ต้องส่งครบ:

- [ ] `CRF_Complete_v[VERSION]_Part_[LETTER].tex` — inline-flatten, single file
- [ ] `CRF_Complete_v[VERSION]_Part_[LETTER].pdf` — compiled, [N]+ หน้า, 0 errors
- [ ] `CRF_Complete_Index_v[VERSION].tex` — updated from previous version
- [ ] `CRF_Complete_Index_v[VERSION].pdf`
- [ ] `CRF_v[VERSION]_macro_patch.tex` — extends previous patch
- [ ] `HANDOFF_NOTE_v[VERSION].md` — filled using this template for next session
- [ ] **[v1.1]** Style Guide version confirmed: `v3.5` active for all new ZC content
- [ ] **[v1.1]** Discovery origin fields verified (present or N/A documented)
- [ ] **[v1.1]** All PM scars tagged with Pattern Type (Section D5)
- [ ] **[v1.1]** Index regeneration trigger assessed (Section N)

ทุก **ZC standalone paper** ต้องส่งครบ (ดู Section M):

- [ ] `CRF_ZCxx_[ShortTitle]_v1.tex` — follows ZC Paper Template v3
- [ ] `CRF_ZCxx_[ShortTitle]_v1.pdf` — compiled, 0 errors
- [ ] `%% Discovery origin:` field present in header
- [ ] Failure Topology Pattern Types present in all PM rows
- [ ] Closing Tone selected (A/B/C) and consistent with paper result type
- [ ] Reframe Marker included if reframe occurred (optional)
- [ ] Pre-Work Audit (PWA-1 through PWA-10) documented
- [ ] R-Layer Research Note present (if ZC ≥ 52)
- [ ] Genealogy Map present (if ZC ≥ 53)
- [ ] Atomic Registry complete (ALL DEF/LEM/THM/COR/FIND/CONJ/GAP/PM)
- [ ] Master Status Table complete (gap-status changes from prior papers included)
- [ ] Canonical ε Reference Table present (if ZC ≥ 65)

---

## SECTION K — Work Queue (กรอกก่อน handoff)

สถานะ: `[0% / N% / Complete]`

### K1. Part Integration Queue

| # | Task | Status | Notes |
|---|---|---|---|
| 1 | Verify all incoming documents complete + Discovery origin fields | `[ ]` | |
| 2 | Create Part structure skeleton | `[ ]` | |
| 3 | Resolve macro conflicts (PWA-6) | `[ ]` | |
| 4 | Embed documents verbatim (dependency order) | `[ ]` | |
| 5 | Build special upgrade sections (if any) | `[ ]` | |
| 6 | Build Cross-Part Connection Map (delta) | `[ ]` | |
| 7 | Update Master Status Table + Pattern Types | `[ ]` | |
| 8 | Compile + verify (3 passes) | `[ ]` | 0 errors required |
| 9 | Update Index (previous version → new version) | `[ ]` | ดู Section N |
| 10 | Generate all deliverables | `[ ]` | |
| 11 | Fill HANDOFF_NOTE for next session | `[ ]` | use this template |

### K2. Cross-Session Validation Queue (v1.1 — new)

| # | Task | Status | Notes |
|---|---|---|---|
| 1 | Run Atomic Registry consistency check | `[ ]` | ดู Section O |
| 2 | Verify gap-status changes propagate to Index | `[ ]` | |
| 3 | Check PWA-10 tautology audit on new identities | `[ ]` | |

---

## SECTION L — Session Notes (v1.1 — structured)

### L1. General notes

```
[free text — สิ่งที่ session ปัจจุบันค้นพบ หรือข้อสังเกตที่ session ถัดไปควรรู้]
```

### L2. Discovery origin events (v1.1 — UPG-20)

บันทึก observations ที่เกิดก่อน proof — ข้อมูลนี้ไม่สามารถ reconstruct ได้ภายหลัง

```
Paper: ZCxx
Discovery: [observation verbatim จาก session notes — ก่อนรู้ว่า proof จะสำเร็จ]
Promoted to PDF Discovery Note block: [Yes / No]
```

### L3. Reframe events (v1.1 — UPG-23)

บันทึกช่วงเวลาที่ proof direction เปลี่ยน

```
Paper: ZCxx
Old framing: [เชื่อว่า X]
New framing: [กลายเป็น Y]
Proof route opened: [...]
Proof route closed: [dead end avoided]
Reframe Marker added to paper: [Yes / No]
```

### L4. PWA violations detected

```
PWA-N triggered in ZCxx: [อธิบาย — เพื่อป้องกัน pattern ซ้ำใน session ถัดไป]
```

---

## SECTION M — ZC Paper Lifecycle Protocol (NEW v1.1)

**สาเหตุที่เพิ่ม:** Protocol v1.0 ครอบคลุมแค่ Part integration แต่ไม่มี standard สำหรับ ZC standalone paper production ซึ่งเป็น upstream source ของทุก Part

### M1. Pre-production checklist (ก่อนเขียน paper)

| # | Check | ทำอย่างไร |
|---|---|---|
| 1 | Scan Complete Edition Index | ดู PWA-5 — หาว่า object ที่ต้องการมีอยู่แล้วไหม |
| 2 | Identify target gap | ระบุ GAP/CONJ ID จาก paper เดิมให้ชัดเจน |
| 3 | List pillars (existing objects to inherit) | scan ZC(N-1), ZC(N-2), Parts A→H |
| 4 | Declare scope exclusions | ระบุสิ่งที่ paper นี้จะ NOT do ก่อนเริ่มเขียน |
| 5 | Write Discovery origin field | เขียน ก่อน proof direction ชัดเจน — ใช้ session notes verbatim |
| 6 | Select Closing Tone | A (closure) / B (bridge) / C (synthesis) |
| 7 | Confirm Style Guide version | v3.5 binding สำหรับ ZC76+ |

### M2. Paper production rules (ระหว่างเขียน)

| Rule | รายละเอียด |
|---|---|
| **Use ZC Paper Template v3** | `CRF_ZC_Paper_Template_v3.tex` เป็น base เสมอ |
| **\input{CRF_ZC_Preamble}** | ใช้ Preamble v3 (หรือใหม่กว่า) เสมอ — ไม่ define macros ซ้ำ |
| **Named proof steps** | proof ที่มี ≥ 3 steps ต้องใช้ `\textbf{Step N (name).}` format |
| **Pattern Type ใน PM rows** | ทุก PM scar ต้องมี pattern type tag ใน description field |
| **No Council content** | ตรวจ Shadow Council Exclusion ก่อน submit |
| **Reframe Marker** | ใส่เฉพาะเมื่อ proof direction เปลี่ยนจริง — ไม่ใส่ routinely |

### M3. Post-production checklist (ก่อน submit เข้า project)

ใช้ร่วมกับ Section J (ZC paper checklist) — ทำ compile check เหล่านี้:

```bash
# ตรวจ overfull (>10pt ต้องแก้):
grep "too wide" filename.log | sort -t'(' -k2 -rn | head -20

# ตรวจ Shadow Council leak:
grep -iE "(Feynman|Dirac\b|Noether|Witten|Council|Phase 0|Phase 1)" \
  filename.tex | grep -v "%" | grep -v "Dirac equation"

# ตรวจ Atomic ID:
grep -oE "(THM|LEM|COR|FIND|GAP|PM|DEF|CONJ|OBS)-[A-Z0-9]+-[0-9]+" \
  filename.tex | sort -u

# ตรวจ Lexicon Lock v4:
grep -E "(ความมั่นคงแบบ|sankhara|asankhara)" filename.tex && echo "VIOLATION"

# ตรวจ sector floor assignment (PWA-7):
grep -E "(\\\\epscan|\\\\epsTLS)" filename.tex | grep -i "bridge" \
  && echo "PWA-7: Check sector floor"

# ตรวจ Discovery origin field:
grep "Discovery origin" filename.tex || echo "MISSING: add discovery origin"

# ตรวจ Pattern Type ใน PM rows:
grep -c "pattern:" filename.tex
```

### M4. Integration-readiness criteria

Paper พร้อม integrate เข้า Complete Edition เมื่อ:

- [ ] PDF compiles clean (0 errors, ≤5pt overfull)
- [ ] Atomic Registry สมบูรณ์
- [ ] All PM scars have Pattern Type
- [ ] Discovery origin field present
- [ ] Closing Tone declared and consistent
- [ ] PWA-1 through PWA-10 documented in Pre-Work Audit
- [ ] Gap-status changes listed clearly for Index update

---

## SECTION N — Index Regeneration Rules (NEW v1.1)

**สาเหตุที่เพิ่ม:** ไม่มี explicit rules ว่า Index ต้อง regenerate เมื่อไหร่ ทำให้ Index อาจ stale

### N1. Mandatory regeneration triggers

Index **ต้อง** regenerate เมื่อ:

| Trigger | Action |
|---|---|
| Part ใหม่ integrate เสร็จ | อัพเดท Index ทันที (ก่อน next session) |
| GAP closed หรือ CONJ promoted | อัพเดท Quick-Access Reference table ใน Index |
| Style Guide version เปลี่ยน | อัพเดท governance note ใน Index header |
| Theorem promoted (Near-Formal → Exact) | อัพเดท relevant ZC-paper abstract ใน Index |
| New PWA protocol codified | อัพเดท PWA Location Map ใน Index |

### N2. Index update procedure

1. เปิด `CRF_Complete_Index_v[PREV].tex`
2. อัพเดท version number ใน header + `\date{}`
3. อัพเดท Volume overview table (เพิ่ม Part row ใหม่)
4. เพิ่ม ZC-paper abstracts ใน section ที่เกี่ยวข้อง
5. อัพเดท Quick-Access Reference: Open Gaps table
6. บันทึก `v[NEW] update:` bullet ใน Abstract
7. Compile 2 passes + verify

### N3. Index staleness detection

ก่อนเริ่ม session ใหม่ ตรวจสอบ:

```
Index version: v[N]
Latest Part: [LETTER] v[VERSION]
Gap: ถ้า Index version < Part version → Index is stale → regenerate ก่อน
```

---

## SECTION O — Cross-Session Validation Protocol (NEW v1.1)

**สาเหตุที่เพิ่ม:** ZC programme ใช้หลาย session/account และ independent outputs ต้องมี cross-validation

### O1. Atomic Registry Consistency Check

ทำเมื่อ integrate Part ใหม่หรือเมื่อสงสัย inconsistency:

**Step 1:** Extract all atomic IDs จาก ZC papers ที่กำลัง integrate:
```bash
grep -ohE "(THM|LEM|COR|FIND|GAP|PM|DEF|CONJ)-ZC[0-9]+-[0-9]+" \
  CRF_ZCxx_*.tex | sort -u > new_ids.txt
```

**Step 2:** Compare กับ Index:
```bash
grep -ohE "(THM|LEM|COR|FIND|GAP|PM|DEF|CONJ)-ZC[0-9]+-[0-9]+" \
  CRF_Complete_Index_v*.tex | sort -u > index_ids.txt
diff new_ids.txt index_ids.txt
```

**Step 3:** ทุก ID ใน new_ids ที่ไม่อยู่ใน index_ids → เพิ่มใน Index

### O2. Gap-status propagation check

| Check | คำถาม |
|---|---|
| Forward | GAP-ZCxx ถูก close ใน ZCyy หรือไม่ → Index ระบุถูกต้อง? |
| Backward | CONJ-ZCxx ที่ promote เป็น THM มี forward-pointer comment ใน source? |
| Scar | PM ทุกตัวมี Pattern Type? |

### O3. Multi-account cross-validation protocol

เมื่อ independent session ผลิต analysis ของ topic เดียวกัน:

1. **Compare atomic IDs** — ทั้งสอง session ควร register ID เดียวกัน (ถ้า scope เดียวกัน)
2. **Compare numerical results** — gap percentages ต้องตรงกัน ±0.001%
3. **Compare gap-status** — ถ้า session A close GAP ที่ session B ยังเปิดอยู่ → investigate
4. **Document discrepancy** → register เป็น `PM-[paper]-CROSS-01` พร้อม Pattern Type: `convention mismatch` หรือ `gauge drift`

### O4. PM-ZC24-K1-01 precedent (canonical example)

เมื่อ account-3 error เกิด (confusion TLS D₀ vs canonical D₀):
- Document ทันทีใน PM registry พร้อม Pattern Type: `convention mismatch`
- เพิ่ม forward-pointer ใน source paper
- Update canonical ε Reference Table ถ้าจำเป็น

---

## SECTION P — Style Guide Compatibility Matrix (NEW v1.1)

ตารางนี้ช่วย identify ว่า ZC paper เขียนภายใต้ Style Guide version ไหน และ feature ไหน binding

| ZC range | Style Guide | Mandatory features |
|---|---|---|
| ZC1–ZC23 | Pre-v3.0 | ไม่มี standard box types |
| ZC24–ZC44 | v3.0–v3.2 | 4 core boxes, longtable |
| ZC45–ZC51 | v3.3 | + layerbox, genealogybox, Lexicon Lock v4 |
| ZC52–ZC54 | v3.3 | + R-Layer Research Note mandatory |
| ZC55–ZC63 | v3.3 | + Genealogy Map mandatory |
| ZC64–ZC71 | v3.4 | + giftbox, nobelbox, predbox, fsbox, PWA-7..9 |
| ZC72–ZC75 | v3.4 | + PWA-10 (tautology audit) |
| **ZC76+** | **v3.5** | + Discovery Memory Layer, Failure Topology Pattern Types, Closing Tone A/B/C, Reframe Marker |

**Integration rule:** เมื่อ integrate ZC paper เข้า Complete Edition ไม่ต้อง upgrade style retroactively — ใช้ Style Guide version ที่ paper ถูกผลิต (Source document ต้นฉบับ preserved verbatim per CUIP No-Loss)

---

## APPENDIX — Governance Lock Summary (Quick Reference)

| Rule | Current version | Key constraint |
|---|---|---|
| CUIP | v1.1 | No silent deletion |
| Style Guide | **v3.5** | 10 boxes, 4 UPGs |
| Gauge Fix | v1.0 | d_s=3, n_m=5 exact |
| Lexicon Lock | v4 | S_dep / S_ind canonical Thai terms |
| Upgrade Protocol | **v1.1** | This document |
| ZC Paper Template | v3 | `CRF_ZC_Paper_Template_v3.tex` |
| ZC Preamble | v3 | `CRF_ZC_Preamble_v3.tex` |
| Failure Stance | — | PM scars preserved, never deleted |
| Shadow Council Exclusion | v3.2.1 | Council content ห้ามอยู่ใน formal `.tex` |
| PWA chain | PWA-1..10 | ดู Section H |

---

*Protocol version: v1.1 (May 2026)*
*Supersedes: CRF_Complete_Edition_Upgrade_Protocol_v1.0*
*Derived from: v1.0 + Style Guide v3.5 UPG-20..23 + ZC72-ZC75 precedents*
*Governance: CUIP v1.1 · CRF Style Guide v3.5*
*Shadow Council Meta-Phase Ω session: May 2026*
