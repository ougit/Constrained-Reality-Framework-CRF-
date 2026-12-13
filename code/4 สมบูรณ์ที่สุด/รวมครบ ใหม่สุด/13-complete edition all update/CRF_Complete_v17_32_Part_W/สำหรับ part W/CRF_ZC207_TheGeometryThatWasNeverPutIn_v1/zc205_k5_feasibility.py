"""
Close the question: is brute-force RREF enumeration tractable at k=5?
Compute exact combinatorics (not estimates) and benchmark actual throughput
on a slice of the search, then extrapolate wall-clock time honestly.
"""
from itertools import combinations
import time

for K in [3,4,5]:
    n = 2*K
    total_pivot_choices = 0
    total_free_bits_sum = 0
    max_free_bits = 0
    cols = list(range(n))
    for piv in combinations(cols, K):
        free = [c for c in cols if c not in piv]
        freepos = []
        for r, p in enumerate(piv):
            for c in free:
                if c > p:
                    freepos.append((r, c))
        total_pivot_choices += 1
        total_free_bits_sum += len(freepos)
        max_free_bits = max(max_free_bits, len(freepos))
    avg_free_bits = total_free_bits_sum / total_pivot_choices
    # total brute-force checks = sum over pivot choices of 2^(free bits for that choice)
    total_checks = 0
    for piv in combinations(cols, K):
        free = [c for c in cols if c not in piv]
        freepos = []
        for r, p in enumerate(piv):
            for c in free:
                if c > p:
                    freepos.append((r, c))
        total_checks += 2**len(freepos)
    print(f"K={K}: n={n}, C({n},{K})={total_pivot_choices}, "
          f"free-bits avg={avg_free_bits:.1f} max={max_free_bits}, "
          f"TOTAL brute-force checks = {total_checks:,}")
