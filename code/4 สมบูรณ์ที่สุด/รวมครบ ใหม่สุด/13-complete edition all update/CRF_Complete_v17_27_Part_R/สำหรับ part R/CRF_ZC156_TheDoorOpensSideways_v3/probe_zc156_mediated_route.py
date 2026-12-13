"""
PROBE-ZC156 (working name): The Mediated Route
================================================
Question: can cross-cut (C^p (x) C^q) entanglement be produced using ONLY
registered operations (powers of the product mass walk X_p (x) X_q), a third
delta-register M holding which-tick information, and a conjugate-basis readout
of M -- with NO operator on C^p (x) C^q of operator-Schmidt rank >= 2?

Mechanism under test (GHZ -> Bell): 
  |chi_k> = (1/sqrt k) sum_m |m>_M (x) (X_p (x) X_q)^m |0,0>
          = (1/sqrt k) sum_m |m>_M (x) |m mod p, m mod q>
  Per-event dephasing on M with retention r (ZC107 phase-damping knob):
  off-diagonal <m|rho|m'> *= r^{d(m,m')} (each tick's registration pays;
  the surviving coherence fraction per event is r).
  Readout M in Fourier basis -> matter left in phase-twisted counting state.
  Average negativity of post-measurement matter states over outcomes.

PRE-COMMITTED KILLS (named before any number was read):
  K-MED-0 : Neg_avg(r=0) == 0 to machine precision (classical mediator ->
            must reproduce THM-ZC132-01; this endpoint is the control).
  K-MED-1 : at r=1, k=p (gauge k=3): pre-measurement matter entropy = ln p
            and Neg of the k=3 counting state = 1 (must reproduce ZC155).
  K-MED-LIVE: route lives iff Neg_avg(r) > 0 for r in (0,1] and -> 0
            continuously as r -> 0. If a hard threshold r* > 0 exists with
            Neg_avg == 0 on (0, r*), the route is dynamically dead below r*.
  K-GAUGE : same qualitative behaviour at (p,q) = (3,7), (2,5) -- CRT-generic,
            not a d_s=3 artifact.

FORWARD DISCIPLINE (PWA-24): the r=0 endpoint is theorem-forced (control);
the r=1 endpoint is ZC155-forced (calibration). The CONTENT of the probe is
the functional form Neg_avg(r) between them, which is NOT predetermined:
a priori it could be zero on an interval, discontinuous, or nonzero
everywhere. Also NOT predetermined: whether the post-readout average
negativity survives the outcome average (it could cancel).

Every operator applied to the matter cut is a power of the registered walk
(rank 1). The only 'new' ingredients are (i) coherence in M, (ii) the
conjugate readout. That is the exact content of the Branch-A sub-question.
"""

import numpy as np

rng = np.random.default_rng(155156)

def dft(k):
    m = np.arange(k)
    return np.exp(2j*np.pi*np.outer(m, m)/k)/np.sqrt(k)

def negativity(rho, dA, dB):
    """Negativity across dA|dB cut: (||rho^{T_A}||_1 - 1)/2."""
    r4 = rho.reshape(dA, dB, dA, dB)
    pt = r4.transpose(2, 1, 0, 3).reshape(dA*dB, dA*dB)
    ev = np.linalg.eigvalsh((pt+pt.conj().T)/2)  # pt is Hermitian
    return (np.sum(np.abs(ev)) - 1)/2

def entanglement_entropy(psi, dA, dB):
    s = np.linalg.svd(psi.reshape(dA, dB), compute_uv=False)
    p = s**2
    p = p[p > 1e-15]
    return float(-np.sum(p*np.log(p)))

def mediated_route(p, q, k, r):
    """
    Build the joint mediator(x)matter state after k conditioned ticks,
    dephase M with per-event retention r, Fourier-readout M,
    return (avg post-measurement negativity on p|q, pre-readout matter Neg).
    Registered content only: the conditioned operator applies (X_p (x) X_q)^m,
    i.e. |m mod p, m mod q> -- a word in the single registered walk generator.
    """
    D = p*q
    # joint pure state coefficients: psi[m, i, j] with i=m mod p, j=m mod q
    psi = np.zeros((k, p, q), dtype=complex)
    for m in range(k):
        psi[m, m % p, m % q] = 1/np.sqrt(k)
    # joint density matrix on M (x) matter
    v = psi.reshape(k*D)
    rho = np.outer(v, v.conj()).reshape(k, D, k, D)
    # per-event dephasing on M: element (m,m') accumulated coherence over
    # |m - m'| registration events -> retention r^{|m-m'|}
    mm = np.arange(k)
    damp = r**np.abs(mm[:, None]-mm[None, :]) if r > 0 else np.eye(k)
    rho = rho * damp[:, None, :, None]
    # matter state BEFORE readout (trace out M): mixture, Neg for reference
    rho_matter_pre = np.trace(rho, axis1=0, axis2=2)
    neg_pre = negativity(rho_matter_pre, p, q)
    # Fourier readout on M
    F = dft(k)
    neg_avg = 0.0
    for out in range(k):
        f = F[out, :].conj()                      # <out| F
        # unnormalised post-measurement matter state: sum_{m,m'} f_m f*_m' rho[m,:,m',:]
        block = np.einsum('m,n,mdne->de', f, f.conj(), rho)
        prob = np.real(np.trace(block))
        if prob > 1e-14:
            neg_avg += prob * negativity(block/prob, p, q)
    return neg_avg, neg_pre

def counting_state_checks(p, q):
    """K-MED-1 calibration: r=1, k=p pre-measurement PURE counting state."""
    k = min(p, q)
    psi = np.zeros((p, q), dtype=complex)
    for m in range(k):
        psi[m % p, m % q] = 1/np.sqrt(k)
    S = entanglement_entropy(psi.reshape(p*q), p, q)
    rho = np.outer(psi.reshape(-1), psi.reshape(-1).conj())
    return S, negativity(rho, p, q)

print("="*72)
print("PROBE: mediated route -- Neg yield vs per-event coherence retention r")
print("="*72)

# ---- K-MED-1 calibration (gauge) ----
S3, N3 = counting_state_checks(3, 5)
print(f"\n[K-MED-1] gauge (3,5), k=3 counting state: S = {S3:.6f} "
      f"(ln 3 = {np.log(3):.6f}), Neg = {N3:.6f}")

# ---- main sweep at gauge, k = 3 ticks ----
print("\n[SWEEP] (p,q)=(3,5), k=3 conditioned ticks, Fourier readout on M:")
print(f"{'r':>6} | {'Neg_avg(post-readout)':>22} | {'Neg(pre-readout mix)':>20}")
rs = [0.0, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9, 0.99, 1.0]
res_gauge = {}
for r in rs:
    na, npre = mediated_route(3, 5, 3, r)
    res_gauge[r] = na
    print(f"{r:6.2f} | {na:22.10f} | {npre:20.10f}")

# ---- K-MED-0 control ----
print(f"\n[K-MED-0] r=0 endpoint: Neg_avg = {res_gauge[0.0]:.2e} "
      f"(must be 0 to machine precision)")

# ---- longer history k=15 (full cycle) and k=7 at gauge ----
print("\n[HISTORY LENGTH] (3,5), r=0.9:")
for k in [2, 3, 5, 7, 10, 15]:
    na, npre = mediated_route(3, 5, k, 0.9)
    print(f"  k={k:>2}: Neg_avg = {na:.8f}   pre-mix = {npre:.8f}")

# ---- K-GAUGE off-gauge ----
print("\n[K-GAUGE] off-gauge sweeps, k = min(p,q):")
for (p, q) in [(3, 7), (2, 5), (5, 7)]:
    Sc, Nc = counting_state_checks(p, q)
    print(f"  ({p},{q}): counting S = {Sc:.6f} (ln{min(p,q)} = "
          f"{np.log(min(p,q)):.6f}), Neg = {Nc:.6f}")
    for r in [0.0, 0.3, 0.7, 1.0]:
        na, _ = mediated_route(p, q, min(p, q), r)
        print(f"    r={r:.1f}: Neg_avg = {na:.8f}")

# ---- sanity: every applied matter operator is rank 1 ----
print("\n[RANK AUDIT] operator-Schmidt rank of every conditioned matter op:")
def op_schmidt_rank(U, p, q, tol=1e-10):
    M = U.reshape(p, q, p, q).transpose(0, 2, 1, 3).reshape(p*p, q*q)
    s = np.linalg.svd(M, compute_uv=False)
    return int(np.sum(s > tol*s[0]))
Xp = np.roll(np.eye(3), 1, axis=0)
Xq = np.roll(np.eye(5), 1, axis=0)
walk = np.kron(Xp, Xq)
ranks = [op_schmidt_rank(np.linalg.matrix_power(walk, m), 3, 5) for m in range(15)]
print(f"  ranks of walk^m, m=0..14: {sorted(set(ranks))} (all must be 1)")
# and the coherent SUM (the object delta does NOT register):
cs = sum(np.linalg.matrix_power(walk, m) for m in range(3))/np.sqrt(3)
print(f"  rank of coherent sum over m=0..2 (UNregistered object): "
      f"{op_schmidt_rank(cs, 3, 5)}")
