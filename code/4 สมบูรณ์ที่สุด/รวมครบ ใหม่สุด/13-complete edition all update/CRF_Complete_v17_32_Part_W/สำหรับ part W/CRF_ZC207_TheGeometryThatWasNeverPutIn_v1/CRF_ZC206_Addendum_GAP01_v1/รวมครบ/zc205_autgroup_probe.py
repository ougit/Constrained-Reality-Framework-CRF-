"""
Resolve the residual caveat from KC-ZC205-03a closure: is S_3 (bit-permutation,
order 6) the FULL isometry group of beta1 on the 8 blade values {0..7}, or
is there a larger group?

Brute force: find every bijection phi: {0..7}->{0..7} such that
beta1(phi(a),phi(b)) == beta1(a,b) for ALL a,b in {0..7}. This is exhaustive
(8! = 40320 candidates), no sampling, no assumption.
"""
from itertools import permutations

def beta1(a,b):
    return (bin(a).count('1')*bin(b).count('1')-bin(a&b).count('1'))%2

pts = list(range(8))
autos = []
for perm in permutations(pts):
    phi = {i: perm[i] for i in pts}
    ok = True
    for a in pts:
        for b in pts:
            if beta1(phi[a],phi[b]) != beta1(a,b):
                ok = False; break
        if not ok: break
    if ok:
        autos.append(perm)

print(f"Full isometry group of beta1 on {{0..7}}: order {len(autos)}")

# is it exactly S3's bit-permutation image (order 6), or bigger?
def bitperm3(x, sigma):
    out=0
    for i in range(3):
        if (x>>sigma[i])&1: out|=(1<<i)
    return out
s3_images = set()
for sigma in permutations(range(3)):
    img = tuple(bitperm3(x,sigma) for x in pts)
    s3_images.add(img)
print(f"S3 bit-permutation subgroup: order {len(s3_images)}")
print(f"Is the full isometry group exactly this S3 image? {set(autos)==s3_images}")

if len(autos) > 6:
    extra = set(autos) - s3_images
    print(f"\nExtra automorphisms beyond S3 bit-permutations: {len(extra)}")
    for e in list(extra)[:10]:
        print(" ", e)
