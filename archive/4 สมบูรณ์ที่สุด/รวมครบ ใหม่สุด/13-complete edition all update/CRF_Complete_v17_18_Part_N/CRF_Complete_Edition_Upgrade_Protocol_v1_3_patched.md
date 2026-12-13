# CRF Complete Edition — Upgrade Protocol v1.3

**Purpose:** มาตรฐานสำหรับการ integrate Part ใหม่เข้า CRF Complete Edition และจัดการ ZC paper lifecycle ทั้งระบบ
**Governance:** Style Guide v3.7 · Gauge Fix Rule v1.0 (embedded) · CRF No-Loss Safeguards (embedded)
**Scope:** ใช้กับทุก Part upgrade (Part I v17.12+) และ ZC standalone paper production (ZC76+)
**Supersedes:** Upgrade Protocol v1.2 · CUIP v1.1 · CRF No-Loss Extension Blocks v1.0 · CRF Gauge Fix Rule v1.0

---

## CHANGE LOG v1.2 → v1.3

**Root motivation (June 2026):** Part K integration surfaced three live
conflicts between this Protocol/Integration Script and the actual Parts
A–K on disk, plus a Council finding that the corpus has no Communication
Layer for outsiders. v1.3 resolves the conflicts at source (PWA-DOWNSTREAM:
fix the origin, not the symptom) and adds the Communication Layer governance.

| # | Section | การเปลี่ยนแปลง | เหตุผล |
|---|---|---|---|
| D1 | Section V (NEW) | **Preamble Resolution** — inline superset preamble is canonical for Parts; Preamble v3 is the macro/box SOURCE that the inline preamble must superset | Preamble v3 ขาด 5 boxes (conmapbox, inheritbox, correctionbox, contentsbox, volumebox) ที่ Connection Map ต้องใช้ → integrate ตาม v1.2 ตรงๆ จะ compile fail |
| D2 | Section I | **Overfull exception** สำหรับ verbatim embedded content (No-Loss ห้ามแก้ prose/math ของ source) | Section I (>10pt MUST fix) ขัดกับ Section Q (No-Loss) เมื่อ overfull เกิดใน verbatim ZC content |
| D3 | Section H + Appendix | **PWA-11 (Macro Complete-Scan)** + **PWA-12 (Downstream/upstream)** added | A1 fixed-list macro scan พลาด 5 macros (เจอตอน compile); PWA-DOWNSTREAM codified |
| D4 | Section U (NEW) | **Outsider Communication Layer** — On-Ramp, connective prose, Map-Not-Reality, Front Matter requirement | Council finding: corpus ~79% box content, no outsider entry point |
| D5 | Section F, M2, S | Repoint Preamble references to Section V | Align with D1 |
| D6 | Header | Governance bumped to Style Guide v3.7 (v3.6 base + UPG-30/31) | Sync |

**Active governance stack (v1.3):**
```
CRF_ZC_Preamble_v3.tex                            ← macro/box SOURCE (see §V)
CRF_Style_Guide_v3_6.md                            ← format + prose layer rules
CRF_Complete_Edition_Upgrade_Protocol_v1_3.md      ← THIS FILE
CRF_Integration_Execution_Script_v1_2.md           ← step-by-step executor
CRF_Edition_FrontMatter_v1.tex                     ← Tier-0 door (NEW, §U/§V)
```

---

## CHANGE LOG v1.1 → v1.2

| # | Section | การเปลี่ยนแปลง | เหตุผล |
|---|---|---|---|
| C1 | Header | Retire 3 governance documents | Consolidation |
| C2 | Section Q (NEW) | No-Loss Safeguards — absorbs CUIP v1.1 unique content | Reduce document count |
| C3 | Section R (NEW) | Embedded Gauge Fix Rule — replaces standalone doc | Reduce context overhead |
| C4 | Section S (NEW) | Quick-Start Reference — minimal load for new sessions | Practical efficiency |
| C5 | All sections | Remove references to retired documents | Cleanup |
| C6 | Section H | PWA-10 already present — confirmed carried forward | No change |
| C7 | Section M | Align ZC paper checklist with Style Guide v3.5 | Sync |

**Retired documents (archived, not deleted):**
- `CRF_No-Loss_Extension_Blocks_v1.0.md` → archived reference
- `CRF_Unified_Integration_Protocol_CUIP_v1.1.md` → archived reference
- `CRF_Gauge_Fix_Rule_v1.0.md` → archived reference

**Active governance stack (v1.2):**
```
CRF_ZC_Preamble_v3.tex              ← macros, boxes, colors
CRF_Style_Guide_v3_6.md             ← format + prose layer rules
CRF_Complete_Edition_Upgrade_Protocol_v1_2.md   ← THIS FILE
```

---

## SECTION S — Quick-Start Reference (NEW v1.2)

**อ่านส่วนนี้ก่อนเสมอเมื่อเริ่ม session ใหม่**

### S1. ฉันกำลังทำอะไร?

| งาน | Documents ที่ต้องโหลด | Section ที่ใช้ |
|---|---|---|
| เขียน ZC paper ใหม่ | Style Guide v3.7 + Preamble v3.1 | M (lifecycle) + S2 |
| Integrate Part ใหม่ | Protocol v1.2 (this file) | A–N + Q |
| Session กลาง paper | Style Guide v3.7 + Preamble v3.1 | S2 + M3 |
| แก้ No-Loss violation | Protocol v1.2 Section Q | Q1–Q5 |
| ตรวจ gauge declaration | Protocol v1.2 Section R | R1–R3 |

### S2. ZC Paper — Minimum Checklist (5 items)

ก่อนส่ง ZC paper ทุกชิ้น ตรวจ 5 ข้อนี้:

```
[ ] 1. %% Discovery origin: field อยู่ใน header comment
[ ] 2. Atomic Registry สมบูรณ์ (ทุก DEF/LEM/THM/COR/FIND/CONJ/GAP/PM)
[ ] 3. ทุก PM scar มี Pattern Type tag
[ ] 4. Closing Tone เลือกแล้ว (A/B/C)
[ ] 5. Gauge declaration ใน header: % Gauge: T-canonical (d_s=3, n_m=5)
```

### S3. Part Integration — Minimum Checklist (5 items)

```
[ ] 1. Baseline metrics บันทึกแล้ว (chars, lines, sections)
[ ] 2. Macro conflicts resolved (PWA-6)
[ ] 3. All incoming papers have Discovery origin fields
[ ] 4. Reconstruction Test passed (Section Q4)
[ ] 5. Index updated (Section N)
```

### S4. Canonical constants (T-canonical, always exact)

| Symbol | Value | Source |
|---|---|---|
| $d_s$ | 3 (exact) | Key Identity |
| $n_m$ | 5 (exact) | Key Identity |
| $n = 2^{d_s}$ | 8 (exact) | Key Identity |
| $\|\mathbb{Z}_{15}\|$ | 15 (exact) | $n \cdot n_m$ |
| $K^*$ | $1-e^{-1/8} = 0.117503$ | Axiom 10 |
| $\varepsilon_{\rm can}$ | 0.007550 | TLS spectral floor |
| $\varepsilon_{\rm univ}$ | 0.007599 (exact post-ZC69) | Bridge floor |
| $\mathcal{G}$ | $\ln 2/D_0 \approx 0.7374$ | Part B |
| $\Gamma_{\rm CRF}$ | 0.013664 | ZC28-v3 |
| $\cos^2\theta_W$ | $\ln 8/\ln 15 \approx 0.7679$ | ZC20 |
| $\sin^2\theta_W$ | $\ln 7/\ln 15 \approx 0.2321$ | ZC20 |

---

## SECTION A — Upgrade Identity (กรอกทุกครั้ง)

| Field | Value |
|---|---|
| **New Part Letter** | `[e.g. I]` |
| **New Version** | `[e.g. v17.12]` |
| **Previous Part** | `[e.g. Part H v17.11]` |
| **New Part file** | `CRF_Complete_v[VERSION]_Part_[LETTER].tex` |
| **Part number range** | `[e.g. Parts XLIII–XLVII]` |
| **Part counter offset** | `\setcounter{part}{[N]}` |
| **Style Guide version active** | `v3.7` |
| **Reason for new session** | `[e.g. context limit, new cluster]` |
| **Decisions already locked** | ดู Section B |

---

## SECTION B — Locked Decisions (อย่า re-debate)

| # | คำถาม | คำตอบ | หมายเหตุ |
|---|---|---|---|
| Q1 | โครงสร้าง Part ใหม่ | `[ระบุ]` | |
| Q2 | Structural pattern | `[ระบุ reference]` | |
| Q3 | Special upgrade pattern | `[ระบุ]` | |
| Q4 | ปัญหาที่แก้แล้ว | `[ระบุ]` | |
| Q5 | Closing Tone (v3.5) | `[A / B / C]` | |

---

## SECTION C — Incoming Documents

### C1. Current state of /mnt/project/

| Part | Version | Lines | Pages | Status |
|---|---|---|---|---|
| Part A | `[v]` | `[N]` | `[N]` | stable |
| Part B | `[v]` | `[N]` | `[N]` | stable |
| Part C | `[v]` | `[N]` | `[N]` | stable |
| Part D | `[v]` | `[N]` | `[N]` | stable |
| Part E | `[v]` | `[N]` | `[N]` | stable |
| Part F | `[v]` | `[N]` | `[N]` | stable |
| Part G | `[v]` | `[N]` | `[N]` | stable |
| Part H | `[v]` | `[N]` | `[N]` | stable |
| Index  | `[v]` | `[N]` | `[N]` | current |

### C2. New documents to integrate

| ไฟล์ | Lines | ประเภท | กลุ่ม | Discovery origin? | No-Loss check? |
|---|---|---|---|---|---|
| `[filename.tex]` | `[N]` | `[Physics/Mind/...]` | `[Part XX]` | `[Y/N]` | `[Y/N]` |

---

## SECTION D — Pre-Work Audit

### D1. Cross-document dependency network

```
[doc_A] ← [doc_B] ([N] refs)
[doc_A] ← [doc_C] ([N] refs)
```

**Integration order (dependency-safe):**
`[doc_1] → [doc_2] → [doc_3]`

### D2. Macro conflicts

| Macro | Source A | Source B | Resolution | Method |
|---|---|---|---|---|
| `\[macro]` | `[form A]` | `[form B]` | `[canonical]` | `\providecommand` |

### D3. Key gap closures and status changes

| Item | Status เดิม | Status ใหม่ | Closed by | Discovery origin |
|---|---|---|---|---|
| `GAP-[ID]` | Open | CLOSED | `[doc]` | `[session note / N/A]` |

### D4. Phase Misalignments (with Pattern Type)

| PM ID | ที่มา | Scope | Pattern Type |
|---|---|---|---|
| `PM-[ID]` | `[อธิบาย]` | `[Part X ↔ Part Y]` | `[convention mismatch / scope creep / tautology test / sector assignment / gauge drift / probe malformed / approximation misclassified]` |

---

## SECTION E — Part Structure

```
Part [LETTER] (v[VERSION])
├── Part [Roman]: [Cluster name]
├── Part [Roman]: [Cluster name]
├── Part [Roman]: [Special upgrade — if any]
└── Part [Roman]: Cross-Part Connection Map v[VERSION]
```

**Closing Tone (Section 29 of Style Guide v3.5):**
- Tone A (Triumphant): ≥3 major gaps closed
- Tone B (Contemplative): bridge paper, major question open
- Tone C (Austere): pure synthesis, equation only

---

## SECTION F — Embedding Strategy

1. **Strip preamble** — ลบ `\documentclass...\begin{document}` ของ source
2. **Strip `\maketitle`**
3. **Demote sections:** `\section` → `\subsection` → `\subsubsection` → `\paragraph`
4. **Inline-flatten** — ไม่ใช้ `\input{body.tex}`
5. **Preamble** — ใช้ inline superset preamble (Section V); macro patch แยกเป็น `CRF_v[VERSION]_macro_patch.tex` (`\input` หลัง preamble)
6. **Cross-Part Connection Map** — Part สุดท้ายเสมอ (ใช้ 5 Edition-only boxes; ดู Section V)
7. **Reader's On-Ramp** — ต้น Part หลัง TOC (Section U2, บังคับ)
8. **Discovery Memory Layer** — header comment fields ไม่ appear ใน PDF

---

## SECTION G — Special Upgrade Sections

### G1. 5-component upgrade pattern

| Component | รายละเอียด |
|---|---|
| 1. Promotion Path Diagram | Lineage v1 → claims → UPGRADE |
| 2. Atomic Registry Marker | `[OBJECT] RETIRED-AS-STATED` + new marker |
| 3. Master Status Table Before→After | สถานะก่อน/หลัง |
| 4. Dependency Map | Part เดิม → upgrade → Part ใหม่ |
| 5. PM-[ID] box + Pattern Type | Scar tissue preserved |

### G2. Forward-pointer rule (บังคับ)

ที่ต้นทาง (Part/Section เดิม) เพิ่ม:

```latex
%% UPGRADED IN: CRF_Complete_v[VERSION]_Part_[LETTER].tex
%% PM ID: PM-[ID]
%% Pattern Type: [type]
%% New status: [RETIRED-AS-STATED / SUPERSEDED / EXTENDED]
```

---

## SECTION H — Governance Locks

- **Style Guide v3.7** (v3.6 base + UPG-30/31) — 13 box types; UPG-20..23 (ZC76+); UPG-24..28 prose layer (Section U); UPG-30 Bridge-Prose floor / WHY-test; UPG-31 box header-contrast
- **Gauge: T-canonical** — $d_s=3$ exact, $n_m=5$ exact ตลอด (Section R)
- **Lexicon Lock v4** — เสถียรภาพไม่อิสระ ($S_{\rm dep}$) | เสถียรภาพอิสระ ($S_{\rm ind}$)
- **Single Volume** — Physics + Mind ⊗ Barami ในเล่มเดียว (one-way dependency)
- **Failure Stance** — PM scars preserved + Pattern Type tag เสมอ
- **Shadow Council Exclusion** — ห้าม Council content ใน formal `.tex`
- **PWA-10** — Tautology audit ก่อน probe identities ที่เกี่ยวกับ $\Gamma_{\rm vac}$
- **No-Loss** — ห้าม silent deletion; Reconstruction Test ทุก integration (Section Q)

**PWA Location Map:**

| PWA | Source | Check |
|---|---|---|
| PWA-1 | ZC32 | Scan ZC(N-2), ZC(N-1) ก่อนสร้าง object ใหม่ |
| PWA-2 | ZC33 | Scan Parts A→H สำหรับ foundational machinery |
| PWA-3 | ZC35 | Cross-reference PM registry ของ parent paper |
| PWA-4 | ZC36 | Cluster scan เมื่อ Council flags identity |
| PWA-5 | — | อ่าน Index ก่อนเสมอ |
| PWA-6 | ZC48 | Macro convention cross-check ก่อน embed |
| PWA-7 | ZC66 | Sector-floor audit ก่อน bridge formula |
| PWA-8 | ZC68 | Layer: spectral (ε_TLS=0.007550) vs bridge (ε_univ=0.007599) |
| PWA-9 | ZC69 | Spectral convention: adjacency-based vs normalized |
| PWA-10 | ZC72 | Tautology audit ก่อน probe $\Gamma_{\rm vac}$ identities |
| PWA-11 | Part K | **Macro Complete-Scan**: ก่อน embed ต้อง diff *ทุก* `\providecommand` ใน source กับ chain+patch ด้วย full set-diff (`comm`/sorted-diff) — ห้ามใช้ fixed checklist. Fixed-list scan พลาด 5 macros ใน Part K (เจอตอน compile) |
| PWA-12 | Part K | **Downstream/Upstream** (PWA-DOWNSTREAM): เมื่อค่า/ปัญหาปรากฏ downstream อย่า patch ที่ symptom layer — สืบหา origin layer ก่อนเสมอ. ถาม "ค่านี้ควรอยู่ layer ไหน?" ก่อนแก้ |

---

## SECTION I — Compile Environment

| Setting | Value |
|---|---|
| **Engine** | `xelatex` |
| **Passes** | 3 |
| **Overfull threshold** | ≤5pt OK; >10pt MUST fix — **EXCEPTION below** |
| **Blank page check** | Mandatory |

### I-EXCEPTION (v1.3) — Verbatim embedded content

The ">10pt MUST fix" rule applies to **wrapper/Part-level content Claude
authors** (intros, Connection Map, On-Ramp, tables Claude builds). It does
**NOT** override No-Loss (Section Q) for **verbatim embedded ZC content**.

| Overfull is in… | Action |
|---|---|
| Wrapper prose / Part tables (Claude-authored) | Fix (rewrap, adjust column) |
| Verbatim ZC **layout param** (e.g. a `tabular` column width) | Fix allowed — column width is layout, not content; preserves No-Loss |
| Verbatim ZC **prose or math** (the author's words/equation) | **Do NOT rewrite.** Leave the overfull. Log it as accepted. |

**Rule:** Never reword or re-typeset a source author's prose or equation
to chase an overfull. If a verbatim display equation overflows by ≤~12pt,
it is accepted and noted in the delivery report ("N overfull in verbatim
ZC content, max Xpt, not modified per No-Loss"). Part K precedent: 9.5pt
in a verbatim ZC86 display equation, accepted.

---

## SECTION J — Deliverables Checklist

**Part upgrade — ส่งครบ:**

- [ ] `CRF_Complete_v[VERSION]_Part_[LETTER].tex`
- [ ] `CRF_Complete_v[VERSION]_Part_[LETTER].pdf` (0 errors)
- [ ] `CRF_Complete_Index_v[VERSION].tex` + `.pdf`
- [ ] `CRF_v[VERSION]_macro_patch.tex`
- [ ] `HANDOFF_NOTE_v[VERSION].md`
- [ ] Style Guide v3.7 active confirmed (per Governance Manifest)
- [ ] Discovery origin fields verified
- [ ] PM Pattern Types present (Section D4)
- [ ] No-Loss Reconstruction Test passed (Section Q4)
- [ ] Index regeneration assessed (Section N)

**ZC standalone paper — ส่งครบ:**

- [ ] `CRF_ZCxx_[ShortTitle]_v1.tex`
- [ ] `CRF_ZCxx_[ShortTitle]_v1.pdf` (0 errors)
- [ ] `%% Discovery origin:` field present
- [ ] `%% Gauge: T-canonical (d_s=3, n_m=5)` present
- [ ] All PM Pattern Types present
- [ ] Closing Tone declared (A/B/C)
- [ ] Reframe Marker (if reframe occurred)
- [ ] PWA-1..12 documented
- [ ] R-Layer Research Note (ZC≥52)
- [ ] Genealogy Map (ZC≥53)
- [ ] Atomic Registry complete
- [ ] Master Status Table complete
- [ ] Canonical ε Reference Table (ZC≥65)
- [ ] No-Loss check: Reconstruction Test YES (Section Q4)

---

## SECTION K — Work Queue

### K1. Part Integration Queue

| # | Task | Status |
|---|---|---|
| 1 | Verify incoming documents + Discovery origin fields | `[ ]` |
| 2 | Record baseline metrics (Section Q1) | `[ ]` |
| 3 | Create Part structure skeleton | `[ ]` |
| 4 | Resolve macro conflicts (PWA-6) | `[ ]` |
| 5 | Embed documents verbatim (dependency order) | `[ ]` |
| 6 | Build special upgrade sections (if any) | `[ ]` |
| 7 | Build Cross-Part Connection Map (delta) | `[ ]` |
| 8 | Update Master Status Table + Pattern Types | `[ ]` |
| 9 | Run Reconstruction Test (Section Q4) | `[ ]` |
| 10 | Compile + verify (3 passes, 0 errors) | `[ ]` |
| 11 | Update Index (Section N) | `[ ]` |
| 12 | Generate all deliverables | `[ ]` |
| 13 | Fill HANDOFF_NOTE for next session | `[ ]` |

### K2. Cross-Session Validation Queue

| # | Task | Status |
|---|---|---|
| 1 | Atomic Registry consistency check (Section O) | `[ ]` |
| 2 | Gap-status changes propagate to Index | `[ ]` |
| 3 | PWA-10 tautology audit on new identities | `[ ]` |

---

## SECTION L — Session Notes

### L1. General notes
```
[free text]
```

### L2. Discovery origin events
```
Paper: ZCxx
Discovery: [observation verbatim from session notes — before proof was known]
Promoted to PDF Discovery Note: [Yes / No]
```

### L3. Reframe events
```
Paper: ZCxx
Old framing: [believed X]
New framing: [became Y]
Proof route opened: [...]
Proof route closed: [dead end avoided]
Reframe Marker added: [Yes / No]
```

### L4. PWA violations detected
```
PWA-N triggered in ZCxx: [description — to prevent recurrence]
```

---

## SECTION M — ZC Paper Lifecycle Protocol

### M1. Pre-production checklist

| # | Check | วิธี |
|---|---|---|
| 1 | Scan Complete Edition Index | PWA-5 |
| 2 | Identify target gap | GAP/CONJ ID จาก paper เดิม |
| 3 | List pillars | Scan ZC(N-1), ZC(N-2), Parts A→H |
| 4 | Declare scope exclusions | ระบุสิ่งที่ paper จะ NOT do |
| 5 | Write Discovery origin field | ก่อน proof direction ชัดเจน |
| 6 | Select Closing Tone | A / B / C |
| 7 | Confirm gauge | T-canonical (Section R) |

### M2. Production rules

| Rule | รายละเอียด |
|---|---|
| Use ZC Paper Template v3 | `CRF_ZC_Paper_Template_v3.tex` เป็น base |
| `\input{CRF_ZC_Preamble}` | ใช้ Preamble v3 — ห้าม define macros ซ้ำ |
| Named proof steps | ≥3 steps ต้องใช้ `\textbf{Step N (name).}` |
| Pattern Type ใน PM rows | ทุก PM ต้องมี pattern type ใน description |
| No Council content | Shadow Council Exclusion บังคับ |
| Reframe Marker | ใส่เฉพาะเมื่อ proof direction เปลี่ยนจริง |

### M3. Post-production compile checks

```bash
# Overfull (>10pt ต้องแก้):
grep "too wide" filename.log | sort -t'(' -k2 -rn | head -20

# Shadow Council leak:
grep -iE "(Feynman|Noether|Witten|Council|Phase 0|Phase 1)" \
  filename.tex | grep -v "%" | grep -v "Noether theorem"

# Atomic ID list:
grep -oE "(THM|LEM|COR|FIND|GAP|PM|DEF|CONJ|OBS)-[A-Z0-9]+-[0-9]+" \
  filename.tex | sort -u

# Lexicon Lock v4:
grep -E "(ความมั่นคงแบบ|sankhara|asankhara)" filename.tex && echo "VIOLATION"

# Discovery origin:
grep "Discovery origin" filename.tex || echo "MISSING"

# Gauge declaration:
grep "Gauge: T-canonical" filename.tex || echo "MISSING GAUGE"

# No-Loss Reconstruction Test:
grep "Reconstruction Test" filename.tex || echo "MISSING — see Section Q4"

# Sector floor (PWA-7):
grep -E "(\\\\epscan|\\\\epsTLS)" filename.tex | grep -i "bridge" \
  && echo "PWA-7: Check sector floor"

# Pattern Types in PM rows:
grep "PM-" filename.tex | grep -v "pattern:" | grep -v "%" \
  && echo "Check Pattern Type tags"
```

### M4. Integration-readiness criteria

- [ ] PDF clean (0 errors, ≤5pt overfull)
- [ ] Atomic Registry complete
- [ ] All PM scars have Pattern Type
- [ ] Discovery origin field present
- [ ] Gauge declaration present
- [ ] Closing Tone declared and consistent
- [ ] PWA-1..12 documented
- [ ] No-Loss Reconstruction Test: YES (Section Q4)
- [ ] Gap-status changes listed for Index

---

## SECTION N — Index Regeneration Rules

### N1. Mandatory triggers

| Trigger | Action |
|---|---|
| Part ใหม่ integrate เสร็จ | Regenerate ทันที |
| GAP closed หรือ CONJ promoted | Update Quick-Access Reference |
| Style Guide version เปลี่ยน | Update governance note |
| Theorem promoted (Near-Formal→Exact) | Update ZC abstract |
| New PWA codified | Update PWA Location Map |

### N2. Staleness detection

```
Index version: v[N]
Latest Part: [LETTER] v[VERSION]
ถ้า Index version < Part version → Index stale → regenerate ก่อน
```

---

## SECTION O — Cross-Session Validation

### O1. Atomic Registry consistency check

```bash
# Extract IDs from new ZC papers:
grep -ohE "(THM|LEM|COR|FIND|GAP|PM|DEF|CONJ)-ZC[0-9]+-[0-9]+" \
  CRF_ZCxx_*.tex | sort -u > new_ids.txt

# Compare with Index:
grep -ohE "(THM|LEM|COR|FIND|GAP|PM|DEF|CONJ)-ZC[0-9]+-[0-9]+" \
  CRF_Complete_Index_v*.tex | sort -u > index_ids.txt

diff new_ids.txt index_ids.txt
```

IDs ใน new_ids ที่ไม่อยู่ใน index_ids → เพิ่มใน Index

### O2. Gap-status propagation check

| Check | คำถาม |
|---|---|
| Forward | GAP-ZCxx ถูก close ใน ZCyy → Index ถูกต้อง? |
| Backward | CONJ-ZCxx promote เป็น THM → source มี forward-pointer? |
| Scar | ทุก PM มี Pattern Type? |

### O3. Multi-account cross-validation

เมื่อ sessions ต่างกัน produce analysis ของ topic เดียวกัน:

1. Compare atomic IDs (scope เดียวกัน → ID เดียวกัน)
2. Compare numerical gaps (±0.001%)
3. Compare gap-status
4. Discrepancy → `PM-[paper]-CROSS-01` (Pattern Type: `convention mismatch` หรือ `gauge drift`)

---

## SECTION P — Style Guide Compatibility Matrix

| ZC range | Style Guide | Features binding |
|---|---|---|
| ZC1–ZC44 | Pre-v3.3 | Legacy (no standard boxes) |
| ZC45–ZC51 | v3.3 | + layerbox, genealogybox, Lexicon Lock v4 |
| ZC52–ZC54 | v3.3 | + R-Layer Note mandatory |
| ZC55–ZC63 | v3.3 | + Genealogy Map mandatory |
| ZC64–ZC71 | v3.4 | + giftbox, nobelbox, predbox, fsbox, PWA-7..9 |
| ZC72–ZC75 | v3.4 | + PWA-10 |
| **ZC76+** | **v3.5** | + Discovery Memory, Failure Topology Pattern Types, Closing Tone A/B/C, Reframe Marker |
| **ZC83+ / Part K+** | **v3.6** | + Audience tiers, Reader's On-Ramp, WHY-prose test, \physmeaning (opt), Map-Not-Reality (Section U) |
| **ZC88+ / Part L+** | **v3.7** | v3.6 base + UPG-30 (Bridge-Prose floor / WHY-test) + UPG-31 (box header-contrast; giftbox gold-on-gold fix) |

Integration rule: ไม่ต้อง retroactively upgrade — source verbatim preserved (No-Loss Section Q)

---

## SECTION Q — No-Loss Safeguards (NEW v1.2)

**Absorbed from:** CRF No-Loss Extension Blocks v1.0 + CUIP v1.1 Steps 0, 7, 9

### Q1. Baseline Metrics (from CUIP Step 0)

ก่อน integration ทุกครั้ง บันทึก baseline:

```
Document: [filename]
Chars:     [N]
Lines:     [N]
Sections:  [N]
Boxes:     [N]
Tables:    [N]
Equations: [N]
PDF pages: [N]
```

**Rule:** Output metrics ต้อง ≥ baseline ทุกตัว

### Q2. Atomic Unit Declaration

Content ทั้งหมดต้อง decompose เป็น atomic units:

| Type | Prefix | Rule |
|---|---|---|
| Definitions | DEF-XX | ห้าม merge กับ concepts อื่น |
| Equations | EQ-XX | ห้าม simplify โดยไม่ proof equivalence |
| Claims | CLM-XX | ต้อง independently referenceable |
| Assumptions | ASM-XX | ต้อง declare dependencies ชัดเจน |
| Constraints | CNS-XX | ห้าม implicit dependency |

### Q3. Dual Representation (from No-Loss Blocks)

เมื่อ versions ขัดแย้งกัน ห้าม overwrite — ใช้ dual representation:

```latex
%% DUAL REPRESENTATION
%% Version A (source: [paper/section]):
%%   [content A]
%%
%% Version B (source: [paper/section]):
%%   [content B]
%%
%% Usage condition:
%%   Use A when: [condition]
%%   Use B when: [condition]
```

### Q4. Reconstruction Test (from CUIP Step 7 + No-Loss Blocks)

หลัง integration ทุกครั้ง ตอบ YES/NO:

```
RECONSTRUCTION TEST

Can the original section be reconstructed from the integrated document?

Answer: YES / NO

If NO — missing elements:
  - [list]

Comments:
  - [notes on transformation applied]
```

**Rule:** ถ้า NO → integration FAIL → ต้อง fix ก่อน proceed

### Q5. Master Loss Audit (from No-Loss Blocks)

```
MASTER LOSS AUDIT

Fully Preserved:
  - [list of sections/objects]

Transformed:
  - [what changed and how]

Split Into:
  - [if split occurred]

Removed:
  - [must justify — or state "None (verified)"]

Potential Risk:
  - [what could be lost in future edits]
```

**Rule:** ถ้าไม่มีอะไรถูก remove → เขียน "None (verified)" อย่างชัดเจน

### Q6. Anti-Drift Rules (from No-Loss Blocks)

ห้ามทำสิ่งต่อไปนี้โดยไม่ flag:

- Merge concepts ที่ไม่ได้ proved equivalent
- Rewrite equations freely
- เปลี่ยน symbolic relationships
- เปลี่ยน asymptotic behavior
- เปลี่ยน parameter coupling

Violation ต้อง flag ด้วย:
```latex
%% [CRITICAL CHANGE FLAG]
%% Changed: [what]
%% Why: [reason]
%% Impact: [downstream effects]
```

### Q7. CRF Integrity Lock (from No-Loss Blocks)

Objects ต่อไปนี้ห้าม alter โดยไม่ explicit flag:

- $d_s$ definition
- Scaling laws
- Phase structure
- Invariants
- Normalization conditions

---

## SECTION R — Embedded Gauge Fix Rule (NEW v1.2)

**Absorbed from:** CRF Gauge Fix Rule v1.0
**Summary:** T-canonical is the canonical gauge for all CRF v17+ work.

### R1. The Two Gauges

**T-gauge (T-canonical — default):**
- $d_s := 3$ exactly
- All derivations use $d_s=3$ as fixed integer
- Gaps reported between two T-gauge quantities
- Appropriate for: first-principles derivations, algebraic identities, symmetry arguments

**E-gauge (Empirical — explicit tag required):**
- $d_s := 3 + \epsilon_N$ where $\epsilon_N$ is finite-$N$ correction
- V20.3 reference ($N=500$): $\epsilon_{500} = 0.031 \pm 0.076$
- Appropriate for: simulation comparison, finite-$N$ predictions

### R2. Mandatory Declaration

Every paper header must include:
```latex
% Gauge: T-canonical (d_s = 3 exact, n_m = 5 exact).
% Finite-N corrections tagged [E-gauge] where applicable.
```

If crossing gauges within a section:
```latex
\begin{formalbox}[title={Gauge declaration}]
This section derives in T-gauge ($d_s = 3$) and verifies in
E-gauge ($d_s = 3.031$, $N=500$, V20.3).
\end{formalbox}
```

### R3. Identity Classification (4 types)

| Type | Description | Example |
|---|---|---|
| GI (Gauge-Invariant) | Same gap in both gauges | $D_0 = 1-n\varepsilon_0$ |
| T-home | Tightest in T-gauge | $\beta = d_s\mathcal{G}$ (T: 0.0006%, E: 1.08%) |
| E-home | Tightest in E-gauge | K7' formula (E: 0.013%, T: 0.038%) |
| CG (Cross-Gauge) | Comparable in both | shot-noise formula |

### R4. Failure Modes (gauge-specific)

**Failure 7 — Silent Gauge Drift:**
Derivation switches gauge mid-chain without declaration.
Fix: Re-tag as T-home or E-home; add explicit declaration.

**Failure 8 — Gauge-Conflated Verification:**
Identity confirmed in one gauge, conclusion generalised to the other.
Fix: Tag verifications with gauge. "Confirmed in T-gauge (algebraic)" ≠ "Confirmed in E-gauge ($N=500$, gap $X\%$)".

Pattern Type for both: `gauge drift`

---

## SECTION U — Outsider Communication Layer (NEW v1.3)

**Governing companion:** Style Guide v3.7 Section 31 (Audience & Prose Layer).
**Root finding (June 2026, Part K review):** the corpus is ~79% box/table/
abstract content; the prose outside the boxes is expert-to-expert and
assumes the reader is already inside CRF. There is no door for an outsider,
no "so what", no master notation key, no map-not-reality stance in the
Edition. The boxes answer WHAT; nothing reliably answers WHY / SO WHAT for
a newcomer. Section U makes the Communication Layer a governed deliverable.

### U1. Audience tier declaration (UPG-24)

Every Part and ZC paper header comment must declare:
```
%% Primary audience tier: [0 Outsider / 1 Practitioner / 2 Auditor]
%% On-ramp for tier below: [yes / n.a.]
```
Defaults: Part → Tier 1 (+on-ramp to Tier 0); ZC paper → Tier 1 (on-ramp
optional); Front Matter → Tier 0; Index → Tier 1+2.

### U2. Reader's On-Ramp (UPG-25) — MANDATORY for Parts

Each Complete-Edition Part opens with a plain-language On-Ramp
(`keybox`, "If you are just arriving"), placed after
`\tableofcontents \newpage`, before the first `\part{cluster}`. It must
do four things (Style Guide 31.2): (a) one sentence on what CRF is;
(b) what THIS Part adds; (c) 3–6 glossed terms + pointer to Master
Notation Key; (d) one map-not-reality sentence. **No atomic IDs, no
unglossed symbols, ≤12 lines.**

Standalone ZC papers: On-Ramp OPTIONAL (one paragraph in Background).

### U3. Connective prose — the "WHY" test (UPG-26)

For the main derivation arc, prose between boxes must pass the test
(Style Guide 31.3): strip every ID and symbol — if only "X done, then Y
done" remains, it FAILED (it narrated the boxes). Rewrite to state why it
was open / why surprising / what it enables. Target ≥1 stakes-bearing
sentence per box in the main arc. Narration of sequence is allowed only
as a second sentence, never alone.

### U4. Physical-meaning line (UPG-27) — OPTIONAL

A THM/FIND box MAY carry one final `\physmeaning{...}` line (plain
language, one line, no new symbols, never load-bearing, never inside a
proof). Define once in the macro patch (see Integration Script v1.2):
```latex
\providecommand{\physmeaning}[1]{\par\smallskip{\small\itshape Physical reading: #1}}
```

### U5. Map-Not-Reality stance (UPG-28) — MANDATORY at volume level

The stance (CLM-RN01, DEF-RN05) must appear in Front Matter (full,
Tier 0) and be pointed to from each Part On-Ramp. Canonical statement is
reused verbatim (Style Guide 31.5); the honesty qualifier may not be
dropped for brevity.

### U6. Front Matter deliverable (NEW)

The Edition gains a Front Matter document (`CRF_Edition_FrontMatter_v1.tex`)
carrying, for a Tier-0 reader: (1) "What is CRF in one page"; (2) the
Map-Not-Reality statement; (3) the **Master Notation Key** (every recurring
symbol: δ, the four ε floors, Γ family, G, K*, Z_15, d_s, n_m — each one
clause). The Index reproduces a condensed Master Notation Key.

### U7. Communication-Layer checklist (add to Section J deliverables)
```
[ ] Audience tier declared in header (U1)
[ ] On-Ramp present (Parts: mandatory; ZC: optional) (U2)
[ ] Main-arc connective prose passes the WHY test (U3)
[ ] \physmeaning used only where it earns its place (U4, optional)
[ ] Map-Not-Reality pointer in On-Ramp (U5)
[ ] Front Matter + Master Notation Key current (U6)
```

### U8. Retrofit policy
Communication Layer is additive and incremental (No-Loss). **Part K is the
designated pilot retrofit.** Older Parts are retrofitted opportunistically;
not retroactively mandatory. Boxes are never overridden by prose — if prose
and a box disagree, the box wins (the prose is the bug).

---

## SECTION V — Preamble Resolution (NEW v1.3)

**Resolves the long-standing Integration Script ↔ Parts A–K conflict.**

### V1. The conflict (stated plainly)

- Integration Script v1.1 template and this Protocol's older Section F/M2
  said: `11pt` + `\input{CRF_ZC_Preamble_v3}`, "ห้าม define box/color เอง".
- **But Preamble v3 does NOT define 5 boxes the Edition requires:**
  `conmapbox`, `inheritbox`, `correctionbox`, `contentsbox`, `volumebox`
  — all used by the mandatory Cross-Part Connection Map (Section F.6).
- Consequently **every** Part A–K uses `12pt` + an **inline superset
  preamble** that defines all colors/boxes/theorems itself, and does NOT
  `\input` Preamble v3. Part K confirmed this is the only configuration
  that compiles.

### V2. Resolution (canonical, binding)

| Artifact | Canonical role |
|---|---|
| **Inline superset preamble** (in each Part `.tex`) | **CANONICAL for Complete-Edition Parts.** 12pt; defines all 13 box types, colors, theorem envs, fonts (XeLaTeX, Loma+Latin Modern). |
| `CRF_ZC_Preamble_v3.tex` | **Macro/box SOURCE for standalone ZC papers**, and the reference set the inline preamble must SUPERSET. NOT `\input` into Parts. |
| Macro patch `CRF_v[VER]_macro_patch.tex` | Symbol macros only (`\eps*`, `\Gamma*`, …); `\input` into the Part after the inline preamble. |

**Rule V2a:** The inline Part preamble must be a **superset** of Preamble
v3's box/color set. The 5 Edition-only boxes (conmapbox, inheritbox,
correctionbox, contentsbox, volumebox) are part of that superset.

**Rule V2b:** Standalone ZC papers continue to use Preamble v3 (they do not
use the 5 Edition-only boxes).

**Rule V2c (Preamble v3 upkeep):** When a new box becomes Edition-canonical,
add it to BOTH the inline Part preamble AND Preamble v3 (so the two stay in
sync and a future ZC paper can use it). Pending: optionally fold the 5
Edition-only boxes into a future Preamble v4 so Parts can `\input` again;
until then, inline superset is canonical.

**Rule V2d:** `\physmeaning` (U4) is defined in the macro patch, not the
preamble, so both Parts and ZC papers inherit it via the patch chain.

### V3. Pre-flight check (supersedes the Preamble line in Script pre-flight)
```
[ ] xelatex present
[ ] inline superset preamble defines all 13 boxes (incl. the 5 Edition-only)
[ ] macro patch \input AFTER inline preamble, BEFORE \begin{document}
[ ] Preamble v3 present (for ZC standalones; NOT \input into Parts)
[ ] fonts: Latin Modern Roman + Loma available
```

---

## SECTION T — Governance Document Lifecycle (NEW v1.2)

### T1. Active governance stack

```
CRF_ZC_Preamble_v3.tex                          ACTIVE — use always
CRF_Style_Guide_v3_6.md                          ACTIVE — use always
CRF_Complete_Edition_Upgrade_Protocol_v1_2.md    ACTIVE — this file
```

### T2. Archived documents (reference only)

| Document | Archived | Content absorbed into |
|---|---|---|
| `CRF_Gauge_Fix_Rule_v1.0.md` | v1.2 | Section R of this file |
| `CRF_No-Loss_Extension_Blocks_v1.0.md` | v1.2 | Section Q of this file |
| `CRF_Unified_Integration_Protocol_CUIP_v1.1.md` | v1.2 | Sections Q, H, D of this file |

**Rule:** Archived documents ไม่ถูก delete (No-Loss) แต่ไม่ต้องโหลดใน working sessions

### T3. Future upgrade triggers

Protocol v1.2 → v1.3 เมื่อ:
- PWA chain เพิ่มเป็น PWA-13+
- Style Guide เปลี่ยนเป็น v3.6+
- New cluster of ZC papers (ZC76+) reveal systematic gap in protocol

---

## APPENDIX — Governance Lock Summary

| Rule | Version | Key constraint |
|---|---|---|
| Style Guide | v3.7 | 13 box types; UPG-20..28 (prose) + UPG-30/31 |
| Gauge Fix | Embedded (Section R) | d_s=3, n_m=5 exact |
| Lexicon Lock | v4 | S_dep / S_ind Thai terms |
| Upgrade Protocol | **v1.3 (this file)** | Supersedes v1.2 + CUIP v1.1 |
| No-Loss Safeguards | Embedded (Section Q) | Supersedes No-Loss v1.0 |
| ZC Paper Template | v3 | `CRF_ZC_Paper_Template_v3.tex` |
| ZC Preamble | v3 | `CRF_ZC_Preamble_v3.tex` |
| Failure Stance | — | PM scars preserved + Pattern Type |
| Shadow Council Exclusion | v3.2.1 | Council ห้ามอยู่ใน formal `.tex` |
| PWA chain | PWA-1..12 | Section H |
| Communication Layer | Section U (v1.3) | On-Ramp + WHY-prose + Map-Not-Reality |
| Preamble Resolution | Section V (v1.3) | inline superset canonical for Parts |

---

*Protocol version: v1.3 (June 2026)*
*Supersedes: v1.2 + v1.1 + CUIP v1.1 + No-Loss v1.0 + Gauge Fix v1.0*
*Governance: Style Guide v3.7 (v3.6 base + UPG-30/31)*
*Shadow Council Meta-Phase Ω session: May 2026*
