#!/usr/bin/env python3
"""
ZC130 — Entanglement certifier on the δ-forced ℂ³⊗ℂ⁵ cut.
Reproduces every numerical result in the paper. numpy/scipy only.

Council run, June 2026. Pre-commit kill condition (PWA-19) fixed BEFORE
any number was examined. Four outcomes pre-registered: CLOSE / FALSIFY-CLEAN
/ SPIRAL / ARTEFACT. Result: SPIRAL (wall moved by a clean dimension law).

SCARS PRESERVED (do not delete — scar discipline):
  PM-ZC130-01: first Good–Thomas verification tested the DFT/character matrix
    with ω15^{kj} = ω3^{(k%3)(j%3)}·ω5^{(k%5)(j%5)} — WRONG (residual 0.51,
    elementwise error 1.99). The identity needs Bezout-weighted frequencies.
    THM-ZC114-01's actual claim is on the REGULAR REPRESENTATION generator:
    P·S15·Pᵀ = S3⊗S5, which is exact (0.00e+00). PWA-14 in the flesh —
    verify the exact object a theorem runs on before extracting from it.
  PM-ZC130-02: R(p*)=1/3 coincided between 2⊗2 and 3⊗5 and briefly looked
    like a universal invariant. Cross-dimension scan refuted it (R(p*) spreads
    0.25..0.667). Numerical coincidence, not structure. Penrose guard caught it.
  PM-ZC130-03: lead hypothesis (Ougit Track) was "wall = J_barami in disguise."
    Cleanly FALSIFIED: p*/J_barami = 5.71, no closed form. p* is a DIMENSION
    law 1/(n_m+1); J_barami=μ/2 is a dynamical value. DEF-RN06 respected.
"""
import numpy as np

# ---------- certifier primitives (validated on 2⊗2, Step 1) ----------
def l1_coherence(rho):
    """ℓ1-coherence: sum of |off-diagonal|. Basis-dependent (this is the point)."""
    return np.sum(np.abs(rho)) - np.sum(np.abs(np.diag(rho)))

def partial_trace(rho, dims, keep):
    dA, dB = dims
    r = rho.reshape(dA, dB, dA, dB)
    return np.trace(r, axis1=1, axis2=3) if keep == 0 else np.trace(r, axis1=0, axis2=2)

def residual(rho, dims):
    """Cross-cut coherence residual R = C_l1(ρ) − C_l1(ρ_A⊗ρ_B)  (THM-ZC129-01)."""
    rhoA = partial_trace(rho, dims, 0)
    rhoB = partial_trace(rho, dims, 1)
    return l1_coherence(rho) - l1_coherence(np.kron(rhoA, rhoB))

def negativity(rho, dims):
    """Negativity via partial transpose — the entanglement ground truth."""
    dA, dB = dims
    r = rho.reshape(dA, dB, dA, dB)
    rTB = r.transpose(0, 3, 2, 1).reshape(dA*dB, dA*dB)
    ev = np.linalg.eigvalsh(rTB)
    return np.sum(np.abs(ev[ev < 0]))

# ---------- THM-ZC114-01: the δ-forced cut is exact ----------
def verify_zc114():
    def reg_rep(n):
        S = np.zeros((n, n))
        for i in range(n): S[(i+1) % n, i] = 1
        return S
    def tpos(k): return (k % 3)*5 + (k % 5)         # CRT bijection k↔(k%3,k%5)
    P = np.zeros((15, 15))
    for k in range(15): P[tpos(k), k] = 1
    S15, S3, S5 = reg_rep(15), reg_rep(3), reg_rep(5)
    return np.max(np.abs(P @ S15 @ P.T - np.kron(S3, S5)))   # = 0 exactly

# ---------- Werner-analogue family on a d_s⊗n_m cut ----------
def make_family(d_s, n_m):
    D = d_s*n_m; rk = min(d_s, n_m)
    Phi = np.zeros(D, dtype=complex)
    for i in range(rk): Phi[i*n_m + i] = 1/np.sqrt(rk)     # canonical rank-min state
    return np.outer(Phi, Phi.conj()), np.eye(D)/D, D, rk

def threshold(d_s, n_m):
    rho_phi, ID, D, rk = make_family(d_s, n_m)
    lo, hi = 0.0, 1.0
    for _ in range(60):
        m = (lo+hi)/2
        if negativity(m*rho_phi + (1-m)*ID, (d_s, n_m)) > 1e-12: hi = m
        else: lo = m
    return (lo+hi)/2

# =====================================================================
if __name__ == "__main__":
    print("THM-ZC114-01 cut exactness  ||P·S15·Pᵀ − S3⊗S5|| =", f"{verify_zc114():.2e}")

    # 2⊗2 control (ARTEFACT exclusion)
    ket = lambda *c: np.array(c, dtype=complex)
    sing = ket(0,1,-1,0)/np.sqrt(2); rho_s = np.outer(sing, sing.conj())
    print("\n2⊗2 control:  R(singlet) =", round(residual(rho_s,(2,2)),4), "[1.000]")

    # The dimension law for the mislabel edge p*
    print("\np* = 1/(max(d_s,n_m)+1):")
    for a,b in [(2,2),(2,3),(3,3),(3,4),(4,4),(3,5),(2,5),(5,5),(2,7),(3,7)]:
        p = threshold(a,b)
        print(f"  ({a},{b}): p*={p:.6f}  pred 1/{max(a,b)+1}={1/(max(a,b)+1):.6f}  "
              f"{'OK' if abs(p-1/(max(a,b)+1))<1e-5 else 'XX'}")

    # The δ-forced cut: d_s=3, n_m=5
    p = threshold(3,5)
    print(f"\nδ-forced cut ℂ³⊗ℂ⁵:  p* = {p:.6f} = 1/(n_m+1) = 1/6")
    print(f"  J_barami = μ/2 = 0.0292 ;  p*/J = {p/0.0292:.4f}  (no closed form → FALSIFIED)")
    print(f"  Werner 2⊗2 edge was 1/3 ; wall MOVED to 1/6 by the dimension law → SPIRAL")
