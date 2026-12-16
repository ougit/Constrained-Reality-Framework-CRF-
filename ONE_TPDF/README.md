# ONE TPDF

แฟ้มนี้เก็บงานสาย **ONE TPDF** ซึ่งเป็นงานรุ่นปัจจุบัน (ธันวาคม 2569) แยกจากคลัง CRF เดิมที่อยู่ส่วนอื่นของ repo
ไฟล์เดิมทั้งหมดไม่ถูกย้ายหรือเปลี่ยนชื่อ

> **English:** This folder holds the current ONE TPDF line of work (December 2026), kept apart from the
> older CRF archive elsewhere in this repository. Start with [`predictions/`](predictions/README.md);
> the one prediction that current data can test and separate from other theories is the locked
> (8′) wide-binary prediction for Gaia DR4. Text is mostly Thai; dates use the Buddhist era (2569 = 2026).

## โครงแฟ้ม

```
ONE_TPDF/
├── README.md        หน้านี้
├── SOURCES.md       รายชื่อหน้าต้นทางพร้อมวันที่
└── predictions/
    ├── README.md                                ดัชนีคำทำนายทั้งหมด
    ├── 01_8prime_wide_binaries_LOCKED.md        (8′) ดาวคู่ห่างกว้าง ล็อกแล้ว
    ├── 01_8prime_lock_text.txt                  ข้อความล็อกตรงตัว
    ├── verify_lock_sha256.py                    สคริปต์ตรวจ SHA-256
    ├── 02_black_hole_shadow_EHT.md              เงาและพื้นผิวของก้อนดำ
    ├── 03_nesting_neutron_stars_fabric_waves.md กฎการซ้อน ดาวนิวตรอน คลื่นผืนผ้า
    ├── 04_cosmology_registered.md               ตัวเลขจักรวาลวิทยาที่ลงทะเบียน
    └── WITHDRAWN.md                             ข้อที่ล้มหรือถูกถอนแล้ว
```

## วิธีอ่านป้าย

- ป้ายสถานะ (เช่น T0, ส, ล้ม, ผ่าน) คัดลอกตามหน้าต้นทาง ไม่ได้ยกระดับเอง
- แต่ละข้อบอกว่ามาจาก **หลักการหรือการเลือกของผู้เขียน** หรือเป็น **การคำนวณหรืออนุมานของ Claude**
- "แยกไม่ได้" หมายถึงผ่านข้อมูลปัจจุบัน แต่ให้ผลใกล้ GR จนข้อมูลวันนี้บอกความต่างไม่ได้
