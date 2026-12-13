import numpy as np, sys
src=open('last_resistance.py').read().split('k=20; Ns=')[0]
exec(src)
k=20; Ns=[75,100,150,200,300,400]; gain=16
print("does the bounce track N (artefact) or tau/budget (physics)?")
print("run 3 budgets; if physics, the bump moves in N as budget changes.\n")
for BUD in (600,1200,2400):
    prods={sd:[] for sd in (12345,999)}; tb=[]
    for N in Ns:
        pr=[]
        for sd in (12345,999):
            t,mk,l2=run(N,k,gain,sd,BUD)
            if t is None: t=BUD
            pr.append(t*(0.05*gain*mk)*l2)
            if sd==12345: tb.append(t/BUD)
        prods[sd].append(pr[0]) if False else None
        prods[12345].append(pr[0]); prods[999].append(pr[1])
    def bump(v): return [Ns[i] for i in range(1,len(v)-1) if v[i]>v[i-1] and v[i]>v[i+1]]
    b1=set(bump(prods[12345])); b2=set(bump(prods[999]))
    sh=sorted(b1&b2)
    # tau/bud at the shared bump
    tbmap={Ns[i]:tb[i] for i in range(len(Ns))}
    tbstr=", ".join(f"N{n}:tb={tbmap[n]:.3f}" for n in sh) if sh else "none"
    print(f"budget {BUD:>4}: shared bump at N={sh}  [{tbstr}]")
    sys.stdout.flush()
print("\nif bump N-location MOVES with budget but tau/bud stays ~const -> PHYSICS")
print("if bump stays at same N regardless of budget -> artefact tied to N-grid")
