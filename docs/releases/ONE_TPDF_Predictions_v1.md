# ONE TPDF Predictions v1 — รายงานการอัปเดต / Update report

**วันที่ / Date:** 2026-12-17
**ผู้เขียน / Author:** Ougit Jarittum (ORCID 0009-0009-4451-6811)
**Release ก่อนหน้า / Previous release:** `CRF_Archive_v17_32` (2026-12-13, DOI 10.5281/zenodo.25158571)

---

## ภาษาไทย

### สรุป
Release นี้ฝากคำทำนายของสาย ONE TPDF ไว้ในที่ที่ลงวันที่สาธารณะได้ โดยเฉพาะคำทำนาย (8′) ดาวคู่ห่างกว้าง
ซึ่งหน้าต้นทางระบุว่าล็อกไว้เมื่อ 12 ธันวาคม 2569 ก่อนเห็นตัวเลขจาก Gaia DR4 ข้อความล็อกตรงตัวและค่า SHA-256 อยู่ใน release นี้
ใครก็ตรวจได้ว่าข้อความไม่ถูกแก้หลังวันที่ของ release

### สิ่งที่เพิ่มเข้ามาตั้งแต่ release ก่อน
1. **แฟ้ม `ONE_TPDF/` (PR #4)** — ดัชนีคำทำนาย, P01 (8′) ล็อกแล้ว พร้อมข้อความล็อกตรงตัวและสคริปต์ตรวจ,
   P02 เงาก้อนดำ, P03 กฎการซ้อน ดาวนิวตรอน และคลื่นผืนผ้า, P04 ตัวเลขจักรวาลวิทยาที่ลงทะเบียน,
   `WITHDRAWN.md` รายการข้อที่ล้มหรือถูกถอนแล้ว และ `SOURCES.md` รายชื่อหน้าต้นทางพร้อมวันที่
2. **README และ `docs/INDEX.md`** — เพิ่มหัวข้อ ONE TPDF ชี้ไปยังแฟ้มใหม่ (PR #4)
3. **รายงาน `docs/releases/CRF_Archive_v17_32.md` (PR #3)** — รายงานของ release ก่อน ซึ่งไม่ได้อยู่ในสำเนา Zenodo ของ release นั้น
4. **CITATION.cff** — ปรับเวอร์ชันและวันที่ให้ตรงกับ release นี้

### ข้อความล็อก (8′)
- ไฟล์: `ONE_TPDF/predictions/01_8prime_lock_text.txt`
- SHA-256: `1fd4bb843d0fb6c4f0cd28831e7a0a9c30bef7d299e6dcc421767c733e9ead2a`
- กติกา: ข้อ 1–7 ของล็อก ตัดแท็ก HTML ยุบช่องว่างเป็นช่องเดียว คั่นด้วยช่องว่างหนึ่งช่อง ไม่มีบรรทัดว่างท้าย UTF-8
- ตรวจ: `python3 ONE_TPDF/predictions/verify_lock_sha256.py` → **PASS** (ตรวจเมื่อ 17 ธ.ค. 2569 บน main ที่ commit `7a2e5c8`)

### สิ่งที่วันที่นี้พิสูจน์ได้และพิสูจน์ไม่ได้
- วันที่ของ release และสำเนาใน Zenodo พิสูจน์ได้ว่าข้อความล็อกมีอยู่แล้ว **ณ วันที่ release** ไม่ใช่วันที่ 12 ธ.ค. ที่หน้าต้นทางระบุ
- Gaia DR4 เปิดข้อมูลเมื่อ 2 ธันวาคม 2569 (ตามประกาศของ ESA) ก่อนวันล็อก ล็อกนี้จึงอ้างได้ว่าเขียนก่อน **เห็นตัวเลข** จาก DR4 ไม่ใช่ก่อนข้อมูลเปิด
- สิ่งที่ release นี้ช่วยได้จริงคือ ข้อความล็อกมีวันที่สาธารณะก่อนที่จะมีงานใดเผยแพร่การแบ่งกลุ่มตามทิศ (P-C) ด้วยข้อมูล DR4

### ค่า SHA-256 ของไฟล์ใน `ONE_TPDF/`
| ไฟล์ | SHA-256 |
|---|---|
| `README.md` | `edd5199ff156777e01e2d2476f532e2c47f6a950a344670b7bbfedbd0559a7dd` |
| `SOURCES.md` | `e4062420a8874ba3dca3ddb5101cf73075cc76f4b1966fb0e80834e562e73ae4` |
| `predictions/01_8prime_lock_text.txt` | `1fd4bb843d0fb6c4f0cd28831e7a0a9c30bef7d299e6dcc421767c733e9ead2a` |
| `predictions/01_8prime_wide_binaries_LOCKED.md` | `1543960668411336707b8847b5e99af865c50a667d0331282fa3df24781c19cf` |
| `predictions/02_black_hole_shadow_EHT.md` | `f67b37a15c4415066acd2124b6fbbb82f7659dbd293c4590faffdf98e9ff0450` |
| `predictions/03_nesting_neutron_stars_fabric_waves.md` | `e7af63e687667c1407b39ea800127b9640e40a2fa498bfe8047e8fcbc218aa89` |
| `predictions/04_cosmology_registered.md` | `625579cb8be0e6163fc2da4caec9096720deba792c6cc676f89d9e9559d19fb3` |
| `predictions/README.md` | `7a6653a06592efdac491e86cb4923e1a2ddd116076df45361ea8c07bb5473ae2` |
| `predictions/WITHDRAWN.md` | `40ce23b29038239e2f0133ff39b83cb52a0959eab7e1c36a738e325ac9b88823` |
| `predictions/verify_lock_sha256.py` | `b2acb69dbfed7f7616eb35521b5f02458c03a636711775b5700b3810e8912075` |

### สิ่งที่ยังไม่ได้รวมไว้
- เนื้อหาอื่นของหน้าทำงาน ONE TPDF นอกจากคำทำนาย
- งานในช่อง CRF ยุคธันวาคม 2569 (เช่น ร่างแก้ K35, ข้อเสนอ Z15 ThreeD Cycler, eps_family_0p5, sim_test, evolution v17.15–32)
- ไฟล์ที่ใหญ่เกิน 10 MB จำนวน 20 ไฟล์

### ก่อนอ้างอิง
ป้ายสถานะในแฟ้ม `ONE_TPDF/` คัดลอกตามหน้าต้นทาง ไม่ได้ยกระดับเอง แต่ละข้อบอกไว้ว่ามาจากหลักการของผู้เขียนหรือเป็นการคำนวณของ Claude
คำทำนายที่ทดสอบได้และแยกจากทฤษฎีอื่นได้ตอนนี้มีข้อเดียวคือ P01 (8′)

---

## English

### Summary
This release deposits the ONE TPDF predictions where they get a public date, above all the (8′) wide-binary
prediction, which the source page states was locked on 12 December 2026 before any Gaia DR4 numbers were seen. The exact lock text and its
SHA-256 are in this release, so anyone can check that the text was not changed after the release date.

### Added since the previous release
1. **`ONE_TPDF/` folder (PR #4)** — prediction index; P01 (8′), locked, with the exact lock text and a check script;
   P02 black-hole shadow; P03 nesting rule, neutron stars and fabric waves; P04 registered cosmology numbers;
   `WITHDRAWN.md`, the predictions that failed or were withdrawn; and `SOURCES.md`, the source pages with dates.
2. **README and `docs/INDEX.md`** — a ONE TPDF section pointing to the new folder (PR #4).
3. **`docs/releases/CRF_Archive_v17_32.md` (PR #3)** — the previous release's report, which was missing from that release's Zenodo copy.
4. **CITATION.cff** — version and date updated for this release.

### The (8′) lock text
- File: `ONE_TPDF/predictions/01_8prime_lock_text.txt`
- SHA-256: `1fd4bb843d0fb6c4f0cd28831e7a0a9c30bef7d299e6dcc421767c733e9ead2a`
- Rule: items 1–7 of the lock, HTML tags removed, whitespace collapsed to single spaces, joined by one space, no trailing newline, UTF-8.
- Check: `python3 ONE_TPDF/predictions/verify_lock_sha256.py` → **PASS** (checked 2026-12-17 on main at commit `7a2e5c8`).

### What this date proves and what it does not
- The release date and its Zenodo copy prove the lock text existed **by the release date**, not on 12 December as the source page states.
- Gaia DR4 was released on 2 December 2026 (per ESA), before the lock date. The lock can therefore claim to predate **seeing** DR4 numbers, not the release of the data.
- What this release does secure is a public date for the lock text before anyone publishes a direction split (P-C) of DR4 wide binaries.

### SHA-256 of the files in `ONE_TPDF/`
See the table in the Thai section above; the hashes are the same.

### Not included yet
- ONE TPDF working-page content beyond the predictions.
- December 2026 work from the CRF line (for example the K35 corrections draft, the Z15 ThreeD Cycler proposal, eps_family_0p5, sim_test, evolution v17.15–32).
- 20 files over 10 MB.

### Before citing
Status labels in `ONE_TPDF/` are copied from the source pages, not upgraded. Each item says whether it comes from
the author's principles or from a calculation by Claude. The only prediction that current data can test and
separate from other theories is P01 (8′).
