from itertools import permutations
def b1(a,b): return (bin(a).count('1')*bin(b).count('1')-bin(a&b).count('1'))%2
# CLAIM A: isometry group of beta1 on {0..7} (single-carrier blades), order 96
cnt=0
for phi in permutations(range(8)):
    if phi[0]!=0: continue   # identity blade fixed
    if all(b1(phi[a],phi[b])==b1(a,b) for a in range(8) for b in range(a+1,8)):
        cnt+=1
print(f"isometries of beta1 fixing identity blade: {cnt}")
# without fixing identity:
cnt2=0
for phi in permutations(range(8)):
    if all(b1(phi[a],phi[b])==b1(a,b) for a in range(8) for b in range(a+1,8)):
        cnt2+=1
print(f"isometries of beta1 (identity not required fixed): {cnt2}")
print(f"CLAIM A order-96: {cnt2==96 or cnt==96}")
