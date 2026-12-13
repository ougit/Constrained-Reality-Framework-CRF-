"""
Identify the order-96 isometry group of beta1 on {0,...,7}.
"""
from itertools import permutations

def beta1(a,b):
    return (bin(a).count('1')*bin(b).count('1')-bin(a&b).count('1'))%2

pts=list(range(8))
autos=[]
for perm in permutations(pts):
    ok=True
    for a in pts:
        for b in pts:
            if beta1(perm[a],perm[b])!=beta1(a,b): ok=False; break
        if not ok: break
    if ok: autos.append(perm)
print(f"group order: {len(autos)}")

# radical/cosets
cosets = [{0,7},{1,6},{2,5},{3,4}]
coset_of = {}
for idx,c in enumerate(cosets):
    for x in c: coset_of[x]=idx

# does every automorphism preserve the coset partition (map cosets to cosets)?
preserves_cosets = True
for perm in autos:
    images = [{coset_of[perm[x]] for x in c} for c in cosets]
    if not all(len(im)==1 for im in images):
        preserves_cosets = False
        break
print(f"every automorphism preserves the {{0,7}},{{1,6}},{{2,5}},{{3,4}} coset partition: {preserves_cosets}")

# action on the 4 cosets: is it full S4?
coset_perms = set()
for perm in autos:
    cp = tuple(coset_of[perm[list(cosets[i])[0]]] for i in range(4))
    coset_perms.add(cp)
print(f"induced action on 4 cosets: {len(coset_perms)} distinct permutations (S4 has 24)")

# kernel: automorphisms fixing every coset SETWISE (only allowed to swap within cosets)
kernel = [perm for perm in autos if all(coset_of[perm[x]]==coset_of[x] for x in pts)]
print(f"kernel (fixes each coset setwise): order {len(kernel)}")
print("kernel elements (as which cosets get internally swapped):")
for perm in kernel:
    swapped = [i for i,c in enumerate(cosets) if perm[list(c)[0]] != list(c)[0]]
    print(f"  {perm}  swaps cosets: {swapped}")

print("\n=== identifying the structure: is it Z2 x B3 (hyperoctahedral, order 48)? ===")
# the "radical flip" generator: swaps 0<->7, fixes everything else
radical_flip = tuple(7-x if x in (0,7) else x for x in pts)
print("radical-flip generator in group?", radical_flip in autos)

# is radical_flip CENTRAL (commutes with every element)?
def compose(p,q): return tuple(p[q[i]] for i in pts)  # p after q
def inverse(p):
    inv=[0]*8
    for i,v in enumerate(p): inv[v]=i
    return tuple(inv)
central = all(compose(radical_flip,g)==compose(g,radical_flip) for g in autos)
print("radical-flip is central (commutes with all 96 elements):", central)

# B3 candidate subgroup: elements fixing coset {0,7} pointwise (not just setwise)
B3_candidate = [g for g in autos if g[0]==0 and g[7]==7]
print(f"subgroup fixing 0 and 7 pointwise: order {len(B3_candidate)} (expect 48 if G = Z2 x B3)")

# direct product check: is every g in autos uniquely g = radical_flip^e * b, b in B3_candidate?
prod_set = set()
for b in B3_candidate:
    prod_set.add(b)
    prod_set.add(compose(radical_flip,b))
print(f"Z2 x B3_candidate reconstructs full group: {prod_set == set(autos)}  size {len(prod_set)}")

# element-order profile of B3_candidate, compare to known hyperoctahedral B3 signature
from collections import Counter
def order_of(g):
    e=tuple(pts); n=0
    cur=g
    while True:
        n+=1
        cur=compose(cur,g)
        if cur==e: return n
orders = Counter(order_of(g) for g in B3_candidate)
print("element order distribution in the 48-subgroup:", dict(orders))
