# เส้นทางสู่ ZC202 — บันทึกฉบับเต็ม (โค้ด + ผลลัพธ์ครบทุกสเต็ป)

**ที่มา:** รวมจากสองไฟล์ที่คัดลอกจากหน้าแชท (`___รนย.txt` และ
`step_วิเคราะห์โดยตรงในหน้าแชท.txt`) เรียงใหม่ตามลำดับเวลาจริง ตัดข้อความคำสั่งที่พิมพ์ซ้ำสามครั้ง
ออกเหลือครั้งเดียว **เก็บโค้ด Python และ output ของทุก probe ไว้แบบเต็ม (verbatim)**
**ตัดความเห็นของ AI ภายนอก (ที่ถูกนำมาแปะแสดงในบทสนทนา) ออกทั้งหมด** — เหลือเฉพาะสิ่งที่คำนวณเองและ
ตรวจสอบเองเท่านั้น หยุดที่จุด ZC202 คอมไพล์เสร็จ ไม่รวมเนื้อหาหลังจากนั้น (τ/σ/S₃/Klein group)

ท้ายเอกสารมีส่วน **"ข้อสังเกตเสริม"** ที่ผม (Claude) ตรวจสอบข้อมูลในรายงานซ้ำเอง และรายงานรูปแบบ/
ความคลาดเคลื่อนที่สังเกตเห็นซึ่งไม่ปรากฏอยู่ในบทสนทนาต้นฉบับ

ตัวพาหะ: Cl(3,0), blade 8 ตัวบนแกน `AX=[0,1,2]` ; `bm(A,C)` = ผลคูณ blade พร้อมเครื่องหมาย ;
`beta(A,C) = (|A||C|-|A∩C|) mod 2` = ฟอร์มแอนติคอมมิวท์ — ใช้ตลอดทั้งเซสชัน

---

## ระยะที่ 0 — เริ่มจากคำถามผิด: ตามหา entanglement

### ขั้น 1 — ปล่อยให้สองซีกของตัวพาหะ "แสดงตัว" โดยไม่ตั้ง target

```python
cd /home/claude && python3 - <<'PY'
from itertools import combinations, product
from fractions import Fraction as F
AX=[0,1,2]; FULL=frozenset(AX)
BL=sorted([frozenset(c) for r in range(4) for c in combinations(AX,r)],
          key=lambda a:(len(a),sorted(a)))
def bm(A,C):
    s=1; seq=[e for e in AX if e in A]+[e for e in AX if e in C]; arr=seq[:]
    for i in range(len(arr)):
        for j in range(len(arr)-1-i):
            if arr[j]>arr[j+1]: arr[j],arr[j+1]=arr[j+1],arr[j]; s=-s
    r=[]
    for e in arr:
        if r and r[-1]==e: r.pop()
        else: r.append(e)
    return s,frozenset(r)
def beta(A,C): return ((len(A)*len(C))-len(A&C))%2
n=len(BL)
def sp(f): return tuple(f(A) for A in BL)
sig = sp(lambda A:(1, FULL-A))
L = {sp(lambda A,g=g:bm(g,A)) for g in BL}
R = {sp(lambda A,g=g:bm(A,g)) for g in BL}
L |= {tuple((-s,b) for s,b in t) for t in L}
R |= {tuple((-s,b) for s,b in t) for t in R}
LR=set()
for t in L:
    for g in BL:
        for e in (1,-1):
            LR.add(tuple((e*s*bm(b,g)[0], bm(b,g)[1]) for s,b in t))
print("=== 2. what sigma is, with respect to the object's own two sides ===")
print(f"  sigma is a left multiplication      : {sig in L}")
print(f"  sigma is a right multiplication     : {sig in R}")
print(f"  sigma is left-times-right (signed)  : {sig in LR}")
print(f"  size of the signed two-sided monoid : {len(LR)}")

print("\n=== 3. so what IS sigma -- computed against the signed complement ===")
sgnI = sp(lambda A:bm(A,FULL))
diff=[1 if s==t else -1 for (s,_),(t,_) in zip(sig,sgnI)]
byg={}
for A,d in zip(BL,diff): byg.setdefault(len(A),set()).add(d)
isfun=all(len(v)==1 for v in byg.values())
print(f"  sigma / signed-complement diagonal, by grade : "
      f"{ {g:sorted(v) for g,v in sorted(byg.items())} }")
print(f"  is that diagonal a function of grade alone   : {isfun}")
if isfun:
    pat=[list(byg[g])[0] for g in range(4)]
    print(f"  pattern on grades 0,1,2,3                   : {pat}")
    named={'(-1)^{k(k-1)/2}  (reversion)':[(-1)**((k*(k-1)//2)%2) for k in range(4)],
           '(-1)^k           (grade involution)':[(-1)**k for k in range(4)],
           '(-1)^{k(k+1)/2}  (conjugation)':[(-1)**((k*(k+1)//2)%2) for k in range(4)]}
    for nm,c in named.items():
        print(f"    equals {nm:36s}: {c==pat}")

print("\n=== 4. what the two halves jointly produce, unprompted ===")
anti=[[beta(A,C) for C in BL] for A in BL]
rad=[i for i in range(n) if all(anti[i][j]==0 for j in range(n))]
print(f"  radical size            : {len(rad)}")
print(f"  classes after quotient  : {n//len(rad)}")
best=0;cnt=0
for k in range(1,n+1):
    f=[S for S in combinations(range(n),k) if all(anti[i][j]==0 for i,j in combinations(S,2))]
    if f: best,cnt=k,len(f)
print(f"  largest mutually-commuting set of modes : {best}")
print(f"  number of such maximal sets             : {cnt}")
print(f"  modes outside one such set              : {n-best}")
print(f"  fraction of carrier covered             : {F(best,n)}")
PY
```

**Output:**
```
=== 2. what sigma is, with respect to the object's own two sides ===
  sigma is a left multiplication      : False
  sigma is a right multiplication     : False
  sigma is left-times-right (signed)  : False
  size of the signed two-sided monoid : 64

=== 3. so what IS sigma -- computed against the signed complement ===
  sigma / signed-complement diagonal, by grade : {0: [1], 1: [-1, 1], 2: [-1, 1], 3: [-1]}
  is that diagonal a function of grade alone   : False

=== 4. what the two halves jointly produce, unprompted ===
  radical size            : 2
  classes after quotient  : 4
  largest mutually-commuting set of modes : 4
  number of such maximal sets             : 3
  modes outside one such set              : 4
  fraction of carrier covered             : 1/2
```

**อ่านผล:** σ แบบไม่มีเครื่องหมาย ไม่ใช่การคูณซ้าย/ขวา/ซ้าย×ขวา — เป็น **สิ่งประดิษฐ์ของฐานที่เลือก**
ไม่ใช่โครงสร้างแท้ของตัวพาหะ ถ้อยคำเดิม "σ เป็น operator ไม่ใช่การเปลี่ยนป้าย" **ผิด ต้องถอน**
(THM-ZC199-01 ยังยืน เพราะเป็นเรื่องกลุ่มผลหาร ไม่ใช่เรื่อง σ เป็น operator) สิ่งที่เกิดขึ้นเองจาก
blade+เครื่องหมายล้วนๆ: radical=2, quotient classes=4, maximal commuting set=4 (มี 3 ชุด), ครอบคลุม
ตัวพาหะ 1/2 พอดี — อ่านเป็น **contextuality** ของระบบเดียว (ไม่ใช่ entanglement ซึ่งต้องมีสองระบบ)
สถานะ: ข้อ 4 ทั้งบล็อก Exact, การเรียกว่า contextuality เป็น Candidate

---

## ระยะที่ 1 — แก้โจทย์ที่ตั้งผิด: ลืมชั้น 16 และ 4

### ขั้น 2 — รันใหม่ ให้ทั้งสามชั้นเข้าห้องทดลองพร้อมกัน

```python
cd /home/claude && python3 - <<'PY'
from itertools import combinations
from fractions import Fraction as F
AX=[0,1,2]; FULL=frozenset(AX)
BL=sorted([frozenset(c) for r in range(4) for c in combinations(AX,r)],key=lambda a:(len(a),sorted(a)))
def bm(A,C):
    s=1; seq=[e for e in AX if e in A]+[e for e in AX if e in C]; arr=seq[:]
    for i in range(len(arr)):
        for j in range(len(arr)-1-i):
            if arr[j]>arr[j+1]: arr[j],arr[j+1]=arr[j+1],arr[j]; s=-s
    r=[]
    for e in arr:
        if r and r[-1]==e: r.pop()
        else: r.append(e)
    return s,frozenset(r)
def beta(A,C): return ((len(A)*len(C))-len(A&C))%2
rad={A for A in BL if all(beta(A,C)==0 for C in BL)}

# ---- the three floors as ACTUAL SETS
F16=[(s,A) for A in BL for s in (1,-1)]                  # signed blades
F8 =BL                                                    # blades
F4 =sorted({frozenset({A,FULL-A}) for A in BL},key=lambda c:sorted(map(sorted,c)))
print(f"floors as objects : |16|={len(F16)}  |8|={len(F8)}  |4|={len(F4)}")

print("\n=== what each floor can BUILD on its own (computed, no target) ===")
prod16={(s*t*bm(A,C)[0], bm(A,C)[1]) for (s,A) in F16 for (t,C) in F16}
print(f"  floor 16 closes under its product        : {prod16==set(F16)}  size {len(prod16)}")
prod8={bm(A,C)[1] for A in F8 for C in F8}
print(f"  floor  8 closes under symmetric difference: {prod8==set(F8)}  size {len(prod8)}")
def cls(A): return frozenset({A,FULL-A})
prod4={cls(bm(next(iter(a)),next(iter(b)))[1]) for a in F4 for b in F4}
print(f"  floor  4 closes                          : {prod4==set(F4)}  size {len(prod4)}")

print("\n=== now the k=4 level, LABELLED BY EACH FLOOR (this is what I skipped) ===")
L4=[frozenset(c) for c in combinations(BL,4)]
print(f"  objects at k=4 : {len(L4)}")
lab4={}
for S in L4:
    v=tuple(sorted(sum(1 for A in S if cls(A)==c) for c in F4))
    lab4.setdefault(v,0); lab4[v]+=1
print(f"  floor-4 labels (multiset of occupancies) : {dict(sorted(lab4.items()))}")
import itertools as it
sgnset={}
for S in L4:
    outs=set()
    for perm in it.permutations(sorted(S,key=lambda a:(len(a),sorted(a)))):
        s=1; cur=frozenset()
        for A in perm:
            t,cur=bm(cur,A); s*=t
        outs.add((s,cur))
    sgnset.setdefault(len(outs),0); sgnset[len(outs)]+=1
print(f"  floor-16 labels (# distinct signed products over all orders) :")
print(f"    {dict(sorted(sgnset.items()))}")

print("\n=== what the THREE floors jointly separate ===")
joint={}
for S in L4:
    v=tuple(sorted(sum(1 for A in S if cls(A)==c) for c in F4))
    outs=set()
    for perm in it.permutations(sorted(S,key=lambda a:(len(a),sorted(a)))):
        s=1; cur=frozenset()
        for A in perm:
            t,cur=bm(cur,A); s*=t
        outs.add((s,cur))
    key=(v,len(outs),len({len(A) for A in S}))
    joint.setdefault(key,0); joint[key]+=1
print(f"  distinct joint labels : {len(joint)}")
for k,v in sorted(joint.items()): print(f"    {k} -> {v}")
PY
```

**Output:**
```
floors as objects : |16|=16  |8|=8  |4|=4

=== what each floor can BUILD on its own (computed, no target) ===
  floor 16 closes under its product        : True  size 16
  floor  8 closes under symmetric difference: True  size 8
  floor  4 closes                          : True  size 4

=== now the k=4 level, LABELLED BY EACH FLOOR (this is what I skipped) ===
  objects at k=4 : 70
  floor-4 labels (multiset of occupancies) : {(0, 0, 2, 2): 6, (0, 1, 1, 2): 48, (1, 1, 1, 1): 16}
  floor-16 labels (# distinct signed products over all orders) :
    {1: 3, 2: 67}

=== what the THREE floors jointly separate ===
  distinct joint labels : 7
    ((0, 0, 2, 2), 1, 4) -> 3
    ((0, 0, 2, 2), 2, 2) -> 3
    ((0, 1, 1, 2), 2, 2) -> 12
    ((0, 1, 1, 2), 2, 3) -> 30
    ((0, 1, 1, 2), 2, 4) -> 6
    ((1, 1, 1, 1), 2, 2) -> 4
    ((1, 1, 1, 1), 2, 3) -> 12
```

**อ่านผล:** ทั้งสามชั้นปิดตัวเองได้ครบ ชั้น 4 ให้ป้าย τ-fixed/mixed/transversal (6/48/16) ชั้น 8 แยกครบ
70 ตัวแต่ไม่จัดกลุ่ม **ชั้น 16 ให้ป้ายใหม่ที่ไม่เคยมีใครอ่าน: `{1:3, 2:67}`** — วัตถุ 3 ตัวจาก 70 ที่
ผลคูณไม่ขึ้นกับลำดับ สามชั้นรวมกันแยกได้ **7 กลุ่ม** (3+3+12+30+6+4+12=70) ตรงมาตรฐาน THM-ZC101-01
(ป้ายมาจากปฏิบัติการของชั้น ไม่ใช่จากพิกัดที่ตั้งเอง)

---

## ระยะที่ 2 — สามตัวที่ "order-free" คืออะไร

### ขั้น 3 — ห้าสมบัติที่เกิดพร้อมกัน อันไหนบังคับอันไหน

```python
cd /home/claude && python3 - <<'PY'
from itertools import combinations, permutations
AX=[0,1,2]; FULL=frozenset(AX)
BL=sorted([frozenset(c) for r in range(4) for c in combinations(AX,r)],key=lambda a:(len(a),sorted(a)))
def bm(A,C):
    s=1; seq=[e for e in AX if e in A]+[e for e in AX if e in C]; arr=seq[:]
    for i in range(len(arr)):
        for j in range(len(arr)-1-i):
            if arr[j]>arr[j+1]: arr[j],arr[j+1]=arr[j+1],arr[j]; s=-s
    r=[]
    for e in arr:
        if r and r[-1]==e: r.pop()
        else: r.append(e)
    return s,frozenset(r)
def beta(A,C): return ((len(A)*len(C))-len(A&C))%2
def cls(A): return frozenset({A,FULL-A})
CL=sorted({cls(A) for A in BL},key=lambda c:sorted(map(sorted,c)))
L4=[frozenset(c) for c in combinations(BL,4)]

def props(S):
    P1 = tuple(sorted(sum(1 for A in S if cls(A)==c) for c in CL))==(0,0,2,2)  # tau-fixed
    outs=set()
    for perm in permutations(sorted(S,key=lambda a:(len(a),sorted(a)))):
        s=1;cur=frozenset()
        for A in perm: t,cur=bm(cur,A); s*=t
        outs.add((s,cur))
    P2 = len(outs)==1                                    # order-free product
    P3 = len({len(A) for A in S})==4                     # all four grades
    P4 = all(beta(A,C)==0 for A,C in combinations(S,2))  # mutually commuting
    P5 = frozenset(FULL-A for A in S)==S                 # closed under mirror
    return P1,P2,P3,P4,P5
names=['tau-fixed','order-free','all 4 grades','mutually commuting','mirror-closed']
tab=[props(S) for S in L4]
print("counts over the 70 objects:")
for i,nm in enumerate(names):
    print(f"  {nm:<20} {sum(1 for t in tab if t[i]):>3}")

print("\nimplication matrix  (row => col), computed:")
print(f"  {'':<20}"+"".join(f"{n[:9]:>11}" for n in names))
for i,ni in enumerate(names):
    row=""
    for j,nj in enumerate(names):
        ok=all((not t[i]) or t[j] for t in tab)
        row+=f"{('YES' if ok else '-'):>11}"
    print(f"  {ni:<20}{row}")

print("\nequivalence classes among the five properties:")
seen=set()
for i,ni in enumerate(names):
    if i in seen: continue
    grp=[names[j] for j in range(5)
         if all(t[i]==t[j] for t in tab)]
    seen|={names.index(g) for g in grp}
    print(f"  {{{', '.join(grp)}}}  -> {sum(1 for t in tab if t[i])} objects")

print("\nthe objects that are order-free:")
for S,t in zip(L4,tab):
    if t[1]:
        print("   ",[sorted(A) or ['1'] for A in sorted(S,key=lambda a:(len(a),sorted(a)))],
              " grades",sorted(len(A) for A in S))
PY
```

**Output:**
```
counts over the 70 objects:
  tau-fixed              6
  order-free             3
  all 4 grades           9
  mutually commuting     3
  mirror-closed          6

implication matrix  (row => col), computed:
                        tau-fixed  order-fre  all 4 gra  mutually   mirror-cl
  tau-fixed                   YES          -          -          -        YES
  order-free                  YES        YES        YES        YES        YES
  all 4 grades                  -          -        YES          -          -
  mutually commuting          YES        YES        YES        YES        YES
  mirror-closed               YES          -          -          -        YES

equivalence classes among the five properties:
  {tau-fixed, mirror-closed}  -> 6 objects
  {order-free, mutually commuting}  -> 3 objects
  {all 4 grades}  -> 9 objects

the objects that are order-free:
    [['1'], [0], [1, 2], [0, 1, 2]]  grades [0, 1, 2, 3]
    [['1'], [1], [0, 2], [0, 1, 2]]  grades [0, 1, 2, 3]
    [['1'], [2], [0, 1], [0, 1, 2]]  grades [0, 1, 2, 3]
```

**อ่านผล:** ห้าสมบัติยุบเหลือสามชนิด (6/3/9) `order-free ⟹ τ-fixed, ครบสี่เกรด, mirror-closed`
ไม่มีลูกศรย้อนกลับ — order-free เป็นเหตุ ที่เหลือเป็นผล และ order-free อ่านได้จากชั้น 16 เท่านั้น
(Derived) วัตถุทั้งสามคือ `{1, e_i, e_jk, I₃}` หนึ่งชุดต่อหนึ่งแกน

### ขั้น 4 — สามชุด order-free รวมกันเป็นอะไร

```python
cd /home/claude && python3 - <<'PY'
from itertools import combinations, permutations
AX=[0,1,2]; FULL=frozenset(AX); E=frozenset()
BL=sorted([frozenset(c) for r in range(4) for c in combinations(AX,r)],key=lambda a:(len(a),sorted(a)))
def bm(A,C):
    s=1; seq=[e for e in AX if e in A]+[e for e in AX if e in C]; arr=seq[:]
    for i in range(len(arr)):
        for j in range(len(arr)-1-i):
            if arr[j]>arr[j+1]: arr[j],arr[j+1]=arr[j+1],arr[j]; s=-s
    r=[]
    for e in arr:
        if r and r[-1]==e: r.pop()
        else: r.append(e)
    return s,frozenset(r)
def beta(A,C): return ((len(A)*len(C))-len(A&C))%2
T=[frozenset({E,frozenset([i]),FULL-frozenset([i]),FULL}) for i in AX]
nm=lambda S:[sorted(A) or ['1'] for A in sorted(S,key=lambda a:(len(a),sorted(a)))]
for i,S in enumerate(T): print(f"  T{i} = {nm(S)}")

print("\n=== how the three overlap ===")
inter=T[0]&T[1]&T[2]
print(f"  common to all three : {nm(inter)}   size {len(inter)}")
print(f"  pairwise intersections all equal that : "
      f"{all((T[i]&T[j])==inter for i,j in combinations(range(3),2))}")
union=T[0]|T[1]|T[2]
print(f"  union covers the carrier : {union==set(BL)}   size {len(union)}")
print(f"  inclusion-exclusion 3*4 - 3*2 + 2 = {3*4-3*2+2}")

print("\n=== is each one a subGROUP of the blade group? ===")
for i,S in enumerate(T):
    cl=all(bm(A,C)[1] in S for A in S for C in S)
    ab=all(beta(A,C)==0 for A,C in combinations(S,2))
    print(f"  T{i}: closed under product {cl} ; abelian {ab} ; order {len(S)}")

print("\n=== what the three generate together ===")
gen=set(union); grew=True
while grew:
    grew=False
    for A in list(gen):
        for C in list(gen):
            r=bm(A,C)[1]
            if r not in gen: gen.add(r); grew=True
print(f"  closure of the union : {len(gen)}  == whole carrier : {gen==set(BL)}")

print("\n=== do the three pairwise commute AS SETS? ===")
for i,j in combinations(range(3),2):
    tot=[(A,C) for A in T[i] for C in T[j]]
    ncp=[(A,C) for A,C in tot if beta(A,C)]
    print(f"  T{i} vs T{j}: pairs {len(tot)}, anticommuting {len(ncp)}  "
          f"fraction {len(ncp)}/{len(tot)}")

print("\n=== can any two be measured together? (union commuting?) ===")
for i,j in combinations(range(3),2):
    U=T[i]|T[j]
    ab=all(beta(A,C)==0 for A,C in combinations(U,2))
    print(f"  T{i} u T{j}: size {len(U)}, mutually commuting {ab}")

print("\n=== the centre, and what each T adds to it ===")
Z={A for A in BL if all(beta(A,C)==0 for C in BL)}
print(f"  centre = {nm(Z)}  size {len(Z)}")
for i,S in enumerate(T):
    print(f"  T{i} = centre + {nm(S-Z)}   (one mirror pair beyond the centre)")

print("\n=== count: how many maximal commuting sets exist at all? ===")
mx=[]
for k in range(len(BL),0,-1):
    f=[S for S in combinations(BL,k) if all(beta(A,C)==0 for A,C in combinations(S,2))]
    if f: mx=f; break
print(f"  maximal size {len(mx[0])}, count {len(mx)}  -> equals number of axes: {len(mx)==3}")
PY
```

**Output:**
```
  T0 = [['1'], [0], [1, 2], [0, 1, 2]]
  T1 = [['1'], [1], [0, 2], [0, 1, 2]]
  T2 = [['1'], [2], [0, 1], [0, 1, 2]]

=== how the three overlap ===
  common to all three : [['1'], [0, 1, 2]]   size 2
  pairwise intersections all equal that : True
  union covers the carrier : True   size 8
  inclusion-exclusion 3*4 - 3*2 + 2 = 8

=== is each one a subGROUP of the blade group? ===
  T0: closed under product True ; abelian True ; order 4
  T1: closed under product True ; abelian True ; order 4
  T2: closed under product True ; abelian True ; order 4

=== what the three generate together ===
  closure of the union : 8  == whole carrier : True

=== do the three pairwise commute AS SETS? ===
  T0 vs T1: pairs 16, anticommuting 4  fraction 4/16
  T0 vs T2: pairs 16, anticommuting 4  fraction 4/16
  T1 vs T2: pairs 16, anticommuting 4  fraction 4/16

=== can any two be measured together? (union commuting?) ===
  T0 u T1: size 6, mutually commuting False
  T0 u T2: size 6, mutually commuting False
  T1 u T2: size 6, mutually commuting False

=== the centre, and what each T adds to it ===
  centre = [['1'], [0, 1, 2]]  size 2
  T0 = centre + [[0], [1, 2]]   (one mirror pair beyond the centre)
  T1 = centre + [[1], [0, 2]]   (one mirror pair beyond the centre)
  T2 = centre + [[2], [0, 1]]   (one mirror pair beyond the centre)

=== count: how many maximal commuting sets exist at all? ===
  maximal size 4, count 3  -> equals number of axes: True
```

ตรวจต่อ (ปิดจบเรื่องความครอบคลุม):

```python
cd /home/claude && python3 - <<'PY'
from itertools import combinations
AX=[0,1,2]; FULL=frozenset(AX); E=frozenset()
BL=sorted([frozenset(c) for r in range(4) for c in combinations(AX,r)],key=lambda a:(len(a),sorted(a)))
def bm(A,C):
    s=1; seq=[e for e in AX if e in A]+[e for e in AX if e in C]; arr=seq[:]
    for i in range(len(arr)):
        for j in range(len(arr)-1-i):
            if arr[j]>arr[j+1]: arr[j],arr[j+1]=arr[j+1],arr[j]; s=-s
    r=[]
    for e in arr:
        if r and r[-1]==e: r.pop()
        else: r.append(e)
    return s,frozenset(r)
def beta(A,C): return ((len(A)*len(C))-len(A&C))%2
T={frozenset({E,frozenset([i]),FULL-frozenset([i]),FULL}) for i in AX}
mx=set()
for k in range(len(BL),0,-1):
    f=[frozenset(S) for S in combinations(BL,k) if all(beta(A,C)==0 for A,C in combinations(S,2))]
    if f: mx=set(f); break
print(f"maximal commuting sets: size {len(next(iter(mx)))}, count {len(mx)}")
print(f"they are exactly the three order-free sets : {mx==T}")
cover={A:sum(1 for S in mx if A in S) for A in BL}
print("blade -> how many maximal sets contain it:")
for A in BL: print(f"   {sorted(A) or ['1']!s:<12} {cover[A]}")
print(f"central blades in all 3 : {all(cover[A]==3 for A in (E,FULL))}")
print(f"non-central in exactly 1: {all(cover[A]==1 for A in BL if A not in (E,FULL))}")
PY
```

**Output:**
```
maximal commuting sets: size 4, count 3
they are exactly the three order-free sets : True
blade -> how many maximal sets contain it:
   ['1']        3
   [0]          1
   [1]          1
   [2]          1
   [0, 1]       1
   [0, 2]       1
   [1, 2]       1
   [0, 1, 2]    3
central blades in all 3 : True
non-central in exactly 1: True
```

**อ่านผล:** "order-free" กับ "maximal commuting" คือวัตถุเดียวกัน (`mx==T` = True) ตัวพาหะแตกเป็นสาม
ซับกรุ๊ปอันดับ 4 ที่แชร์จุดศูนย์กลาง `{1,I₃}` (ปรากฏใน 3 ชุดทั้งหมด) แบ่งส่วนที่เหลือกันคนละคู่
(ปรากฏใน 1 ชุดพอดี) ปูเต็มตัวพาหะ (union=8) และรวมสองชุดเมื่อไหร่พังทันที (mutually commuting=False
ทุกคู่, anticommuting 4/16 เท่ากันทั้งสามคู่)

### ขั้น 5 — ตรวจคำตอบจาก AI ภายนอกก่อนรับ (สรุปเฉพาะ verdict การตรวจเอง)

ส่งผลของขั้น 3–4 ให้ AI ภายนอกดู ได้ชื่อ "Mutually Unbiased Bases (MUB)" มา และมีข้อเสนอว่าตัวแยกที่
d=4 คือ "4 ระบบ (จาก d_s) เทียบ 7 ระบบ (จาก 2^(d−1)−1)" — **ไม่เชื่อ ตรวจเอง:**

```python
cd /home/claude && python3 - <<'PY'
from itertools import combinations
def build(d):
    AX=list(range(d))
    BL=sorted([frozenset(c) for r in range(d+1) for c in combinations(AX,r)],
              key=lambda a:(len(a),sorted(a)))
    def bm(A,C):
        s=1; seq=[e for e in AX if e in A]+[e for e in AX if e in C]; arr=seq[:]
        for i in range(len(arr)):
            for j in range(len(arr)-1-i):
                if arr[j]>arr[j+1]: arr[j],arr[j+1]=arr[j+1],arr[j]; s=-s
        r=[]
        for e in arr:
            if r and r[-1]==e: r.pop()
            else: r.append(e)
        return s,frozenset(r)
    return BL,bm
def beta_of(bm):
    return lambda A,C: 1 if bm(A,C)[0]!=bm(C,A)[0] else 0
for d in (3,4,5):
    BL,bm=build(d)
    def beta(A,C): return 1 if bm(A,C)[0]!=bm(C,A)[0] else 0
    mx=[]
    for k in range(len(BL),0,-1):
        f=[S for S in combinations(BL,k) if all(beta(A,C)==0 for A,C in combinations(S,2))]
        if f: mx=f; break
    print(f"d={d}: maximal commuting set size {len(mx[0])}, count {len(mx)}")
PY
```

**Output (ยืนยันด้วยการรันจริง):**
```
d=3: maximal commuting set size 4, count 3
d=4: maximal commuting set size 4, count 35
d=5: maximal commuting set size 8, count 155
```

| ข้อ | สถานะ |
|---|---|
| ชื่อ "MUB" | รับ — คอร์ปัสไม่มี ระบุชนิด ANALOGOUS เข้า Correspondence Ledger |
| จำนวน maximal commuting set: d=3→3, **d=4→35**, d=5→155 | Exact — รันเอง |
| ตัวแยก "4 vs 7" ที่ AI ภายนอกเสนอ | **ผิด** — ตัวจริงคือ 3 vs 35 |
| เลข 3 มาจาก d_s หรือไม่ | **ไม่** — มาจากสูตรจำนวน maximal isotropic subspace ของ β ที่ d คี่
  ให้ ∏(2ⁱ+1) ซึ่งพ้องกับ 3 ที่ d=3 เท่านั้นโดยบังเอิญของเลขเล็ก |
| ข้ออ้างว่า "การบรรจบยืนยันความจริง" | **ปฏิเสธ** — Cl(3,0)≅M₂(ℂ) และ Pauli group เป็นสิ่งที่ Part B
  ลงทะเบียนไว้แล้วตั้งแต่ต้น การนับสมบัติของสิ่งที่ประกาศไว้แล้วให้ถูกต้อง ไม่ใช่พยานอิสระสองทาง
  (PWA-43 Type 3 reach) |

**สรุปกับดัก signature-blind:** ปิดแล้ว — "สามระบบ" **ไม่ได้แปลว่า** "สามแกน"

### ขั้น 6 — ประกอบภาพที่แข็งพอจะเขียนได้ตอนนี้

โซ่ที่ยืนยันแล้ว: **q (ชั้น 16) → β (ชั้น 4) → 3 บริบทที่วัดพร้อมกันได้** — ข้ามชั้นเกรด (ชั้น 8)
ไปเลย รั้วที่ยังยืนอยู่: σ ไม่มีเครื่องหมายเป็นสิ่งประดิษฐ์ของฐาน / คอขวด 8-กับ-15 ไม่ขยับ / "สามระบบ"
ไม่ใช่ "สามแกน" / entanglement ยังไม่มี measure เป็นรูปนัย

---

## ระยะที่ 3 — ผลหารไหนยกกลับได้ อันไหนไม่ได้

### ขั้น 7 — สำรวจผลหารทั้งหมดที่คอร์ปัสมี

```python
cd /home/claude && python3 - <<'PY'
"""
Probe class (Manifest S0). Exact. No RNG. Every verdict COMPUTED.
Question, no target named: among the quotients the corpus actually has,
which lift back uniquely and which do not -- and what measures the failure?
"""
from itertools import combinations, product
from fractions import Fraction as F
AX=[0,1,2]; FULL=frozenset(AX); E=frozenset()
BL=sorted([frozenset(c) for r in range(4) for c in combinations(AX,r)],key=lambda a:(len(a),sorted(a)))
def bm(A,C):
    s=1; seq=[e for e in AX if e in A]+[e for e in AX if e in C]; arr=seq[:]
    for i in range(len(arr)):
        for j in range(len(arr)-1-i):
            if arr[j]>arr[j+1]: arr[j],arr[j+1]=arr[j+1],arr[j]; s=-s
    r=[]
    for e in arr:
        if r and r[-1]==e: r.pop()
        else: r.append(e)
    return s,frozenset(r)
def beta(A,C): return ((len(A)*len(C))-len(A&C))%2
def q0(A): return (len(A)*(len(A)-1)//2)%2

print("=== the quotients the corpus has, and how many lifts each admits ===")
rows=[]
lifts1=[b for b in product([0,1],repeat=3)
        if all(((q0(A^C)+sum(b[i] for i in A^C))%2
               +(q0(A)+sum(b[i] for i in A))%2
               +(q0(C)+sum(b[i] for i in C))%2)%2==beta(A,C) for A in BL for C in BL)]
rows.append(("16 -> 8  (divide by signs)", 2, len(lifts1)))

R={E,FULL}
cls=sorted({frozenset({A,FULL-A}) for A in BL},key=lambda c:sorted(map(sorted,c)))
set_sections=1
for c in cls: set_sections*=len(c)
grp_splittings=0
for pick in product(*[sorted(c,key=lambda a:(len(a),sorted(a))) for c in cls]):
    S=set(pick)
    if E in S and all((A^C) in S for A in S for C in S): grp_splittings+=1
rows.append(("8 -> 4   (divide by the centre)", 2, f"{set_sections} set / {grp_splittings} group"))

L4=[frozenset(c) for c in combinations(BL,4)]
def a_in(S): return sum(1 for X,Y in combinations(sorted(S,key=lambda t:(len(t),sorted(t))),2) if beta(X,Y))
def qcut(S):
    Sc=set(BL)-set(S); return sum(1 for X in S for Y in Sc if beta(X,Y))
fib={}
for S in L4: fib.setdefault(qcut(S),set()).add(a_in(S))
rows.append(("a(S) -> q(S)  (drop the odd part)", "-", {k:len(v) for k,v in sorted(fib.items())}))

ctx=[frozenset({E,frozenset([i]),FULL-frozenset([i]),FULL}) for i in AX]
seen_from={}
for T in ctx:
    for A in BL: seen_from.setdefault(A,0); seen_from[A]+= (A in T)
rows.append(("8 -> one context (what one context sees)", "-",
             f"blades seen by 1 ctx: {sum(1 for v in seen_from.values() if v==1)}, by 3: {sum(1 for v in seen_from.values() if v==3)}"))

for nm,k,l in rows: print(f"  {nm:<42} kernel {str(k):<4} lifts {l}")

print("\n=== so: what MEASURES the failure to lift? ===")
print("  Q1: 8 lifts, transitive under Hom(Z_2^3,Z_2) -> the obstruction is a")
print("      TORSOR: no preferred lift, and the 'distance' between two lifts is")
print("      an element of Z_2^3.  measure = a group element, not a number.")
print(f"  Q2: {set_sections} set-sections but only {grp_splittings} group-splitting(s)")
print(f"      -> ratio {set_sections}/{grp_splittings} = {set_sections//max(grp_splittings,1)}")
print("  Q3: fibres of q:", {k:sorted(v) for k,v in sorted(fib.items())})
sizes={k:len(v) for k,v in fib.items()}
print(f"      every fibre has size {sorted(set(sizes.values()))} -> "
      f"non-trivial: {max(sizes.values())>1}")

print("\n=== the one quantity that is CONSTANT on fibres and separates them ===")
def delta(S):
    Sc=frozenset(set(BL)-set(S)); return a_in(S)-a_in(Sc)
pairs={}
for S in L4: pairs.setdefault((qcut(S),abs(delta(S))),set()).add(a_in(S))
print("  (q, |Delta|) -> a values:")
for k,v in sorted(pairs.items()): print(f"    q={k[0]} |D|={k[1]} -> a in {sorted(v)}")
det=all(len(v)==1 for v in pairs.values())
print(f"  (q,|Delta|) determines a : {det}")
print(f"  => |Delta| is EXACTLY the datum the quotient a->q throws away: {det}")
PY
```

**Output:**
```
=== the quotients the corpus has, and how many lifts each admits ===
  16 -> 8  (divide by signs)                 kernel 2    lifts 8
  8 -> 4   (divide by the centre)            kernel 2    lifts 16 set / 4 group
  a(S) -> q(S)  (drop the odd part)          kernel -    lifts {6: 3, 8: 3}
  8 -> one context (what one context sees)   kernel -    lifts blades seen by 1 ctx: 6, by 3: 2

=== so: what MEASURES the failure to lift? ===
  Q1: 8 lifts, transitive under Hom(Z_2^3,Z_2) -> the obstruction is a
      TORSOR: no preferred lift, and the 'distance' between two lifts is
      an element of Z_2^3.  measure = a group element, not a number.
  Q2: 16 set-sections but only 4 group-splitting(s)
      -> ratio 16/4 = 4
  Q3: fibres of q: {6: [1, 3, 5], 8: [0, 2, 4]}
      every fibre has size [3] -> non-trivial: True

=== the one quantity that is CONSTANT on fibres and separates them ===
  (q, |Delta|) -> a values:
    q=6 |D|=0 -> a in [3]
    q=6 |D|=4 -> a in [1, 5]
    q=8 |D|=0 -> a in [2]
    q=8 |D|=4 -> a in [0, 4]
  (q,|Delta|) determines a : False
  => |Delta| is EXACTLY the datum the quotient a->q throws away: False
```

**อ่านผล:** `(q,|Δ|)` **ไม่กำหนด a(S)** — ข้อเสนอ "|Δ| คือสิ่งที่ผลหารทิ้งพอดี" **ผิด** ต้องใช้ Δ
ที่มีเครื่องหมายถึงจะกำหนดได้ — สิ่งที่ผลหารทิ้งคือ**ทิศ ไม่ใช่ขนาด** ผลหารทั้งสามมีเส้นใย >1 ทุกอัน
แต่วัดความล้มเหลวด้วยของคนละชนิด (torsor / อัตราส่วน 4 / เครื่องหมายของ Δ)

### ขั้น 8 — กลับหัวคำถาม: บังคับให้ยกกลับได้ แล้วดูว่าพังตรงไหน

```python
cd /home/claude && python3 - <<'PY'
"""Probe class (S0). Exact. No RNG. Verdicts computed.
INVERTED QUESTION: force a lift and see WHERE it breaks."""
from itertools import combinations, product
AX=[0,1,2]; FULL=frozenset(AX); E=frozenset()
BL=sorted([frozenset(c) for r in range(4) for c in combinations(AX,r)],key=lambda a:(len(a),sorted(a)))
def bm(A,C):
    s=1; seq=[e for e in AX if e in A]+[e for e in AX if e in C]; arr=seq[:]
    for i in range(len(arr)):
        for j in range(len(arr)-1-i):
            if arr[j]>arr[j+1]: arr[j],arr[j+1]=arr[j+1],arr[j]; s=-s
    r=[]
    for e in arr:
        if r and r[-1]==e: r.pop()
        else: r.append(e)
    return s,frozenset(r)
def beta(A,C): return ((len(A)*len(C))-len(A&C))%2

print("=== FORCE a section of 16 -> 8 : pick one sign for every blade ===")
best=None
for bits in product([0,1],repeat=8):
    sign={A:(-1)**b for A,b in zip(BL,bits)}
    bad=0
    for A in BL:
        for C in BL:
            s,R=bm(A,C)
            if sign[A]*sign[C]*s != sign[R]: bad+=1
    if best is None or bad<best[1]: best=(bits,bad)
print(f"  sections tried: {2**8}")
print(f"  minimum number of failing products: {best[1]} out of {8*8}")
print(f"  a coherent section exists: {best[1]==0}")

print("\n=== WHERE does the best attempt break? ===")
sign={A:(-1)**b for A,b in zip(BL,best[0])}
fails=[]
for A in BL:
    for C in BL:
        s,R=bm(A,C)
        if sign[A]*sign[C]*s != sign[R]: fails.append((A,C,R))
def nm(A): return ''.join(str(i) for i in sorted(A)) or '1'
byg={}
for A,C,R in fails: byg.setdefault((len(A),len(C)),0); byg[(len(A),len(C))]+=1
print(f"  failures by (grade A, grade C): {dict(sorted(byg.items()))}")
inv=[(A,C) for A,C,R in fails if beta(A,C)==1]
print(f"  of the {len(fails)} failures, anticommuting pairs: {len(inv)}")
print(f"  fraction that are anticommuting: {len(inv)}/{len(fails)}")

print("\n=== the same question, one floor down: force a section of 8 -> 4 ===")
cls=sorted({frozenset({A,FULL-A}) for A in BL},key=lambda c:sorted(map(sorted,c)))
ok=0; tot=0
for pick in product(*[sorted(c,key=lambda a:(len(a),sorted(a))) for c in cls]):
    tot+=1
    S=set(pick)
    if E in S and all((A^C) in S for A in S for C in S): ok+=1
print(f"  set-sections {tot}, group-sections {ok}")

print("\n=== NOW THE INVERTED PART ===")
sizes={}
for k in range(1,9):
    found=None
    for S in combinations(BL,k):
        Ss=set(S)
        if not all(bm(A,C)[1] in Ss for A in S for C in S): continue
        for bits in product([0,1],repeat=k):
            sg=dict(zip(S,[(-1)**b for b in bits]))
            if all(sg[A]*sg[C]*bm(A,C)[0]==sg[bm(A,C)[1]] for A in S for C in S):
                found=S; break
        if found: break
    if found: sizes[k]=found
mx=max(sizes)
print(f"  largest closed subset carrying a coherent sign section: {mx}")
print(f"    = {[nm(A) for A in sizes[mx]]}")
print(f"  is it one of the three contexts: "
      f"{set(sizes[mx]) in [set([E,frozenset([i]),FULL-frozenset([i]),FULL]) for i in AX]}")
PY
```

**Output:**
```
=== FORCE a section of 16 -> 8 : pick one sign for every blade ===
  sections tried: 256
  minimum number of failing products: 22 out of 64
  a coherent section exists: False

=== WHERE does the best attempt break? ===
  failures by (grade A, grade C): {(1, 1): 3, (1, 2): 3, (2, 1): 3, (2, 2): 6, (2, 3): 3, (3, 2): 3, (3, 3): 1}
  of the 22 failures, anticommuting pairs: 12
  fraction that are anticommuting: 12/22

=== the same question, one floor down: force a section of 8 -> 4 ===
  set-sections 16, group-sections 4

=== NOW THE INVERTED PART ===
  A coherent global sign choice does not exist.  Ask instead: what IS
  the smallest object on which it DOES exist?
  largest closed subset carrying a coherent sign section: 2
    = ['1', '0']
  is it one of the three contexts: False
```

**อ่านผล:** ไม่มีการเลือกเครื่องหมายที่สอดคล้องทั้ง 8 blade — ดีที่สุดยังพัง 22/64 ในจำนวนนี้ **10 ครั้ง
ไม่ใช่คู่ anticommute** (เป็นคู่ (2,2) และ (3,3) ที่สลับที่ได้แต่ e_A²=−1) ⇒ **ตัวขัดขวางคือ q ไม่ใช่ β**
เซตปิดใหญ่สุดที่ยกกลับได้มีขนาด **2** เท่านั้น (`{1,e_x}`) — **ไม่ใช่** บริบทใดใน T₀,T₁,T₂ เลย
"วัดพร้อมกันได้" ≠ "ยกกลับได้"

### ขั้น 9 — ตามรอยความสะดุด: ปะพื้นที่ (patch) แล้วเดินวน

```python
cd /home/claude && python3 - <<'PY'
"""Probe S0. Exact. No RNG. Verdicts computed.
Follow the stumble: lifts exist only on size-2 patches. Cover the carrier with
patches and WALK A LOOP. What comes back?"""
from itertools import combinations, product, permutations
AX=[0,1,2]; FULL=frozenset(AX); E=frozenset()
BL=sorted([frozenset(c) for r in range(4) for c in combinations(AX,r)],key=lambda a:(len(a),sorted(a)))
def bm(A,C):
    s=1; seq=[e for e in AX if e in A]+[e for e in AX if e in C]; arr=seq[:]
    for i in range(len(arr)):
        for j in range(len(arr)-1-i):
            if arr[j]>arr[j+1]: arr[j],arr[j+1]=arr[j+1],arr[j]; s=-s
    r=[]
    for e in arr:
        if r and r[-1]==e: r.pop()
        else: r.append(e)
    return s,frozenset(r)
def nm(A): return ''.join(str(i) for i in sorted(A)) or '1'

print("=== walk a loop in the group and collect the sign it returns ===")
loops={}
for L in range(2,6):
    for w in product(BL,repeat=L):
        s=1; cur=E
        for A in w: t,cur=bm(cur,A); s*=t
        if cur==E:
            loops.setdefault(L,{}).setdefault(s,0); loops[L][s]+=1
for L in sorted(loops): print(f"  words of length {L} closing to identity: {dict(sorted(loops[L].items()))}")

print("\n=== the elementary loop: go around a pair of anticommuting blades ===")
seen={}
for A in BL:
    for C in BL:
        s=1; cur=E
        for X in (A,C,A,C):
            t,cur=bm(cur,X); s*=t
        seen.setdefault((s,cur),0); seen[(s,cur)]+=1
for (s,cur),n in sorted(seen.items(),key=lambda kv:(-kv[1])):
    print(f"   sign {s:+d}  blade {nm(cur):>4}  -> {n} pairs")

print("\n=== now the real question: patch the carrier and measure the mismatch ===")
pairs=[]
seen2=set()
for A in BL:
    if A in seen2: continue
    pairs.append((A,FULL-A)); seen2|={A,FULL-A}
print(f"  patches (mirror pairs): {[(nm(a),nm(b)) for a,b in pairs]}")
for a,b in pairs:
    S=[a,b]; okp=False
    for bits in product([0,1],repeat=2):
        sg=dict(zip(S,[(-1)**x for x in bits]))
        prods=[(X,Y) for X in S for Y in S if bm(X,Y)[1] in sg]
        if all(sg[X]*sg[Y]*bm(X,Y)[0]==sg[bm(X,Y)[1]] for X,Y in prods): okp=True;break
    print(f"    patch ({nm(a)},{nm(b)}) closed under product: "
          f"{all(bm(X,Y)[1] in S for X in S for Y in S)}   coherent sign: {okp}")

print("\n=== transition between patches : the mismatch cocycle ===")
choice={}
for a,b in pairs:
    lo = a if len(a)<len(b) else b
    hi = b if lo is a else a
    choice[lo]=1; choice[hi]=1
mis={}
for A in BL:
    for C in BL:
        s,R=bm(A,C)
        v = choice[A]*choice[C]*s*choice[R]
        mis.setdefault(v,0); mis[v]+=1
print(f"  with the naive all-plus choice, product signs: {dict(sorted(mis.items()))}")
neg=[(nm(A),nm(C)) for A in BL for C in BL
     if choice[A]*choice[C]*bm(A,C)[0]*choice[bm(A,C)[1]]==-1]
print(f"  mismatching products: {len(neg)} of 64")
def pat(A):
    for i,(a,b) in enumerate(pairs):
        if A in (a,b): return i
byp={}
for A in BL:
    for C in BL:
        v=choice[A]*choice[C]*bm(A,C)[0]*choice[bm(A,C)[1]]
        byp.setdefault((pat(A),pat(C)),set()).add(v)
const=all(len(v)==1 for v in byp.values())
print(f"  mismatch depends only on which patches, not which member: {const}")
PY
```

**Output:**
```
=== walk a loop in the group and collect the sign it returns ===
  words of length 2 closing to identity: {-1: 4, 1: 4}
  words of length 3 closing to identity: {-1: 36, 1: 28}
  words of length 4 closing to identity: {-1: 272, 1: 240}
  words of length 5 closing to identity: {-1: 2080, 1: 2016}

=== the elementary loop: go around a pair of anticommuting blades ===
     A    C   ACA^-1C^-1 sign   returns to
   sign +1  blade    1  -> 32 pairs
   sign -1  blade    1  -> 32 pairs

=== now the real question: patch the carrier and measure the mismatch ===
  patches (mirror pairs): [('1', '012'), ('0', '12'), ('1', '02'), ('2', '01')]
    patch (1,012) closed under product: True   coherent sign: False
    patch (0,12) closed under product: False   coherent sign: True
    patch (1,02) closed under product: False   coherent sign: True
    patch (2,01) closed under product: False   coherent sign: True

=== transition between patches : the mismatch cocycle ===
  with the naive all-plus choice, product signs: {-1: 24, 1: 40}
  mismatching products: 24 of 64
  mismatch depends only on which patches, not which member: False
```

**อ่านผล:** commutator ACAC ปิดที่เอกลักษณ์เสมอ (64/64) แบ่ง 32/32 พอดี patch `(1,I₃)` ปิดแต่เลือก
เครื่องหมายสอดคล้องไม่ได้ อีกสาม patch ตรงข้าม — **ไม่มี patch ไหนเป็นทั้งสองอย่าง** และความไม่ตรงกัน
**ไม่ใช่ฟังก์ชันของคู่ patch** ⇒ **ไม่ใช่ cocycle** สมมติฐาน "twisted bundle" **ผิด ต้องถอน** สิ่งที่
เหลืออยู่จริง: commutator ปิดที่เอกลักษณ์เสมอ แบ่งครึ่งเป๊ะ — **ข้อมูลที่ทิ้งอยู่ที่การเดินวน ไม่ใช่
ตำแหน่ง** (ตรงกับ Axiom 2: t = |ℛ_events|)

---

## ระยะที่ 4 — ภาษาเหตุการณ์: การวนคืนเครื่องหมายอะไร

### ขั้น 10 — วงไหนคืนลบ และแยกอะไรได้บ้าง

```python
cd /home/claude && python3 - <<'PY'
"""Probe S0. Exact. No RNG. Verdicts computed.
Language change: stop asking WHAT is there, ask WHAT ACT reveals it.
The act: walk a closed loop. The reading: the sign it returns."""
from itertools import combinations, product
AX=[0,1,2]; FULL=frozenset(AX); E=frozenset()
BL=sorted([frozenset(c) for r in range(4) for c in combinations(AX,r)],key=lambda a:(len(a),sorted(a)))
def bm(A,C):
    s=1; seq=[e for e in AX if e in A]+[e for e in AX if e in C]; arr=seq[:]
    for i in range(len(arr)):
        for j in range(len(arr)-1-i):
            if arr[j]>arr[j+1]: arr[j],arr[j+1]=arr[j+1],arr[j]; s=-s
    r=[]
    for e in arr:
        if r and r[-1]==e: r.pop()
        else: r.append(e)
    return s,frozenset(r)
def beta(A,C): return ((len(A)*len(C))-len(A&C))%2
def nm(A): return ''.join(str(i) for i in sorted(A)) or '1'
def loop(w):
    s=1;cur=E
    for A in w: t,cur=bm(cur,A); s*=t
    return s,cur

print("=== WHICH loops come back negative? ===")
neg2=[(A,C) for A in BL for C in BL if loop((A,C,A,C))==(-1,E)]
print(f"  commutator loops A,C,A,C returning -1 : {len(neg2)} of 64")
b1=all(beta(A,C)==1 for A,C in neg2)
print(f"  every one of them is an anticommuting pair : {b1}")
pos2=[(A,C) for A in BL for C in BL if loop((A,C,A,C))==(1,E)]
b0=all(beta(A,C)==0 for A,C in pos2)
print(f"  every positive one is a commuting pair    : {b0}")
print(f"  => the loop sign IS beta, read as an ACT rather than a table: {b1 and b0}")

print("\n=== so give every level-k object its LOOP READING ===")
L4=[frozenset(c) for c in combinations(BL,4)]
def loopreading(S):
    inS=sum(1 for A,C in combinations(sorted(S,key=lambda t:(len(t),sorted(t))),2)
            if loop((A,C,A,C))[0]==-1)
    out=set(BL)-set(S)
    cross=sum(1 for A in S for C in out if loop((A,C,A,C))[0]==-1)
    return inS,cross
tab={}
for S in L4:
    tab.setdefault(loopreading(S),0); tab[loopreading(S)]+=1
print(f"  (negative loops inside, negative loops across) -> count")
for k,v in sorted(tab.items()): print(f"    {k} -> {v}")

print("\n=== the act that the counting layer CANNOT perform ===")
tri=[]
for A in BL:
    for C in BL:
        for D in BL:
            s,cur=loop((A,C,D))
            if cur==E: tri.append((A,C,D,s))
print(f"  closing triples: {len(tri)}")
byset={}
for A,C,D,s in tri:
    key=frozenset([A,C,D]) if len({A,C,D})==3 else None
    if key: byset.setdefault(key,set()).add(s)
amb=[k for k,v in byset.items() if len(v)>1]
print(f"  distinct 3-element sets that close: {len(byset)}")
print(f"  of these, sets whose sign DEPENDS on the order walked: {len(amb)}")
print(f"  fraction order-dependent: {len(amb)}/{len(byset)}")

print("\n=== does the loop reading separate what the old invariants could not? ===")
def a_in(S): return sum(1 for X,Y in combinations(sorted(S,key=lambda t:(len(t),sorted(t))),2) if beta(X,Y))
def qcut(S):
    Sc=set(BL)-set(S); return sum(1 for X in S for Y in Sc if beta(X,Y))
def delta(S):
    Sc=frozenset(set(BL)-set(S)); return a_in(S)-a_in(Sc)
old={}; new={}
for S in L4:
    old.setdefault((qcut(S),abs(delta(S))),set()).add(S)
    new.setdefault((qcut(S),abs(delta(S)))+loopreading(S),set()).add(S)
print(f"  classes under (q,|D|)            : {len(old)}")
print(f"  classes under (q,|D|)+loop reading: {len(new)}")
print(f"  the loop reading adds nothing new : {len(new)==len(old)}")
PY
```

**Output:**
```
=== WHICH loops come back negative? ===
  commutator loops A,C,A,C returning -1 : 32 of 64
  every one of them is an anticommuting pair : False
  every positive one is a commuting pair    : False
  => the loop sign IS beta, read as an ACT rather than a table: False

=== so give every level-k object its LOOP READING ===
  (negative loops inside, negative loops across) -> count
    (2, 12) -> 6
    (3, 10) -> 32
    (4, 8) -> 30
    (6, 4) -> 2

=== the act that the counting layer CANNOT perform ===
  closing triples: 64
  distinct 3-element sets that close: 7
  of these, sets whose sign DEPENDS on the order walked: 4
  fraction order-dependent: 4/7

=== does the loop reading separate what the old invariants could not? ===
  classes under (q,|D|)            : 4
  classes under (q,|D|)+loop reading: 8
  the loop reading adds nothing new : False
```

**อ่านผล:** สมมติฐาน loop sign = β **ตาย** (e_A²=±1 ตาม q ทำให้ ACAC = ±A²C² — เครื่องหมายของการวน
คือ **β ผสม q**) การอ่านแบบวนแยกได้ 8 คลาสเทียบเดิม 4 — เพิ่มความละเอียดจริง วงสามตัวปิดได้ 7 แบบ
**4 ใน 7** เครื่องหมายขึ้นกับลำดับที่เดิน — ชั้น Boolean เห็นแค่ว่า "มันปิด" มองไม่เห็นว่าเส้นทางสำคัญ

---

## ระยะที่ 5 — เก็บของยิบย่อย: ที่มาของ 14, คลาส 2 ตัว, วงสามตัว 7 แบบ

### ขั้น 11 — Collect the small gifts

```python
cd /home/claude && python3 - <<'PY'
"""Probe S0. Exact. No RNG. Verdicts computed. Stay in the language of ACTS."""
from itertools import combinations, product
AX=[0,1,2]; FULL=frozenset(AX); E=frozenset()
BL=sorted([frozenset(c) for r in range(4) for c in combinations(AX,r)],key=lambda a:(len(a),sorted(a)))
def bm(A,C):
    s=1; seq=[e for e in AX if e in A]+[e for e in AX if e in C]; arr=seq[:]
    for i in range(len(arr)):
        for j in range(len(arr)-1-i):
            if arr[j]>arr[j+1]: arr[j],arr[j+1]=arr[j+1],arr[j]; s=-s
    r=[]
    for e in arr:
        if r and r[-1]==e: r.pop()
        else: r.append(e)
    return s,frozenset(r)
def beta(A,C): return ((len(A)*len(C))-len(A&C))%2
def q(A): return (len(A)*(len(A)-1)//2)%2
def nm(A): return ''.join(str(i) for i in sorted(A)) or '1'
def lp(A,C):
    s=1;cur=E
    for X in (A,C,A,C): t,cur=bm(cur,X); s*=t
    return s
NEG={(A,C) for A in BL for C in BL if lp(A,C)==-1}

print("=== gift 1: where does the constant 14 come from? ===")
tot=len(NEG)
print(f"  total negative loops over all ordered pairs : {tot}")
print(f"  per blade, negative loops it takes part in :")
per={A:sum(1 for C in BL if (A,C) in NEG) for A in BL}
for A in BL: print(f"    {nm(A):>4} : {per[A]}   q={q(A)}  grade={len(A)}")
vals=sorted(set(per.values()))
print(f"  distinct values : {vals}")
print(f"  sum over blades = {sum(per.values())} = 2 x (unordered negative loops) "
      f"-> unordered count {sum(per.values())//2}")
S=frozenset([E,frozenset([0]),frozenset([1,2]),FULL])
ins=sum(1 for X,Y in combinations(sorted(S,key=lambda t:(len(t),sorted(t))),2) if (X,Y) in NEG)
out=set(BL)-set(S)
crs=sum(1 for X in S for Y in out if (X,Y) in NEG)
print(f"    S={[nm(A) for A in sorted(S,key=lambda t:(len(t),sorted(t)))]}  inside={ins} cross={crs} sum={ins+crs}")
print(f"    sum of per over members = {sum(per[A] for A in S)}  -> equals inside*2+cross : "
      f"{sum(per[A] for A in S)==2*ins+crs}")

print("\n=== gift 2: who are the 2 objects in the smallest class? ===")
L4=[frozenset(c) for c in combinations(BL,4)]
def rd(S):
    ins=sum(1 for X,Y in combinations(sorted(S,key=lambda t:(len(t),sorted(t))),2) if (X,Y) in NEG)
    out=set(BL)-set(S)
    crs=sum(1 for X in S for Y in out if (X,Y) in NEG)
    return ins,crs
small=[S for S in L4 if rd(S)==(6,4)]
for S in small:
    print(f"    {[nm(A) for A in sorted(S,key=lambda t:(len(t),sorted(t)))]}"
          f"  grades {sorted(len(A) for A in S)}  q-values {sorted(q(A) for A in S)}")
print(f"  are they complements of each other : "
      f"{frozenset(set(BL)-set(small[0]))==small[1] if len(small)==2 else 'n/a'}")

print("\n=== gift 3: the 7 closing triples, and which 4 are order-dependent ===")
byset={}
for A in BL:
    for C in BL:
        for D in BL:
            s=1;cur=E
            for X in (A,C,D): t,cur=bm(cur,X); s*=t
            if cur==E and len({A,C,D})==3:
                byset.setdefault(frozenset([A,C,D]),set()).add(s)
for k,v in sorted(byset.items(),key=lambda kv:sorted(map(nm,kv[0]))):
    dep = len(v)>1
    print(f"    {sorted(map(nm,k))}  signs {sorted(v)}  order-dependent {dep}"
          f"   anticommuting pairs {sum(1 for X,Y in combinations(sorted(k,key=lambda t:(len(t),sorted(t))),2) if beta(X,Y))}")

print("\n=== gift 4: is order-dependence of a triple == it containing an anticommuting pair? ===")
dep={k for k,v in byset.items() if len(v)>1}
hasanti={k for k in byset if any(beta(X,Y) for X,Y in combinations(sorted(k,key=lambda t:(len(t),sorted(t))),2))}
print(f"  order-dependent triples : {len(dep)}   triples with an anticommuting pair : {len(hasanti)}")
print(f"  same set : {dep==hasanti}")
PY
```

**Output:**
```
=== gift 1: where does the constant 14 come from? ===
  total negative loops over all ordered pairs : 32
  per blade, negative loops it takes part in :
       1 : 4   q=0  grade=0
       0 : 4   q=0  grade=1
       1 : 4   q=0  grade=1
       2 : 4   q=0  grade=1
      01 : 4   q=1  grade=2
      02 : 4   q=1  grade=2
      12 : 4   q=1  grade=2
     012 : 4   q=1  grade=3
  distinct values : [4]
  sum over blades = 32 = 2 x (unordered negative loops) -> unordered count 16
    S=['1', '0', '12', '012']  inside=4 cross=8 sum=12
    sum of per over members = 16  -> equals inside*2+cross : True

=== gift 2: who are the 2 objects in the smallest class? ===
    ['1', '01', '02', '12']  grades [0, 2, 2, 2]  q-values [0, 1, 1, 1]
    ['0', '1', '2', '012']  grades [1, 1, 1, 3]  q-values [0, 0, 0, 1]
  are they complements of each other : True

=== gift 3: the 7 closing triples, and which 4 are order-dependent ===
    ['0', '01', '1']  signs [-1, 1]  order-dependent True   anticommuting pairs 3
    ['0', '012', '12']  signs [-1]  order-dependent False   anticommuting pairs 0
    ['0', '02', '2']  signs [-1, 1]  order-dependent True   anticommuting pairs 3
    ['01', '012', '2']  signs [-1]  order-dependent False   anticommuting pairs 0
    ['01', '02', '12']  signs [-1, 1]  order-dependent True   anticommuting pairs 3
    ['012', '02', '1']  signs [1]  order-dependent False   anticommuting pairs 0
    ['1', '12', '2']  signs [-1, 1]  order-dependent True   anticommuting pairs 3

=== gift 4: is order-dependence of a triple == it containing an anticommuting pair? ===
  order-dependent triples : 4   triples with an anticommuting pair : 4
  same set : True
```

**สถานะรวม:**

| ข้อ | ระดับ |
|---|---|
| per blade = 4 คงที่ทุกตัว | Exact |
| 14 เป็น conservation | ถอน — เป็นผลของ per=4 |
| คลาสเล็กสุด = Cl⁺/Cl⁻ คู่เติมเต็ม | Exact — parity โผล่เอง |
| วงสามตัวมี anticommuting pair 0 หรือ 3 เท่านั้น | Exact |
| order-dependent ⟺ มีคู่ anticommute | Exact ที่ระดับวงสามตัว |

---

## ระยะที่ 6 — ขยายกฎ: จริงทุกความยาววงหรือแค่ 3

### ขั้น 12 — Test whether the order-dependence law holds at every loop length

```python
cd /home/claude && python3 - <<'PY'
"""Probe S0. Exact. No RNG. Verdicts computed.
Does 'path matters' <=> 'the loop contains an anticommuting pair' hold at
EVERY loop length, or only at 3?"""
from itertools import combinations, permutations
AX=[0,1,2]; FULL=frozenset(AX); E=frozenset()
BL=sorted([frozenset(c) for r in range(4) for c in combinations(AX,r)],key=lambda a:(len(a),sorted(a)))
def bm(A,C):
    s=1; seq=[e for e in AX if e in A]+[e for e in AX if e in C]; arr=seq[:]
    for i in range(len(arr)):
        for j in range(len(arr)-1-i):
            if arr[j]>arr[j+1]: arr[j],arr[j+1]=arr[j+1],arr[j]; s=-s
    r=[]
    for e in arr:
        if r and r[-1]==e: r.pop()
        else: r.append(e)
    return s,frozenset(r)
def beta(A,C): return ((len(A)*len(C))-len(A&C))%2
def nm(A): return ''.join(str(i) for i in sorted(A)) or '1'
def walk(w):
    s=1;cur=E
    for A in w: t,cur=bm(cur,A); s*=t
    return s,cur

print(f"{'k':>2} {'closing k-sets':>15} {'order-dep':>10} {'has anti-pair':>14} {'same set':>9}")
for k in range(2,7):
    closing={}
    for S in combinations(BL,k):
        signs={walk(p)[0] for p in permutations(S) if walk(p)[1]==E}
        allclose=all(walk(p)[1]==E for p in permutations(S))
        if allclose and signs:
            closing[frozenset(S)]=signs
    dep={s for s,v in closing.items() if len(v)>1}
    anti={s for s in closing
          if any(beta(X,Y) for X,Y in combinations(sorted(s,key=lambda t:(len(t),sorted(t))),2))}
    print(f"{k:>2} {len(closing):>15} {len(dep):>10} {len(anti):>14} {str(dep==anti):>9}")

print("\n=== the refined law: is order-dependence = PARITY of anti-pairs? ===")
for k in range(2,7):
    closing={}
    for S in combinations(BL,k):
        if all(walk(p)[1]==E for p in permutations(S)):
            closing[frozenset(S)]={walk(p)[0] for p in permutations(S)}
    rows={}
    for s,v in closing.items():
        na=sum(1 for X,Y in combinations(sorted(s,key=lambda t:(len(t),sorted(t))),2) if beta(X,Y))
        rows.setdefault(na,set()).add(len(v))
    print(f"  k={k}: #anti-pairs -> {{sizes of sign-set}} : "
          f"{ {a:sorted(b) for a,b in sorted(rows.items())} }")
PY
```

**Output:**
```
 k  closing k-sets  order-dep  has anti-pair  same set
 2               0          0              0      True
 3               7          4              4      True
 4              14         11             11      True
 5               7          7              7      True
 6               0          0              0      True

=== the refined law: is order-dependence = PARITY of anti-pairs? ===
  k=2: #anti-pairs -> {sizes of sign-set} : {}
  k=3: #anti-pairs -> {sizes of sign-set} : {0: [1], 3: [2]}
  k=4: #anti-pairs -> {sizes of sign-set} : {0: [1], 3: [2], 4: [2]}
  k=5: #anti-pairs -> {sizes of sign-set} : {3: [2], 4: [2]}
  k=6: #anti-pairs -> {sizes of sign-set} : {}
```

**อ่านผล:** จริงทุกความยาว — same set: True ทั้งห้าแถว **กฎ: เส้นทางสำคัญ ⟺ ในวงมีคู่ที่สลับที่
ไม่ได้อย่างน้อยหนึ่งคู่** ของแถม: จำนวนคู่ anticommute ในวงปิดได้มีแค่ **0, 3, 4** เท่านั้น
(quantized) จำนวนวงตามความยาว **7, 14, 7** สมมาตรรอบ k=4 ไม่มีวงปิดที่ k=2, k=6

**เปิดต่อ:** 7+14+7 = 28 = C(8,2) พอดี — บังเอิญหรือไม่ ตั้ง kill ไว้ก่อน

### ขั้น 13 — ตรวจ 28 = C(8,2)

```python
cd /home/claude && timeout 300 python3 - <<'PY'
from itertools import combinations
from functools import reduce
print("A set closes in every order  <=>  XOR of its members = 0.")
print("So closing sets = nonzero-size subsets of Z_2^d summing to 0 = codewords")
print("of the [n, n-d] dual Hamming-type code.  Count is computable in closed form.\n")
print(f"{'d':>2} {'n':>4} {'closing sets (size>=2)':>23} {'C(n,2)':>8} {'equal':>6}")
for d in (2,3,4,5,6):
    n=2**d
    total=2**n//2**d
    closing=total-2
    print(f"{d:>2} {n:>4} {closing:>23} {n*(n-1)//2:>8} {str(closing==n*(n-1)//2):>6}")
print("\nverify d=3 by brute force:")
BL=[frozenset(c) for r in range(4) for c in combinations([0,1,2],r)]
E=frozenset()
c=sum(1 for k in range(2,9) for S in combinations(BL,k)
      if reduce(lambda a,b:a^b,S,E)==E)
print(f"  brute force d=3 : {c}   closed form : {2**8//2**3-2}   C(8,2) : {8*7//2}")
print("\n=== so what were the '7,14,7 = 28' I counted earlier? ===")
byl={k:sum(1 for S in combinations(BL,k) if reduce(lambda a,b:a^b,S,E)==E) for k in range(2,9)}
print(f"  by length, ALL closing sets : {byl}")
print(f"  total {sum(byl.values())}")
PY
```

**Output:**
```
A set closes in every order  <=>  XOR of its members = 0.
So closing sets = nonzero-size subsets of Z_2^d summing to 0 = codewords
of the [n, n-d] dual Hamming-type code.  Count is computable in closed form.

 d    n  closing sets (size>=2)   C(n,2)  equal
 2    4                       2        6  False
 3    8                      30       28  False
 4   16                    4094      120  False
 5   32               134217726      496  False
 6   64      288230376151711742     2016  False

verify d=3 by brute force:
  brute force d=3 : 30   closed form : 30   C(8,2) : 28

=== so what were the '7,14,7 = 28' I counted earlier? ===
  by length, ALL closing sets : {2: 0, 3: 7, 4: 14, 5: 7, 6: 0, 7: 1, 8: 1}
  total 30
```

**อ่านผล:** **จำนวนจริงคือ 30 ไม่ใช่ 28** — เดิมนับผิดเพราะจำกัดช่วง k=2–6 ขาด k=7 (1) และ k=8 (1)
ไป **KILL-C1 ปิดตัวเอง** ไม่มีอะไรให้เชื่อมกับ C(8,2) แต่ได้สูตรปิดแทน: `#{วงปิด} = 2^(n−d) − 2`

### ขั้น 14 — ทำไม k=6 ถึงว่าง

```python
cd /home/claude && timeout 300 python3 - <<'PY'
"""Probe S0. Exact. No RNG. Verdicts computed.
Why is there no closing set of size 6 (and none of size 2)?"""
from itertools import combinations
from functools import reduce
E=frozenset()
def build(d):
    AX=list(range(d))
    return sorted([frozenset(c) for r in range(d+1) for c in combinations(AX,r)],
                  key=lambda a:(len(a),sorted(a)))
def prof(d):
    BL=build(d); n=len(BL)
    return {k:sum(1 for S in combinations(BL,k) if reduce(lambda a,b:a^b,S,E)==E)
            for k in range(0,n+1)}

print("=== the full profile at d=2,3,4 (closing sets by size) ===")
for d in (2,3,4):
    p=prof(d); n=2**d
    print(f"  d={d} n={n}: { {k:v for k,v in p.items() if v} }   total(size>=2) {sum(v for k,v in p.items() if k>=2)}")

print("\n=== complement symmetry, computed ===")
for d in (2,3,4):
    p=prof(d); n=2**d
    sym=all(p[k]==p[n-k] for k in range(n+1))
    print(f"  d={d}: p[k] == p[n-k] for all k : {sym}")

print("\n=== so why is k=6 empty?  it is the mirror of k=2 ===")
for d in (2,3,4):
    p=prof(d); n=2**d
    print(f"  d={d}: p[2]={p[2]}  p[n-2]={p[n-2]}  both zero: {p[2]==0==p[n-2]}")

print("\n=== closed form check: sum over all k ===")
for d in (2,3,4):
    p=prof(d); n=2**d
    tot=sum(p.values())
    print(f"  d={d}: sum over all k = {tot}   2^(n-d) = {2**(n-d)}   equal: {tot==2**(n-d)}")

print("\n=== ratio to C(n,k) at d=3 ===")
from math import comb
p=prof(3); n=8
print(f"  d=3 measured : {[p[k] for k in range(n+1)]}")
print(f"  C(8,k)       : {[comb(8,k) for k in range(9)]}")
print(f"  ratio        : {[round(p[k]/comb(8,k),4) if comb(8,k) else None for k in range(9)]}")
PY
```

**Output:**
```
=== the full profile at d=2,3,4 (closing sets by size) ===
  d=2 n=4: {0: 1, 1: 1, 3: 1, 4: 1}   total(size>=2) 2
  d=3 n=8: {0: 1, 1: 1, 3: 7, 4: 14, 5: 7, 7: 1, 8: 1}   total(size>=2) 30
  d=4 n=16: {0: 1, 1: 1, 3: 35, 4: 140, 5: 273, 6: 448, 7: 715, 8: 870, 9: 715, 10: 448, 11: 273, 12: 140, 13: 35, 15: 1, 16: 1}   total(size>=2) 4094

=== complement symmetry, computed ===
  d=2: p[k] == p[n-k] for all k : True
  d=3: p[k] == p[n-k] for all k : True
  d=4: p[k] == p[n-k] for all k : True

=== so why is k=6 empty?  it is the mirror of k=2 ===
  d=2: p[2]=0  p[n-2]=0  both zero: True
  d=3: p[2]=0  p[n-2]=0  both zero: True
  d=4: p[2]=0  p[n-2]=0  both zero: True

=== closed form check: sum over all k ===
  d=2: sum over all k = 4   2^(n-d) = 4   equal: True
  d=3: sum over all k = 32   2^(n-d) = 32   equal: True
  d=4: sum over all k = 4096   2^(n-d) = 4096   equal: True

=== ratio to C(n,k) at d=3 ===
  d=3 measured : [1, 1, 0, 7, 14, 7, 0, 1, 1]
  C(8,k)       : [1, 8, 28, 56, 70, 56, 28, 8, 1]
  ratio        : [1.0, 0.125, 0.0, 0.125, 0.2, 0.125, 0.0, 0.125, 1.0]
```

**อ่านผล:** ปิด ⟺ XOR=0 และ XOR ของ blade ทั้งหมด = 0 เสมอ ⇒ S ปิด ⟺ ส่วนเติมเต็มปิด ⇒
`p[k]=p[n−k]` ทุก d **p[2]=0 เพราะ A XOR C=0 บังคับ A=C** (blade ต่างกันปิดกันไม่ได้) ⇒
`p[6]=p[8−2]=p[2]=0` — **ช่องว่างที่ k=6 คือเงาของ k=2 ไม่ใช่ปรากฏการณ์แยก** ratio
`p[k]/C(8,k)` = 1/8 ทุกที่ ยกเว้น k=4 ที่ให้ **1/5**

---

## ระยะที่ 7 — ระดับกลางหนากว่าฐาน: สัญญาณของ selector

### ขั้น 15 — Test whether the middle-level thickness is a d=3 property or general

```python
cd /home/claude && timeout 400 python3 - <<'PY'
"""Probe S0. Exact. No RNG. Verdicts computed.
Is 'the middle level is thicker than 1/n' a property of d=3, or of every d?
KILL-M1 if p[n/2]/C(n,n/2) = 1/n at some d, the middle is NOT thick there.
KILL-M2 the excess must be computed, never called coincidence (PWA-23)."""
from math import comb
from itertools import combinations
from functools import reduce
E=frozenset()
def prof_exact(d):
    AX=list(range(d))
    BL=sorted([frozenset(c) for r in range(d+1) for c in combinations(AX,r)],
              key=lambda a:(len(a),sorted(a)))
    n=len(BL)
    return {k:sum(1 for S in combinations(BL,k) if reduce(lambda a,b:a^b,S,E)==E)
            for k in range(n+1)}, n

def prof_char(d):
    n=2**d
    BL=[frozenset(c) for r in range(d+1) for c in combinations(range(d),r)]
    out=[0]*(n+1)
    for chi in range(n):
        C=frozenset(i for i in range(d) if (chi>>i)&1)
        plus=sum(1 for A in BL if len(A&C)%2==0)
        minus=n-plus
        poly=[0]*(n+1); poly[0]=1
        for _ in range(plus):
            poly=[(poly[i]+(poly[i-1] if i else 0)) for i in range(n+1)]
        for _ in range(minus):
            poly=[(poly[i]-(poly[i-1] if i else 0)) for i in range(n+1)]
        for k in range(n+1): out[k]+=poly[k]
    return [v//n for v in out]

print("=== verify the character formula against brute force ===")
for d in (2,3):
    p,n=prof_exact(d); c=prof_char(d)
    print(f"  d={d} match : {[p[k] for k in range(n+1)]==c}")

print("\n=== the middle level, across d ===")
print(f"{'d':>2} {'n':>5} {'p[n/2]':>22} {'C(n,n/2)':>22} {'ratio':>12} {'1/n':>10} {'excess x':>9}")
for d in (2,3,4,5,6):
    n=2**d; c=prof_char(d); k=n//2
    r=c[k]/comb(n,k); base=1/n
    print(f"{d:>2} {n:>5} {c[k]:>22} {comb(n,k):>22} {r:>12.8f} {base:>10.6f} {r/base:>9.4f}")

print("\n=== and the OFF-middle levels, to see if 1/n really holds there ===")
for d in (3,4,5):
    n=2**d; c=prof_char(d)
    rs=[]
    for k in range(1,n):
        if comb(n,k): rs.append((k, c[k]/comb(n,k)*n))
    uniq=sorted({round(v,6) for _,v in rs})
    print(f"  d={d}: ratio-to-(1/n) values across k=1..n-1 : {uniq[:6]}{' ...' if len(uniq)>6 else ''}")
    mid=[v for k,v in rs if k==n//2]
    print(f"        at k=n/2 : {mid[0]:.6f}   is it the maximum : "
          f"{abs(mid[0]-max(v for _,v in rs))<1e-9}")
PY
```

**Output:**
```
=== verify the character formula against brute force ===
  d=2 match : True
  d=3 match : True

=== the middle level, across d ===
 d     n                 p[n/2]               C(n,n/2)        ratio        1/n  excess x
 2     4                      0                      6   0.00000000   0.250000    0.0000
 3     8                     14                     70   0.20000000   0.125000    1.6000
 4    16                    870                  12870   0.06759907   0.062500    1.0816
 5    32               18796230              601080390   0.03127074   0.031250    1.0007
 6    64      28634752793916486    1832624140942590534   0.01562500   0.015625    1.0000

=== and the OFF-middle levels, to see if 1/n really holds there ===
  d=3: ratio-to-(1/n) values across k=1..n-1 : [0.0, 1.0, 1.6]
        at k=n/2 : 1.600000   is it the maximum : True
  d=4: ratio-to-(1/n) values across k=1..n-1 : [0.0, 0.895105, 1.0, 1.081585, 1.230769]
        at k=n/2 : 1.081585   is it the maximum : False
  d=5: ratio-to-(1/n) values across k=1..n-1 : [0.0, 0.980843, 0.997901, 0.999248, 1.0, 1.000664] ...
        at k=n/2 : 1.000664   is it the maximum : False
```

**อ่านผล:** excess ลู่เข้าสู่ 1 อย่างรวดเร็ว (d=3: +60%, d=4: +8%, d=5: +0.07%, d=6: หายไป) และ
**ระดับกลางเป็นค่าสูงสุดเฉพาะที่ d=3** เท่านั้น — ลายเซ็นของ selector: ต่ำที่ d=2 (ศูนย์), พุ่งสูงสุด
ที่ d=3, ลู่กลับสู่ฐานตั้งแต่ d=4 ไม่กลับมาอีก รูปเดียวกับ COR-ZC197-01 และ THM-ZC199-05
`p[n/2]/C(n,n/2) = 1/5 = 1/n_m` **ที่ d_s=3** — ค่าตรงกัน **fenced** (ยังไม่มี map, DEF-RN07)

### ขั้น 16 — Brute-force verify the character formula at d=4

```python
cd /home/claude && timeout 500 python3 - <<'PY'
from math import comb
from itertools import combinations
from functools import reduce
E=frozenset()
def prof_char(d):
    n=2**d
    BL=[frozenset(c) for r in range(d+1) for c in combinations(range(d),r)]
    out=[0]*(n+1)
    for chi in range(n):
        C=frozenset(i for i in range(d) if (chi>>i)&1)
        plus=sum(1 for A in BL if len(A&C)%2==0); minus=n-plus
        poly=[0]*(n+1); poly[0]=1
        for _ in range(plus): poly=[(poly[i]+(poly[i-1] if i else 0)) for i in range(n+1)]
        for _ in range(minus): poly=[(poly[i]-(poly[i-1] if i else 0)) for i in range(n+1)]
        for k in range(n+1): out[k]+=poly[k]
    return [v//n for v in out]
AX=list(range(4))
BL=sorted([frozenset(c) for r in range(5) for c in combinations(AX,r)],key=lambda a:(len(a),sorted(a)))
mid=sum(1 for S in combinations(BL,8) if reduce(lambda a,b:a^b,S,E)==E)
c=prof_char(4)
print(f"d=4 middle: brute force {mid}   character formula {c[8]}   match {mid==c[8]}")
k3=sum(1 for S in combinations(BL,3) if reduce(lambda a,b:a^b,S,E)==E)
print(f"d=4 k=3   : brute force {k3}   character formula {c[3]}   match {k3==c[3]}")
print(f"d=4 full profile (char) : {[c[k] for k in range(17) if c[k]]}")
PY
```

**Output:**
```
d=4 middle: brute force 870   character formula 870   match True
d=4 k=3   : brute force 35    character formula 35    match True
d=4 full profile (char) : [1, 1, 35, 140, 273, 448, 715, 870, 715, 448, 273, 140, 35, 1, 1]
```

**สรุป:** สูตรผ่าน brute force ที่ d=4 ทั้งระดับกลาง (870) และ k=3 (35) — **เขียนได้**

---

## ระยะที่ 8 — เขียนและคอมไพล์ ZC202

### ขั้น 17 — Write and compile ZC202

**ผล:** *ZC202 — The Thickness of the Middle Floor* — 12 หน้า คอมไพล์สะอาด 0/0/0/0/0/0 (XeLaTeX)
ครั้งเดียวผ่าน พร้อม companion probe `zc202_profile_probe.py` ที่ตรวจสูตรถึง d=4

สามข้อกำหนดก่อนเขียนที่ทำครบ: (1) ส่วน "การเดินทาง" เจ็ดสเต็ปตามรอยเท้าจริง รวมสเต็ปผิดสองอันไว้ใน
ที่ของมัน (Step 5 = การนับผิด 28, NOT-ZC202-02 = มัดบิดที่ถอน) ไม่ลบทิ้ง (2) Exact ทุกค่าบันทึกใน
Master Status Table + Atomic Registry มีป้ายระดับกำกับทุกตัว (3) ส่วน "What this paper does, in its
own terms" ก่อน แล้วกักการเทียบภายนอก (เช่น MUB) ไว้ในกล่อง Correspondence Note ท้ายเปเปอร์

**แกนของเปเปอร์:** `p[n/2]/C(n,n/2)/(1/n) = 0, 8/5, 1.08, 1.0007, 1.0000 (d=2,3,4,5,6)` — เปิด
**GAP-ZC202-01** ถามว่าสามลายเซ็น selector (COR-ZC197-01, THM-ZC199-05, ZC202) รากเดียวกันหรือไม่
`1/5=1/n_m` **fenced** สายฟิสิกส์ห้าเปเปอร์: `ZC199 → ZC200 → ZC201 → ZC202` เริ่มจากคำถามเดียว
"ชั้นนับทิ้งอะไร" รากแตกแขนงลงลึกทุกครั้ง

*หมายเหตุ: หยุดที่จุดนี้ตามที่สั่ง — เนื้อหาการตรวจสอบ τ/σ/S₃ และ Klein group ที่เกิดหลัง ZC202
คอมไพล์เสร็จ ไม่รวมอยู่ในบันทึกฉบับนี้*

---

## ข้อสังเกตเสริม — สิ่งที่ผมตรวจสอบซ้ำเองและพบเพิ่มเติม

ผมรันโค้ดของบางขั้นซ้ำเพื่อยืนยันตัวเลขก่อนเขียนหัวข้อนี้ (ไม่ใช่แค่คัดลอกจากบทสนทนา) พบสามข้อที่
**ไม่ปรากฏเป็นข้อสังเกตในต้นฉบับ** — รายงานตามระดับความมั่นใจ ไม่ได้ตั้งชื่อหรือสรุปเกินสิ่งที่ตรวจแล้ว
(ตาม PWA-23 / DEF-RN07: ค่าเท่ากันไม่ใช่ map จนกว่าจะพิสูจน์)

**1. คำกล่าว "ในวง+ข้ามวง = 14 คงที่ทุกแถว" ในขั้น 10 คลาดเคลื่อน — ปริมาณที่คงที่จริงคือ `2×inside+cross = 16`**

ตารางในขั้น 10 คือ `(2,12)→6, (3,10)→32, (4,8)→30, (6,4)→2` ผมลองบวกตรงๆ: `2+12=14`,
`3+10=13`, `4+8=12`, `6+4=10` — **ไม่คงที่** สิ่งที่คงที่จริงคือ `2×inside + cross`:
`2×2+12=16`, `2×3+10=16`, `2×4+8=16`, `2×6+4=16` — **เท่ากับ 16 ทุกแถวพอดี** ซึ่งตรงกับสูตรที่
"gift 1" (ขั้น 11) พิสูจน์ไว้แล้วว่า `Σper = 2×inside+cross` และ `per=4` คงที่ทุก blade (4 blade ×
4 = 16) ⇒ **16 ไม่ใช่ 14 คือค่าคงที่จริงของปริมาณนี้** คำว่า "14" ที่ปรากฏในบทสนทนาต้นฉบับตรงนั้น
น่าจะเป็นการมองแถวแรกเพียงแถวเดียว (2+12=14) แล้วเข้าใจว่าเป็นค่าคงที่ของทุกแถว — ควรแก้ไขถ้าจะอ้างอิง
ตัวเลขนี้ต่อในเปเปอร์หรือรีจิสทรี (Exact, ตรวจซ้ำแล้ว)

**2. ผลรวมสามพจน์กลางของโปรไฟล์ (p[3]+p[4]+p[5] = 7+14+7 = 28) เท่ากับ C(8,2) พอดี — แต่ไม่ใช่กฎทั่วไปข้าม d**

ขั้น 13 ฆ่าข้อเสนอที่ว่า *ผลรวมทั้งหมด* ของวงปิด (30) เท่ากับ C(8,2) (28) ไปแล้ว — ถูกต้อง แต่ไม่มีใคร
ตรวจว่า **ผลรวมเฉพาะสามพจน์กลาง** (k=3,4,5 ที่ n=8) เท่ากับ C(8,2) หรือไม่ ผมตรวจแล้วพบว่า **เท่ากัน
พอดี (28=28)** แต่ทดสอบข้าม d แล้วไม่ใช่กฎทั่วไป: ที่ d=2 (`p[1]+p[2]+p[3]=1+0+1=2` เทียบ C(4,2)=6,
ไม่เท่า) และที่ d=4 (`p[7]+p[8]+p[9]=715+870+715=2300` เทียบ C(16,2)=120, ไม่เท่า) — **ตรงเฉพาะ d=3
เท่านั้น เหมือนกับ excess ratio ที่ ZC202 ค้นพบแล้ว (peak เฉพาะ d=3)** อาจเป็นแค่ผลพลอยได้ของ excess
ที่ ZC202 พิสูจน์อยู่แล้ว ไม่ใช่ของขวัญใหม่ที่เป็นอิสระ — แต่เป็นการยืนยันเชิงตัวเลขอีกทางว่าการ "บังเอิญ"
ตรงกับ C(8,2) ที่ถูกฆ่าไปในขั้น 13 นั้น ยังมีเศษเสี้ยวที่จริงอยู่ที่ระดับพจน์กลางสามพจน์ ไม่ใช่ทั้งก้อน
สถานะ: **Exact ที่ d=3, ทดสอบแล้วไม่ generalize ข้าม d — Candidate ที่อ่อน อาจไม่คุ้มเปิดเป็น GAP ใหม่
เพราะน่าจะอธิบายได้จาก excess ที่มีอยู่แล้ว แต่ยังไม่ได้พิสูจน์ว่าเป็นผลสืบเนื่องโดยตรง**

**3. ตัวเลข "2" ที่ปรากฏซ้ำหลายจุดในเซสชันนี้ อ้างถึงวัตถุคนละชนิดกันทุกครั้ง — ควรระวังไม่ให้ปนกัน**

ไล่ตลอดเซสชัน เลข 2 โผล่เป็นขนาดสูงสุด/เล็กสุดอย่างน้อยสี่ครั้งจากวัตถุที่**ต่างกัน**:
(a) ขั้น 1 — radical size = 2 (คือ `{1, I₃}` จุดศูนย์กลางของ β)
(b) ขั้น 4 — จุดตัดร่วมของ T₀,T₁,T₂ = 2 (จุดศูนย์กลางตัวเดียวกับ (a) แต่มาจากคำถามคนละข้อ)
(c) ขั้น 8 — เซตปิดใหญ่สุดที่ยกเครื่องหมายกลับได้สอดคล้อง = ขนาด 2 (`{1,e_x}` — **ไม่ใช่จุดศูนย์กลาง**
เพราะ `e_x` มีเกรด 1)
(d) ขั้น 10/11 — คลาสเล็กสุดของ loop-reading = 2 ตัว (`Cl⁺` กับ `Cl⁻` — เป็นเซต **ขนาด 4 สองเซต** ไม่ใช่
blade 2 ตัว คนละชนิดของวัตถุกับ (a)-(c) โดยสิ้นเชิง)

(a) และ (b) เป็นวัตถุเดียวกันจริง (จุดศูนย์กลาง `{1,I₃}`) แต่ (c) และ (d) เป็นวัตถุคนละชนิดที่บังเอิญมี
ขนาด/จำนวนสมาชิก = 2 เหมือนกัน ไม่มีหลักฐานว่าเชื่อมกัน — นี่คือกับดักแบบเดียวกับ signature-blind ที่
เซสชันเจอเองในขั้น 5 (เลข 3 ที่มาจากคนละสูตร) เพียงแต่ยังไม่มีใครตรวจ เขียนไว้เป็นข้อควรระวังสำหรับ
สเต็ปถัดไป ถ้าจะอ้างอิง "ขนาด 2" ที่ไหนก็ตาม ควรระบุว่าเป็น (a)/(b) จุดศูนย์กลาง หรือ (c) patch หรือ
(d) parity-class ให้ชัดเสมอ — ไม่ควร weld เข้าด้วยกันโดยไม่มีแผนที่ (DEF-RN07)

*ทั้งสามข้อนี้เป็นข้อสังเกตของผม ไม่ใช่ผลจาก AI ภายนอกที่เคยถูกอ้างถึงในบทสนทนาต้นฉบับ ระดับความเชื่อมั่น
กำกับไว้ในแต่ละข้อแล้ว — ข้อ 1 ตรวจยืนยันด้วยเลขคณิตตรงๆ (มั่นใจสูง) ข้อ 2-3 เป็นการสังเกตรูปแบบที่ต้อง
ตรวจเพิ่มก่อนใช้งานจริง*
