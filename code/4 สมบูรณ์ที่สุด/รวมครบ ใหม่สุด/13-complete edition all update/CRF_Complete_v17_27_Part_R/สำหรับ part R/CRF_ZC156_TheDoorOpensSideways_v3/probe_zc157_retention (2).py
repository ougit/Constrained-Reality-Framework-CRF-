"""
PROBE-ZC157 (working): The Retention Forced by the Payment
===========================================================
Question: what is r_med -- the per-tick which-tick coherence retention of the
counting/mediator register -- as forced by the delta-chain's own structure?

Derivation under test:
  (P1) Born-as-theorem (Part A; used by THM-ZC116-02): a state IS its
       delta-frequency measure; no structure hides outside statistics.
       => a payment imprint on the frame is EXHAUSTED by its measure change;
       branch overlap per differing tick = Bhattacharyya coefficient
       eta = BC(P_paid, P_vac) = sum_x sqrt(P_paid(x) P_vac(x)).
  Renyi monotonicity (exact): D_{1/2} <= D_1 = D_KL, with
       D_{1/2}(P||Q) = -2 ln BC(P,Q).
       => eta >= exp(-D_KL/2).
  ZC154 form: every R-event pays D_KL >= eps0; at the T-canonical floor
       D = eps0 = 0.00755  =>  eta >= exp(-0.003775) = 0.996232.

PRE-COMMITTED KILLS (named before numbers):
  K-FACT : branch overlap across d differing ticks must factorise as eta^d
           (independent fresh frame cells). Failure kills probe-1's r^|m-m'|
           dephasing form and the whole reduction.
  K-BOUND: measured eta >= exp(-D_KL/2) for EVERY imprint family tried.
           A violation falsifies the Renyi application.
  K-END  : end-to-end (mediator+matter+frame, k=3 conditioned ticks,
           charge-face readout) negativity must equal the two-stage
           prediction Neg = (2 eta + eta^2)/3 to machine precision.
           MISMATCH = a hidden R0 algebraic killer exists (positive finding,
           Branch B may still close) -- this outcome is NOT predetermined.
  K-FLOOR: at D = eps0 = 0.00755, eta >= 0.996232 and predicted
           Neg(k=3) >= 0.9925; and eta -> 1 continuously as D -> 0
           (S_ind-limit consistency, ZC151 reading).
  K-GAUGE: end-to-end agreement repeats at (3,7) and (2,5).

FORWARD DISCIPLINE (PWA-24): K-END is a genuine two-outcome fork; K-BOUND
tightness (how far eta sits above the bound) is measured, not assumed;
imprint families are varied (Gaussian, Bernoulli, Poisson-like, random
discrete) so no single family's algebra predetermines the bound behaviour.
"""

import numpy as np
rng = np.random.default_rng(157)

eps0 = 0.00755  # canonical TLS floor (Index v17.25, DO-NOT-RECONCILE)

# ---------------------------------------------------------------- utilities
def bc(P, Q):
    return float(np.sum(np.sqrt(P*Q)))

def dkl(P, Q):
    m = P > 0
    return float(np.sum(P[m]*np.log(P[m]/Q[m])))

def negativity(rho, dA, dB):
    r4 = rho.reshape(dA, dB, dA, dB)
    pt = r4.transpose(2, 1, 0, 3).reshape(dA*dB, dA*dB)
    ev = np.linalg.eigvalsh((pt+pt.conj().T)/2)
    return (np.sum(np.abs(ev))-1)/2

def dft(k):
    m = np.arange(k)
    return np.exp(2j*np.pi*np.outer(m, m)/k)/np.sqrt(k)

# ------------------------------------------------- imprint families (K-BOUND)
def gaussian_family(D, ngrid=4001, span=12.0):
    """discretised Gaussians, same sigma=1, shift chosen so D_KL = D
    (continuum: D = shift^2/2)."""
    shift = np.sqrt(2*D)
    x = np.linspace(-span, span, ngrid)
    P0 = np.exp(-x**2/2); P0 /= P0.sum()
    P1 = np.exp(-(x-shift)**2/2); P1 /= P1.sum()
    return P1, P0

def bernoulli_family(D):
    """P0 = (1/2,1/2); P1 = (p,1-p) with D_KL(P1||P0) = D (solve for p)."""
    from scipy.optimize import brentq
    f = lambda p: p*np.log(2*p)+(1-p)*np.log(2*(1-p)) - D
    p = brentq(f, 0.5+1e-12, 1-1e-9)
    return np.array([p, 1-p]), np.array([0.5, 0.5])

def random_discrete_family(D, dim=6):
    """random P0; P1 = exponential tilt of P0 scaled to hit D_KL = D.
    Returns None if D exceeds the tilt's achievable range (saturation)."""
    from scipy.optimize import brentq
    P0 = rng.dirichlet(np.ones(dim))
    t = rng.normal(size=dim)
    def tilt(s):
        logQ = np.log(P0) + s*t
        logQ -= logQ.max()
        Q = np.exp(logQ); Q /= Q.sum(); return Q
    Dmax = -np.log(P0[np.argmax(t)])   # s -> +inf limit
    if D > 0.85*Dmax:
        return None
    f = lambda s: dkl(tilt(s), P0) - D
    hi = 1.0
    while f(hi) < 0 and hi < 1e6: hi *= 2
    s = brentq(f, 0, hi)
    return tilt(s), P0

print("="*74)
print("[K-BOUND + tightness] eta vs exp(-D/2), several imprint families")
print("="*74)
print(f"{'family':>16} | {'D_KL':>9} | {'eta=BC':>10} | {'e^(-D/2)':>10} | ok")
families = []
try:
    import scipy  # noqa
    have_scipy = True
except ImportError:
    have_scipy = False

for D in [eps0, 0.05, 0.2, 0.5, 1.0, 2.0]:
    P1, P0 = gaussian_family(D)
    e = bc(P1, P0); b = np.exp(-dkl(P1, P0)/2)
    families.append(('gaussian', dkl(P1, P0), e, b))
    if have_scipy:
        if D < np.log(2) - 1e-6:   # Bernoulli-vs-uniform caps at ln 2
            P1, P0 = bernoulli_family(D)
            families.append(('bernoulli', dkl(P1, P0), bc(P1, P0), np.exp(-D/2)))
        for _ in range(3):
            fam = random_discrete_family(D)
            if fam is not None:
                P1, P0 = fam
                families.append(('random-6', dkl(P1, P0), bc(P1, P0), np.exp(-D/2)))

viol = 0
for name, D, e, b in families:
    ok = e >= b - 1e-12
    viol += (not ok)
    print(f"{name:>16} | {D:9.5f} | {e:10.7f} | {b:10.7f} | {'PASS' if ok else 'VIOLATION'}")
print(f"\nK-BOUND: {'PASS (0 violations)' if viol==0 else f'FAIL ({viol} violations)'}")

# ---------------------------------------------------------- K-FACT factorise
print("\n" + "="*74)
print("[K-FACT] overlap across d differing ticks factorises as eta^d")
print("="*74)
D = 0.3
P1, P0 = gaussian_family(D)
eta = bc(P1, P0)
# frame after m ticks: cells 1..m paid, rest vacuum; branch overlap over d
# differing cells = prod over d cells of BC = eta^d (independence).
# verify by explicit joint construction for d = 1..4:
for d in range(1, 5):
    # joint overlap = prod_{i=1..d} sum_x sqrt(P1 P0)  (cells independent)
    joint = 1.0
    for _ in range(d):
        joint *= bc(P1, P0)
    print(f"  d={d}: joint overlap = {joint:.10f}   eta^d = {eta**d:.10f}   "
          f"diff = {abs(joint-eta**d):.1e}")
print("  (independence of fresh cells is the modelling premise; recorded as such)")

# ------------------------------------------------- K-END end-to-end (3-party)
print("\n" + "="*74)
print("[K-END] end-to-end mediator+matter+frame vs two-stage prediction")
print("="*74)

def end_to_end(p, q, k, P1, P0, twirl_phases=False):
    """
    Full pure-state model on M (x) matter (x) frame(k cells).
    Branch m (m ticks occurred): matter |m mod p, m mod q>,
    frame cells 0..m-1 in |paid> = sum sqrt(P1)|x>, cells m..k-1 in
    |vac> = sum sqrt(P0)|x>. Mediator |m>.
    Charge-face (Fourier) readout of M, trace out frame, Neg on matter.
    """
    a1 = np.sqrt(P1); a0 = np.sqrt(P0)
    o10 = float(a1 @ a0)   # per-cell paid/vac overlap = BC
    o11 = float(a1 @ a1)   # = 1
    o00 = float(a0 @ a0)   # = 1
    # frame Gram matrix: cell c is paid in branch m iff c < m; overlaps
    # multiply across the k independent cells (exact tensor structure)
    G = np.ones((k, k))
    for m in range(k):
        for n in range(k):
            g = 1.0
            for c in range(k):
                pm, pn = (c < m), (c < n)
                g *= o11 if (pm and pn) else (o00 if (not pm and not pn) else o10)
            G[m, n] = g
    D_ = p*q
    # joint (M,matter) effective density matrix after tracing frame:
    # rho[(m,i),(n,j)] = (1/k) delta_{i,f(m)} delta_{j,f(n)} G[m,n]
    rho = np.zeros((k, D_, k, D_), dtype=complex)
    for m in range(k):
        im = (m % p)*q + (m % q)
        for n in range(k):
            jn = (n % p)*q + (n % q)
            rho[m, im, n, jn] = G[m, n]/k
    F = dft(k)
    tot = 0.0
    for out in range(k):
        f = F[out, :].conj()
        block = np.einsum('m,n,mdne->de', f, f.conj(), rho)
        pr = np.real(np.trace(block))
        if pr > 1e-14:
            tot += pr*negativity(block/pr, p, q)
    return tot, G

def predicted(k, eta):
    return sum((k-d)*eta**d for d in range(1, k))/k

print(f"{'(p,q)':>7} | {'D_KL':>7} | {'eta':>9} | {'end-to-end':>12} | "
      f"{'predicted':>12} | {'diff':>9}")
for (p, q) in [(3, 5), (3, 7), (2, 5)]:
    for D in [eps0, 0.1, 0.5, 1.5]:
        P1, P0 = gaussian_family(D)
        eta = bc(P1, P0)
        k = min(p, q)
        e2e, G = end_to_end(p, q, k, P1, P0)
        pred = predicted(k, eta)
        print(f"({p},{q})  | {D:7.4f} | {eta:9.6f} | {e2e:12.9f} | "
              f"{pred:12.9f} | {abs(e2e-pred):9.2e}")

# ------------------------------------------------------------- K-FLOOR
print("\n" + "="*74)
print("[K-FLOOR] the T-canonical floor payment")
print("="*74)
P1, P0 = gaussian_family(eps0)
eta_floor = bc(P1, P0)
e2e_floor, _ = end_to_end(3, 5, 3, P1, P0)
print(f"  D = eps0 = {eps0}")
print(f"  eta(floor)          = {eta_floor:.6f}   (bound e^(-eps0/2) = "
      f"{np.exp(-eps0/2):.6f})")
print(f"  Neg(k=3) end-to-end = {e2e_floor:.6f}   (max possible = 1)")
print(f"  S_ind limit: D->0 => eta->1: ", end="")
for D in [1e-2, 1e-3, 1e-4]:
    P1, P0 = gaussian_family(D)
    print(f"eta({D:g})={bc(P1,P0):.6f} ", end="")
print()

# ------------------------------------------------------- payment sweep curve
print("\n[CURVE] end-to-end Neg vs per-tick payment D (gauge, k=3):")
for D in [0.00755, 0.05, 0.2, 0.5, 1.0, 2.0, 4.0, 8.0]:
    P1, P0 = gaussian_family(D)
    e2e, _ = end_to_end(3, 5, 3, P1, P0)
    print(f"  D = {D:7.5f}:  Neg = {e2e:.6f}   (eta = {bc(P1,P0):.6f})")
