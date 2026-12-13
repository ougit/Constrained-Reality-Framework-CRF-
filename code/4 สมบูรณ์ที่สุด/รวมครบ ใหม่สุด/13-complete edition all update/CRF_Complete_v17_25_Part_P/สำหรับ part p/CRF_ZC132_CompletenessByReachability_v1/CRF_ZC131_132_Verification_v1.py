#!/usr/bin/env python3
# ============================================================================
# CRF_ZC131_132_Verification_v1.py
#
# Reproducibility script for the machine results in:
#   ZC131 (Mixed-State Certifier)         — negativity basis-invariance,
#                                            1/(max+1) onset law
#   ZC132 (Completeness by Reachability)  — inventory closure product-form,
#                                            reachable set separable
#
# Author : Ougit Jarittum (ORCID 0009-0009-4451-6811)
# Zenodo : 10.5281/zenodo.18977059
# Gauge  : T-canonical (d_s = 3 exact, n_m = 5 exact)
# Deps   : numpy only.  Run:  python3 CRF_ZC131_132_Verification_v1.py
#
# RESULT MAP (which block supports which atomic unit):
#   [T1] LEM-ZC131-01  — negativity is basis-invariant (reg-rep/DFT/random)
#   [T2] THM-ZC131-02  — onset p* = 1/(max(d_s,n_m)+1), 8 cuts x 3 bases
#   [T3] LEM-ZC132-01  — registered inventory generators are product-form
#   [T4] LEM-ZC132-01  — closure stays product-form (group-theoretic + words)
#   [T5] THM-ZC132-01  — delta-reachable set is separable (pure + mixed)
#   [T6] NOT-ZC132-01  — 3x5 lies outside the Horodecki PPT=separable zone
#   [T7] THM-ZC132-01  — E4 cross-cut reachable-separable (4 cuts)
#
# PRE-REGISTERED PREDICTIONS (PWA-19, committed before reading output):
#   T1: negativity identical across all 3 bases (spectrum invariant);
#       PT operator residual NONZERO for DFT/random (basis mismatch real)
#   T2: onset = 1/(max+1) for every cut & basis (2x2 recovers Werner 1/3)
#   T3/T4: every generator and every word has operator-Schmidt rank 1
#   T5/T7: max reachable negativity ~ machine zero (1e-16)
#   T6: 3x5 outside {2x2, 2x3}  => bound entanglement geometrically possible
# ============================================================================

import numpy as np
from numpy.linalg import eigvalsh

np.set_printoptions(precision=4, suppress=True)
rng = np.random.default_rng(0)          # fixed seed for reproducibility

# ---------- shared primitives ----------------------------------------------
def shift(n):
    """Regular-representation generator of Z_n (cyclic shift)."""
    X = np.zeros((n, n))
    for i in range(n):
        X[(i + 1) % n, i] = 1.0
    return X

def dft(n):
    """DFT / character basis of Z_n (the WRONG basis — Good-Thomas scar)."""
    w = np.exp(2j * np.pi / n)
    return np.array([[w ** (j * k) for k in range(n)] for j in range(n)]) / np.sqrt(n)

def rand_unitary(n):
    Q, _ = np.linalg.qr(rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n)))
    return Q

def make_iso(p, a, b):
    """Isotropic-Werner family on a (x) b with maximally entangled diagonal block."""
    D = a * b
    r = min(a, b)
    Phi = np.zeros(D, dtype=complex)
    for i in range(r):
        Phi[i * b + i] = 1.0 / np.sqrt(r)
    pure = np.outer(Phi, Phi.conj())
    return p * pure + (1 - p) * np.eye(D) / D

def partial_transpose_B(rho, a, b, U_B):
    """PT on factor B taken in basis U_B (U_B = I gives the reg-rep PT)."""
    R = rho.reshape(a, b, a, b)
    Ud = U_B.conj().T
    R = np.einsum('Bb,abAd,dD->aBAD', U_B, R, Ud)   # rotate B into U-basis
    R = np.transpose(R, (0, 3, 2, 1))               # transpose B index pair
    R = np.einsum('bB,aBAD,Dd->abAd', Ud, R, U_B)   # rotate back
    return R.reshape(a * b, a * b)

def negativity(M):
    ev = eigvalsh((M + M.conj().T) / 2)
    return (np.sum(np.abs(ev)) - 1.0) / 2.0

def neg_of_state(rho, a, b):
    return negativity(partial_transpose_B(rho, a, b, np.eye(b)))

def op_schmidt_rank(M, a, b, tol=1e-10):
    """Operator-Schmidt rank across the A|B operator bipartition."""
    T = M.reshape(a, b, a, b).transpose(0, 2, 1, 3).reshape(a * a, b * b)
    s = np.linalg.svd(T, compute_uv=False)
    return int(np.sum(s > tol * max(1.0, s[0])))

PASS = True
def check(label, cond):
    global PASS
    PASS &= bool(cond)
    print(f"   [{'PASS' if cond else 'FAIL'}] {label}")

# ===========================================================================
print("="*76)
print("[T1] LEM-ZC131-01 — negativity is basis-invariant (3 bases)")
print("="*76)
a, b = 3, 5
rho = make_iso(0.5, a, b)
I, F, Q = np.eye(b), dft(b), rand_unitary(b)
PT_reg, PT_dft, PT_rnd = (partial_transpose_B(rho, a, b, U) for U in (I, F, Q))
res_dft  = np.linalg.norm(PT_dft - PT_reg)
res_rnd  = np.linalg.norm(PT_rnd - PT_reg)
n_reg, n_dft, n_rnd = negativity(PT_reg), negativity(PT_dft), negativity(PT_rnd)
print(f"   PT operator residual : DFT={res_dft:.4f}  random={res_rnd:.4f}  (expect >0)")
print(f"   negativity           : reg={n_reg:.6f}  DFT={n_dft:.6f}  random={n_rnd:.6f}")
check("PT operator residual nonzero for DFT (basis mismatch real)", res_dft > 1e-3)
check("negativity identical across 3 bases (spectral invariant)",
      abs(n_reg-n_dft) < 1e-9 and abs(n_reg-n_rnd) < 1e-9)

# ===========================================================================
print("="*76)
print("[T2] THM-ZC131-02 — onset p* = 1/(max(d_s,n_m)+1), 8 cuts x 3 bases")
print("="*76)
def onset(a, b, U):
    for p in np.linspace(0, 0.6, 6001):
        if negativity(partial_transpose_B(make_iso(p, a, b), a, b, U)) > 1e-9:
            return p
    return None
cuts = [(3,5),(5,3),(2,3),(3,3),(2,5),(2,2),(3,7),(4,5)]
print(f"   {'cut':>6} {'pred':>9} {'reg':>9} {'DFT':>9} {'rand':>9}")
t2 = True
for a,b in cuts:
    pred = 1/(max(a,b)+1)
    I,F,Q = np.eye(b), dft(b), rand_unitary(b)
    o = [onset(a,b,U) for U in (I,F,Q)]
    ok = all(abs(x-pred) < 2e-3 for x in o)
    t2 &= ok
    print(f"   {a}x{b:<3} {pred:9.5f} {o[0]:9.5f} {o[1]:9.5f} {o[2]:9.5f}  {'ok' if ok else 'NO'}")
check("onset = 1/(max+1) on all 8 cuts, all 3 bases (2x2 recovers 1/3)", t2)

# ===========================================================================
print("="*76)
print("[T3] LEM-ZC132-01 — registered generators are product-form")
print("="*76)
d_s, n_m = 3, 5
X3, X5, I3, I5 = shift(3), shift(5), np.eye(3), np.eye(5)
inv = {'mass_walk': np.kron(X3, X5)}
units = [u for u in range(1,15) if np.gcd(u,15)==1]
for u in units:
    inv[f'U15_{u}'] = np.kron(np.linalg.matrix_power(X3,u%3),
                              np.linalg.matrix_power(X5,u%5))
inv['phase3'] = np.kron(np.diag(np.exp(2j*np.pi*np.arange(3)/3)), I5)
inv['phase5'] = np.kron(I3, np.diag(np.exp(2j*np.pi*np.arange(5)/5)))
inv['chi_visesa']  = np.kron(X3, I5)
inv['chi_hana']    = np.kron(np.linalg.matrix_power(X3,2), I5)
inv['chi_nibbedha']= np.kron(I3, X5)
ranks = {k: op_schmidt_rank(M, d_s, n_m) for k,M in inv.items()}
print(f"   units of Z15 = {units}  (count {len(units)} = phi(15)=8)")
print(f"   generators tested = {len(inv)}  ranks set = {set(ranks.values())}")
check("all 14 registered generators have operator-Schmidt rank 1", set(ranks.values())=={1})

# ===========================================================================
print("="*76)
print("[T4] LEM-ZC132-01 — closure stays product-form (random words)")
print("="*76)
gens = list(inv.values())
maxosr = 0
for _ in range(5000):
    W = np.eye(15, dtype=complex)
    for _ in range(rng.integers(1,12)):
        W = W @ gens[rng.integers(len(gens))]
    maxosr = max(maxosr, op_schmidt_rank(W, d_s, n_m))
print(f"   max operator-Schmidt rank over 5000 words (len 1-11): {maxosr}")
check("closure product-form (group-theoretic identity confirmed by words)", maxosr==1)

# ===========================================================================
print("="*76)
print("[T5] THM-ZC132-01 — reachable set is separable (pure + mixed)")
print("="*76)
def rand_prod():
    av = rng.standard_normal(3)+1j*rng.standard_normal(3); av/=np.linalg.norm(av)
    bv = rng.standard_normal(5)+1j*rng.standard_normal(5); bv/=np.linalg.norm(bv)
    return np.kron(av,bv)
mxp = 0.0
for _ in range(3000):
    psi = rand_prod()
    for _ in range(rng.integers(1,15)): psi = gens[rng.integers(len(gens))] @ psi
    mxp = max(mxp, neg_of_state(np.outer(psi,psi.conj()), d_s, n_m))
mxm = 0.0
for _ in range(2000):
    k = rng.integers(2,6); w = rng.random(k); w/=w.sum()
    rho = np.zeros((15,15), dtype=complex)
    for j in range(k):
        psi = rand_prod()
        for _ in range(rng.integers(0,10)): psi = gens[rng.integers(len(gens))] @ psi
        rho += w[j]*np.outer(psi,psi.conj())
    mxm = max(mxm, neg_of_state(rho, d_s, n_m))
print(f"   max negativity: pure orbits = {mxp:.2e}   mixed states = {mxm:.2e}")
check("reachable set separable (negativity ~ machine zero)", max(mxp,mxm) < 1e-9)

# ===========================================================================
print("="*76)
print("[T6] NOT-ZC132-01 — 3x5 outside Horodecki PPT=separable zone")
print("="*76)
def in_horodecki_zone(a,b): return tuple(sorted((a,b))) in [(2,2),(2,3)]
print(f"   3x5 inside PPT=separable zone? {in_horodecki_zone(3,5)}")
check("3x5 OUTSIDE Horodecki zone (bound entanglement geometrically possible)",
      not in_horodecki_zone(3,5))

# ===========================================================================
print("="*76)
print("[T7] THM-ZC132-01 — E4 cross-cut reachable-separable (4 cuts)")
print("="*76)
t7 = True
for (a,b) in [(3,5),(2,3),(2,5),(3,3)]:
    Xa,Xb,Ia,Ib = shift(a),shift(b),np.eye(a),np.eye(b)
    G=[np.kron(Xa,Xb), np.kron(Xa,Ib), np.kron(Ia,Xb),
       np.kron(np.diag(np.exp(2j*np.pi*np.arange(a)/a)),Ib),
       np.kron(Ia,np.diag(np.exp(2j*np.pi*np.arange(b)/b)))]
    mx=0.0
    for _ in range(800):
        av=rng.standard_normal(a)+1j*rng.standard_normal(a); av/=np.linalg.norm(av)
        bv=rng.standard_normal(b)+1j*rng.standard_normal(b); bv/=np.linalg.norm(bv)
        psi=np.kron(av,bv)
        for _ in range(rng.integers(1,12)): psi=G[rng.integers(len(G))]@psi
        mx=max(mx, neg_of_state(np.outer(psi,psi.conj()), a, b))
    ok = mx < 1e-9
    t7 &= ok
    print(f"   {a}x{b}: max reachable negativity = {mx:.2e}  {'ok' if ok else 'NO'}")
check("reachable-separable on all 4 cuts (E4)", t7)

print("="*76)
print(f"OVERALL: {'ALL CHECKS PASS' if PASS else 'SOME CHECKS FAILED'}")
print("="*76)
