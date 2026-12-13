# คู่มือแก้ปัญหา LaTeX PDF — CRF Complete Edition
*รวบรวมจากการสร้าง CRF_Complete v11–v13 | อัพเดท April 2026*

---

## หมวด 1: ตัวหนังสือล้นขอบหน้า (Overfull hbox)

### 1.1 Table ที่ใช้ `{lll}` หรือ `{ccc}` โดยไม่กำหนด width

**อาการ:** ตัวหนังสือในตาราง (โดยเฉพาะ column สุดท้าย) วิ่งออกนอกกระดาษ

**สาเหตุ:** LaTeX กำหนด column width อัตโนมัติตาม content ที่ยาวที่สุด ถ้า cell มีสูตรหรือข้อความยาว ตารางจะกว้างเกิน `\textwidth`

**วิธีแก้:** เปลี่ยนเป็น `p{Xcm}` ที่ผลรวม ≤ 13.0cm (สำหรับ A4, margin 2.5cm)

```latex
% ❌ ล้นขอบ
\begin{tabular}{lll}

% ✅ ถูกต้อง — ผลรวม: 3.2 + 5.5 + 2.5 = 11.2cm
\begin{tabular}{p{3.2cm} p{5.5cm} p{2.5cm}}
```

**สูตรคำนวณ column width:**
- A4 + margin 2.5cm ทั้งสองข้าง → `\textwidth` ≈ 16cm − 5cm = **13.5cm**
- ผลรวม column ต้องไม่เกิน **13.0cm** (เผื่อ tabcolsep)
- ถ้ามี 2 columns: แบ่ง 60/40 หรือ 70/30
- ถ้ามี 3 columns: แบ่งตามความยาวเนื้อหา เช่น 4/5.5/2.5
- ถ้ามี 4–5 columns: ใช้ `\footnotesize` ครอบทั้งตาราง

---

### 1.2 Equation ยาวเกินบรรทัด

**อาการ:** สมการยื่นออกนอก box หรือ column

**สาเหตุ:** LaTeX ไม่ตัดสมการอัตโนมัติ ต้องทำเอง

**วิธีแก้ 3 แบบ:**

```latex
% วิธี 1: ใช้ split environment แบ่งบรรทัด
\begin{equation}
\begin{split}
  ds^2 = &-\left(1-\frac{r_s r}{\Sigma}\right)c^2 dt^2
  - \frac{2r_s r\,a\sin^2\theta}{\Sigma}\,c\,dt\,d\phi \\
  &+ \frac{\Sigma}{\Delta}\,dr^2 + \Sigma\,d\theta^2
\end{split}
\label{eq:kerr}
\end{equation}

% วิธี 2: ใช้ {\small ...} ครอบสมการที่ยาว
{\small
\[
  R_0\ \xrightarrow{0 < D_{\mathrm{KL}} < \theta_{\mathrm{eff}}}\;
  R_1\ (F = 1.527)\;
  \xrightarrow{D_{\mathrm{KL}} > \theta_{\mathrm{eff}}}\;
  R_{\max}\ (\beta \approx 2.2)
\]}

% วิธี 3: แบ่งเป็น 2 display equations แยกกัน
\[
  \delta \to P \to \mathcal{C} \to D_{\mathrm{KL}} \to \theta \to \text{Schwarzschild}
\]
\[
  \xrightarrow{J\neq 0}\; \mathcal{C}(r,\theta) \to \text{Kerr}
\]
```

---

### 1.3 Section title ที่มี filename หรือ math ยาว

**อาการ:** หัวข้อล้นขอบ (Overfull บางครั้ง > 100pt)

**สาเหตุ:** ชื่อ section ยาวเกินไป หรือมี `\_` (escaped underscore) ใน heading

```latex
% ❌ ล้นขอบ — \_ ใน heading กว้างมาก
\section{Mind-Layer Bridge: BOXSET $\to$ $\delta$-Chain (CRF\_MindLayer\_Bridge)}

% ✅ ถูกต้อง — ตัด filename ออก
\section{Mind-Layer Bridge: BOXSET and the $\delta$-Chain}
```

**กฎ:** ห้ามใส่ชื่อไฟล์ (`CRF\_xxx`) ใน `\section{}` ให้ใส่แค่ใน body text แทน

---

### 1.4 Inline math ที่ยาวเกิน

**อาการ:** `\hbox ... pt too wide` ใน paragraph ปกติ

**วิธีแก้:** แบ่งสมการออกเป็น display mode หรือย้ายไปบรรทัดใหม่

```latex
% ❌ ล้น
$r_s = 2\ln(2)M/D_0 = 2GM/c^2$, $\quad 0 \leq a \leq r_s/2$.

% ✅ ถูกต้อง
where $r_s = 2\ln(2)M/D_0 = 2GM/c^2$ and $0 \leq a \leq r_s/2$.
```

---

## หมวด 2: หน้ากระดาษว่างเปล่า (Blank Page)

### 2.1 Table ใหญ่เกินหน้า ทำให้เกิดหน้าว่าง

**อาการ:** หน้าก่อน table ว่างเปล่า 1 หน้า

**สาเหตุ:** `tabular` ปกติไม่สามารถแบ่งข้ามหน้าได้ ถ้า table สูงกว่าพื้นที่ที่เหลือ LaTeX จะขึ้นหน้าใหม่ ทิ้งพื้นที่เดิมว่างไว้

**วิธีแก้:** ใช้ `longtable` แทน `tabular` สำหรับทุก table ที่มี > 15 แถว

```latex
% ❌ ทำให้หน้าว่าง
\begin{tabular}{p{0.5cm} p{4cm} p{2.5cm} p{5.5cm}}
  ...30+ rows...
\end{tabular}

% ✅ แบ่งข้ามหน้าได้
\usepackage{longtable}  % ใส่ใน preamble

{\small
\setlength{\LTpre}{6pt}
\setlength{\LTpost}{6pt}
\renewcommand{\arraystretch}{1.3}
\begin{longtable}{>{\raggedright\arraybackslash}p{0.7cm}
                  >{\raggedright\arraybackslash}p{4.2cm}
                  >{\raggedright\arraybackslash}p{2.8cm}
                  >{\raggedright\arraybackslash}p{5.3cm}}
\toprule
\textbf{\#} & \textbf{Instability} & \textbf{Status} & \textbf{Development} \\
\midrule
\endfirsthead
\multicolumn{4}{l}{\small\textit{(continued from previous page)}} \\[4pt]
\toprule
... \\
\midrule
\endhead
\midrule
\multicolumn{4}{r}{\small\textit{(continued on next page)}} \\
\endfoot
\bottomrule
\endlastfoot
% --- rows ---
\end{longtable}
}
```

**ข้อบังคับ longtable:** ต้องมีครบ 4 headers: `\endfirsthead`, `\endhead`, `\endfoot`, `\endlastfoot`

**Compile:** ต้อง run `pdflatex` **2 ครั้ง** เสมอ (longtable คำนวณ page break รอบที่ 2)

---

### 2.2 `\arraystretch` สูงเกินไป

**อาการ:** Table กินพื้นที่มากเกิน ดัน content ออกหน้า

**กฎ:**
- Table ธรรมดา (< 15 แถว): `\arraystretch` ≤ **1.4**
- Table ยาว (longtable): `\arraystretch` ≤ **1.35**
- ห้ามใช้ `\arraystretch{1.8}` ใน table ยาว

```latex
% ❌ สูงเกินไปสำหรับ table ยาว
\renewcommand{\arraystretch}{1.8}

% ✅ ถูกต้อง
\renewcommand{\arraystretch}{1.35}
```

---

## หมวด 3: Duplicate Rows ใน Table

### 3.1 Content ซ้ำในตาราง (เกิดจากการ merge หลาย source)

**อาการ:** แถวเดิมปรากฏ 2 ครั้ง (เช่น instability #10–20 ซ้ำ)

**สาเหตุ:** เมื่อ merge content จาก v11 และ v12 rows ซ้ำกันไม่ถูกลบออก

**วิธีแก้ (CUIP Step 4: Conflict Resolution):**

```latex
% ตรวจสอบ duplicate ด้วย:
grep -n "instability text" file.tex | sort | uniq -d

% ลบออกอันที่เก่ากว่า เก็บอันที่มีข้อมูลครบกว่า
% ถ้าข้อมูลต่างกัน → ใช้ Dual Representation พร้อม version label
```

**กฎ CUIP:** เมื่อ status เปลี่ยน ให้อัพเดทแถวเดิม ไม่ใช่เพิ่มแถวใหม่

---

## หมวด 4: Font Size และ Column Width Strategy

### 4.1 เลือก font size ให้เหมาะกับ table

| สถานการณ์ | Font Size | `arraystretch` |
|---|---|---|
| Table 1–10 แถว, 3–4 col | ปกติ | 1.3–1.4 |
| Table 10–20 แถว, 4–5 col | `{\small ...}` | 1.35 |
| longtable 20+ แถว | `{\small ...}` | 1.35 |
| longtable + col3 มี long string | `{\footnotesize ...}` | 1.35 |
| Maturity table 4–5 col | `{\footnotesize ...}` | 1.35 |

```latex
% ห่อ table ด้วย font size เพื่อป้องกัน overflow
{\footnotesize
\renewcommand{\arraystretch}{1.35}
\begin{tabular}{p{3.5cm} p{1.1cm} p{1.1cm} p{1.1cm} p{4.8cm}}
...
\end{tabular}
}
```

### 4.2 Column width preset สำหรับ CRF tables

```latex
% 2-column tables
{p{5.5cm} p{7.0cm}}         % description + long explanation

% 3-column (result, status, source)
{p{7.2cm} p{2.2cm} p{3.3cm}}  % Master Status Table (footnotesize)
{p{6.5cm} p{2.8cm} p{4.0cm}}  % Standard 3-col

% 4-column (instabilities)
{p{0.7cm} p{4.2cm} p{2.8cm} p{5.3cm}}  % #, name, status, dev

% 4-column (maturity v11/v12/v13)
{p{3.5cm} p{1.1cm} p{1.1cm} p{1.1cm} p{4.8cm}}  % footnotesize only

% 5-column (comparison table)
{p{3.8cm} p{1.2cm} p{1.2cm} p{1.2cm} p{5.5cm}}  % footnotesize
```

---

## หมวด 5: String ยาวใน col3 ของ Master Status Table

### 5.1 Source identifier ยาวเกิน column

**อาการ:** `CRF\_MindLayer\_Bridge`, `CRF\_21\_SelfConsistency` ล้น col3

**สาเหตุ:** `\_` escaped underscore กินพื้นที่มาก โดยเฉพาะ `\footnotesize`

**วิธีแก้:** ย่อ source identifier ใน col3

```latex
% ❌ ล้น
CRF\_MindLayer\_Bridge   % ~3.5cm ที่ footnotesize

% ✅ ถูกต้อง
MindLayer Bridge         % ~2.5cm

% ตัวอย่าง shortening table
CRF\_NodeLifecycle\_v3   → NodeLifecycle v3
CRF\_21\_SelfConsistency → Session 21
CRF\_21\_Final\_v2       → Session 21 v2
CRF\_C\_r\_Continuum     → CRF Cont.\ \#17
CRF\_Schwarzschild\_v2   → Paper v5
CRF\_NewtonLimit         → Paper v5
```

**วิธี bulk replace ด้วย sed:**
```bash
# หา line range ของ longtable ก่อน
start=$(grep -n "begin{longtable}" file.tex | tail -1 | cut -d: -f1)
end=$(grep -n "end{longtable}" file.tex | tail -1 | cut -d: -f1)

# Replace เฉพาะ range นั้น
sed -i "${start},${end}s/CRF\\\\_MindLayer\\\\_Bridge/MindLayer Bridge/g" file.tex
```

---

## หมวด 6: Overfull Tolerance ที่ยอมรับได้

| ขนาด Overfull | ผลบนหน้ากระดาษ | การดำเนินการ |
|---|---|---|
| 0–2 pt | มองไม่เห็น | ไม่ต้องแก้ |
| 2–5 pt | แทบมองไม่เห็น | ไม่ต้องแก้ |
| 5–10 pt | มองเห็นเล็กน้อย | แก้ถ้ามีเวลา |
| **10–30 pt** | **เห็นชัด ยื่นออกนิดหน่อย** | **ต้องแก้** |
| **> 30 pt** | **ล้นขอบชัดเจน** | **ต้องแก้ด่วน** |
| > 80 pt | ล้นขอบ 2+ cm | แสดงว่า structure ผิด |

**วิธีดู Overfull ทั้งหมดหลัง compile:**
```bash
pdflatex file.tex 2>&1 | grep "Overfull" | grep -E "[1-9][0-9]\.[0-9]+pt" | sort -t'(' -k2 -rn
```

---

## หมวด 7: CUIP v1.1 Compliance Checklist

ทุกครั้งที่สร้างหรืออัพเดท Complete Edition ตรวจสอบสิ่งเหล่านี้:

### Step 0: Baseline ก่อน build
```bash
wc -c v12.tex   # chars baseline
wc -l v12.tex   # lines baseline
grep -c "begin{derivedbox}" v12.tex   # box counts
```

### Style Guide v3.0 Checks
```bash
# 1. Abstract ก่อน TOC
grep -n "end{abstract}\|tableofcontents" file.tex | head -4

# 2. Governance Note
grep -q "Governance Note" file.tex && echo "PASS" || echo "FAIL"

# 3. Packages ครบ
grep "graphicx\|enumitem" file.tex

# 4. arraystretch ไม่เกิน 1.4
grep "arraystretch" file.tex | grep -v "1\.[0-3]"

# 5. longtable มี 4 headers
grep -c "endfirsthead\|endhead\|endfoot\|endlastfoot" file.tex

# 6. Illegal box types
grep -c "begin{tcolorbox}\|begin{mdframed}" file.tex  # ต้องเป็น 0

# 7. Overfull > 10pt
pdflatex file.tex 2>&1 | grep "Overfull" | grep -E "1[0-9]\.[0-9]+pt|[2-9][0-9]\.[0-9]+pt"
```

### Quick Diagnostic หลัง compile
1. ไม่มีหน้าว่างก่อน Master Status Table
2. ข้อมูลแถวสุดท้ายของทุก table ครบ
3. หัว longtable ซ้ำบนหน้าใหม่ ("continued from previous page")
4. ไม่มี `! Error` ใน log
5. ขนาด PDF ≥ baseline

---

## หมวด 8: Packages Required (Style Guide v3.0)

```latex
\documentclass[12pt, a4paper]{article}
\usepackage{amsmath, amssymb, amsthm}
\usepackage{geometry}
\usepackage{xcolor}
\usepackage{parskip}
\usepackage[protrusion=false,expansion=false]{microtype}
\usepackage{hyperref}
\usepackage{tcolorbox}
\usepackage{booktabs}
\usepackage{longtable}   % จำเป็นสำหรับ Master Status Table
\usepackage{array}       % สำหรับ >{\raggedright\arraybackslash}
\usepackage[T1]{fontenc}
\usepackage{graphicx}    % Style Guide v3.0
\usepackage{enumitem}    % Style Guide v3.0

\geometry{margin=2.5cm}
```

**ห้ามลืม:** `longtable` + `array` ขาดไม่ได้สำหรับ Master Status Table

---

## หมวด 9: ปัญหาเฉพาะ CRF

### 9.1 Kerr metric equation

สมการ Boyer–Lindquist ยาวมาก ต้องใช้ `split`:

```latex
{\small
\begin{equation}
\begin{split}
  ds^2 = &-\!\left(1-\frac{r_s r}{\Sigma}\right)c^2 dt^2
  - \frac{2r_s r\,a\sin^2\theta}{\Sigma}\,c\,dt\,d\phi
  + \frac{\Sigma}{\Delta}\,dr^2 + \Sigma\,d\theta^2 \\
  &+ \left(r^2 + a^2 + \frac{r_s r\,a^2\sin^2\theta}{\Sigma}\right)\sin^2\theta\,d\phi^2
\end{split}
\label{eq:kerr}
\end{equation}
}
```

### 9.2 Chain equations ที่มี xrightarrow ยาว

```latex
% แบ่งเป็นหลาย display equations แยกกัน
\[
  \delta \xrightarrow{\text{SO(3)}} \mathcal{C}(r)
  \xrightarrow{D_{\mathrm{KL}}\propto\mathcal{C}^2} \text{Schwarzschild}
\]
\[
  \xrightarrow{J\neq 0:\;\mathrm{SO}(3)\to\mathrm{SO}(2)}\;
  \mathcal{C}(r,\theta) \;\to\; \text{Kerr}
\]
```

### 9.3 Internal Instabilities table

ต้องใช้ longtable เสมอ (มี 20+ แถว, แบ่งข้ามหน้า):

```latex
{\small
\begin{longtable}{>{\raggedright\arraybackslash}p{0.7cm}
                  >{\raggedright\arraybackslash}p{4.2cm}
                  >{\raggedright\arraybackslash}p{2.8cm}
                  >{\raggedright\arraybackslash}p{5.3cm}}
```

### 9.4 Maturity table ที่มี 4–5 columns

```latex
% ใช้ footnotesize + column widths ที่ slim
{\footnotesize
\renewcommand{\arraystretch}{1.35}
\begin{tabular}{p{3.5cm} p{1.1cm} p{1.1cm} p{1.1cm} p{4.8cm}}
% v11 | v12 | v13 | change
```

---

## หมวด 10: สรุป Quick Reference

```
ปัญหา                     → วิธีแก้
─────────────────────────────────────────────────────
ตัวหนังสือล้นขอบ (table)  → เปลี่ยน {lll} → {p{Xcm}p{Ycm}p{Zcm}}
ตัวหนังสือล้นขอบ (eq.)   → ใช้ split / {\small} / แบ่ง 2 บรรทัด
Section title ล้น          → ตัด (CRF\_filename) ออกจาก heading
หน้ากระดาษว่าง             → table > 15 rows → เปลี่ยนเป็น longtable
arraystretch สูง           → ลดเป็น ≤ 1.35 (longtable) / ≤ 1.4 (tabular)
col3 source ยาว             → ย่อ CRF\_xxx\_yyy → "xxx yyy"
Table 5 columns ล้น         → ครอบด้วย {\footnotesize ...}
Duplicate rows              → ลบอันเก่า เก็บอันล่าสุด
longtable หน้าว่าง          → ตรวจ 4 headers ครบ + compile 2 รอบ
```

---

*อ้างอิง: CRF_Complete v11–v13 | CUIP v1.1 | CRF Style Guide v3.0*
*Ougit Jarittum, April 2026*
