import numpy as np, sys
src=open('zc170_budget.py').read().split("if __name__")[0]
exec(src)
# Q3: does the Kuramoto-fit intercept (theory=1.0) approach 1 as budget grows?
# 169 measured 1.17-1.32 at budget 300, "grows with N, probably where derivation lives".
# hypothesis: intercept>1 is under-convergence (r not yet at endpoint), like 0.473.
k=20; gains=[1.0*1.4**i for i in range(11)]; Ns=[100,200,400]
print("Q3: Kuramoto-fit intercept vs budget (theory = 1.000)")
print(f"{'budget':>7} | " + " ".join(f"N={n:<6}" for n in Ns))
print('-'*40)
for budget in (300,900,1800):
    row=[]
    for N in Ns:
        f=fit_Kc(N,k,gains,budget)
        row.append(f['intercept'] if f else np.nan)
    print(f"{budget:>7} | " + " ".join(f"{v:<7.3f}" for v in row)); sys.stdout.flush()
print("\n>>> if intercept -> 1.0 as budget grows: excess is under-convergence,")
print("    an instrument artefact (measuring mid-descent), NOT k-NN geometry.")
print("    -> GAP-ZC169-01 item 3 ('where the derivation lives') DISSOLVES:")
print("       nothing to derive; it was the fixed window, like 0.473.")
