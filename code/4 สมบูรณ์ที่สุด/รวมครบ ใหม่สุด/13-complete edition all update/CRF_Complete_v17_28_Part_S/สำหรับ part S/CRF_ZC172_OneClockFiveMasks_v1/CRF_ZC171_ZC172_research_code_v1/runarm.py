#!/usr/bin/env python3
import sys, json, numpy as np
src = open('/home/claude/zc171_loop.py').read().split('if __name__')[0]
exec(src)

arm = sys.argv[1]
BUDGET = 1200
Ns = (100, 200, 400)
gains = (8, 12, 16, 24, 32)

rows = []
for N in Ns:
    if arm == 'sparsity':
        k, law = int(0.20 * N), 'count'
    elif arm == 'control':
        k, law = 20, 'count'
    elif arm == 'treatment':
        k, law = 20, 'coherence'
    for g in gains:
        r = cell(N, k, g, BUDGET, law)
        rows.append(r)
        m = '*' if r['censored'] else ' '
        print(f"{arm:>10} N={r['N']:>3} k={k:>2} g={g:>2} | tau={r['tau']:>5.0f}{m}"
              f"K={r['K']:>7.5f} lam2={r['lam2']:>6.4f} prod={r['prod']:>7.4f} "
              f"| phivar={r['phivar']:>7.4f} corr={r['corr']:>6.3f}", flush=True)

S = summarize(rows, arm)
print(f"\n{arm}: prod={S['mean']:.4f} CV={S['cv']*100:.1f}% "
      f"slope={S['slope']:+.3f} phivar={S['phivar']:.4f} corr={S['corr']:.3f} "
      f"({S['n']}/{S['total']} uncensored)")
json.dump({'rows': rows, 'summary': S},
          open(f'/home/claude/zc171_{arm}.json', 'w'), indent=1, default=str)
