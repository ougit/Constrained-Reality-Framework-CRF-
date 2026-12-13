# CRF Archive v17.32 — รายงานการอัปเดต / Update report

**วันที่ / Date:** 2026-12-13
**ผู้เขียน / Author:** Ougit Jarittum (ORCID 0009-0009-4451-6811)
**Release ก่อนหน้า / Previous release:** `CRF_Governance_Manifest` (2026-06-11)

---

## ภาษาไทย

### สรุป
Release นี้บันทึกคลังงาน CRF ฉบับเต็มชุดเก่าทั้งหมดลงใน repository พร้อมสถานะของเอกสารทุกไฟล์ และหน้า README ที่มีสารบัญชี้ไปยังงานทุกชุด

### สิ่งที่เพิ่มเข้ามา
1. **คลังงาน CRF ชุดเก่าทั้งหมด (PR #1)** — เพิ่ม 1,853 ไฟล์ จากเดิมที่ repository มี 311 ไฟล์และหยุดอยู่ที่ Complete Edition v17.17
   - `complete-edition/` — Complete Edition Part A ถึง W ถึงเวอร์ชัน v17.32 รวม Index v17.32 และฉบับแก้บั๊กของ Part C, F, G, P (29 ไฟล์)
   - `governance/` — Governance Manifest v1 ถึง v2.5 และ Style Guide v3.5 ถึง v3.9 (19 ไฟล์)
   - `code/` — สคริปต์ Python และ simulator ต้นแบบ (199 ไฟล์)
   - `archive/` — งานเก่าตามยุค เก็บโครงสร้างแฟ้มเดิมไว้ (1,606 ไฟล์): ยุค 1 ต้นแบบ, ยุค 2 เวอร์ชันเก่า, ยุค 3 เริ่มเทียบทฤษฎี (Black Hole, P0), ยุค 4 ฉบับสมบูรณ์ที่สุด, ยุค 6 โค้ดต้นแบบ
   - ลบไฟล์ซ้ำที่เหมือนกันทุกไบต์ 27 ไฟล์ และเพิ่ม `docs/DOCUMENT_MAP.md`, `docs/CONSISTENCY_REPORT.md`
2. **สถานะเอกสาร** — ทุกไฟล์มีสถานะใน `STATUS.md` และ `docs/ARCHIVE_INDEX.csv`: ตรวจกับ .tex แล้ว, ตรวจบางส่วน, มีฉบับใหม่กว่าแล้ว (superseded) หรือยังไม่ตรวจ (unverified)
   - Part C ถึง W ฉบับล่าสุดตรวจกับซอร์ส LaTeX และทะเบียน GAP ของ v17.15–v17.32 แล้ว
   - ปัญหาที่พบระหว่างตรวจ (เช่น ledger ใน Index v17.32 นับการปิด GAP ไม่ตรงกับ Part 54 รายการ, การปิด GAP-ZC65-01 ใน Part J วนกลับมาใช้ค่าตัวเอง, K35 ยังเป็นสมมติฐาน) บันทึกไว้ใน `STATUS.md` ยังไม่ได้แก้ในตัวเอกสาร
3. **README ใหม่ (PR #2)** — เพิ่มสารบัญและหัวข้อ "Works" ที่ลิงก์ไปยัง Part A–W พร้อมเวอร์ชันและสถานะ, ชุด paper, เอกสาร governance และ style, โค้ด และคลังตามยุค เนื้อหาเดิมใน README ยังอยู่ครบ
4. **CITATION.cff** — ปรับเวอร์ชันและวันที่ให้ตรงกับ release นี้

### สิ่งที่ยังไม่ได้รวมไว้
- ไฟล์ที่ใหญ่เกิน 10 MB จำนวน 20 ไฟล์ (เช่น Compendium v1/v2, สไลด์บางชุด) จะเพิ่มทีหลัง
- งานยุคปัจจุบัน (ธันวาคม 2026) ได้แก่ FoldAxis bundle และ CRF ONE / ONE TPDF รวมถึงบันทึกส่วนตัวและบันทึกการทำงาน จะออกใน release ถัดไปเมื่อพร้อม

### ก่อนอ้างอิง
คลังนี้รวมฉบับร่างและฉบับที่ถูกแทนที่แล้วด้วย โปรดดู `STATUS.md` ก่อนอ้างอิงไฟล์ใด

---

## English

### Summary
This release records the full old CRF archive in the repository, with a status for every document and a README whose contents page links to every body of work.

### Added
1. **Full old CRF archive (PR #1)** — 1,853 files added. Before this, the repository held 311 files and stopped at Complete Edition v17.17.
   - `complete-edition/` — Complete Edition Parts A to W up to v17.32, the v17.32 Index, and the bug-fix versions of Parts C, F, G and P (29 files)
   - `governance/` — Governance Manifest v1 to v2.5 and Style Guide v3.5 to v3.9 (19 files)
   - `code/` — Python scripts and prototype simulators (199 files)
   - `archive/` — earlier work by era, in its original folder structure (1,606 files): era 1 prototypes, era 2 old versions, era 3 first comparisons with established theory (Black Hole, P0), era 4 most complete line, era 6 prototype code
   - 27 byte-identical duplicates removed; `docs/DOCUMENT_MAP.md` and `docs/CONSISTENCY_REPORT.md` added
2. **Document status** — every file has a status in `STATUS.md` and `docs/ARCHIVE_INDEX.csv`: checked against .tex, partly checked, superseded, or unverified.
   - The latest Parts C to W were checked against their LaTeX sources and the GAP register for v17.15–v17.32.
   - Issues found in that check (for example, the Index v17.32 GAP ledger differs from the Part sources on 54 entries, the closure of GAP-ZC65-01 in Part J is circular, K35 is still a hypothesis) are recorded in `STATUS.md` and not yet fixed in the documents.
3. **New README (PR #2)** — a table of contents and a "Works" section linking Parts A–W with version and status, the paper series, governance and style documents, code, and the archive by era. All earlier README content is kept.
4. **CITATION.cff** — version and date updated for this release.

### Not included yet
- 20 files over 10 MB (for example Compendium v1/v2 and some slide decks), to be added later.
- Current work from December 2026 (the FoldAxis bundle, CRF ONE / ONE TPDF), private notes and working logs. These will come in a later release when ready.

### Before citing
This archive includes drafts and superseded versions. Please check `STATUS.md` before citing any file.
