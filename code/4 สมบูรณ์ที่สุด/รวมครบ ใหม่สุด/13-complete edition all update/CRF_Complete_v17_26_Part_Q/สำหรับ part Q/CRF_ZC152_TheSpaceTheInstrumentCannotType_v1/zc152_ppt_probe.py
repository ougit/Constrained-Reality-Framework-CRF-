"""
zc152_ppt_probe.py — ZC152 candidate session probe
Question (forward-committed, see CRF_ZC152_KillConditions_precommit_v1.md):
does the stationary MEASURE carry deformation at the induced-ensemble level
rho_bar = E_mu[|psi><psi|] — in the space that every per-state scalar
instrument of ZC150/151 was blind to BY TYPE?

PRE-COMMIT AMENDMENT (added before any KQ2/KQ3 data contact, PWA-19):
  * Paired per-seed design: for each seed, engine stationary rho_bar (A) vs
    iid-uniform-phase null rho_bar (B) with the SAME magnitudes and equal
    sample count; second independent null (C) gives the null-null baseline.
  * Trace distance is positive-biased at finite samples -> verdict on
    EXCESS: mean_seeds[T(A,B) - T(C,B)] > 3*sem. Signed observables
    (dCCNR, dNeg, d lambda_min(PT)) verdict: |mean| > 3*sem with consistent
    sign at BOTH fire rates {0.1, 0.4}.
  * KQ3-C attribution panel (UNCONDITIONAL): (i) K_ALIGN=0, fire=0.1 and
    (ii) K_ALIGN=0.5, fire=0.9. If a KQ3-B deformation vanishes at K=0 and
    shrinks at high fire, it is attributed to the alignment coupling
    (known structure), NOT a selector; the selector signature is then
    sharpened to "deformation NOT attributable to K".
Engine: canonical zc150_drift_probe.py machinery verbatim (no reimplementation);
collision-free permutation lift (PM-ZC150-02 rule); T-canonical d_s=3, n_m=5.
"""
import numpy as np

exec(open('zc150_drift_probe.py').read().split('if __name__')[0])

def make_lift_perm(rng):
    return rng.permutation(M)[:D]          # collision-free (ZC151 rule)

# ================= instruments (ensemble level) =================
def realign_ccnr(rho):
    """CCNR: ||R(rho)||_1 ; separable => <= 1. R[(i,j),(k,l)] = rho[(i,k),(j,l)]"""
    Rm = rho.reshape(DS, NM, DS, NM).transpose(0, 2, 1, 3).reshape(DS * DS, NM * NM)
    return float(np.linalg.svd(Rm, compute_uv=False).sum())

def pt_lambda_min(rho):
    r = rho.reshape(DS, NM, DS, NM).transpose(0, 3, 2, 1).reshape(D, D)
    return float(np.linalg.eigvalsh((r + r.conj().T) / 2).min())

def trace_dist(r1, r2):
    ev = np.linalg.eigvalsh(r1 - r2)
    return float(np.abs(ev).sum() / 2)

def dm(psi):
    psi = psi / np.linalg.norm(psi)
    return np.outer(psi, psi.conj())

# ================= KQ0/KQ1: kinematics + instrument controls ==========
def kq01():
    print("== KQ0/KQ1: kinematics + instrument controls ==")
    r = np.random.default_rng(52)
    # C-a: pure product states -> Neg=0, CCNR=1 exactly
    worstN, worstC = 0.0, 0.0
    for _ in range(200):
        a = r.normal(size=DS) + 1j * r.normal(size=DS)
        b = r.normal(size=NM) + 1j * r.normal(size=NM)
        rho = dm(np.kron(a, b))
        worstN = max(worstN, abs(negativity(rho)))
        worstC = max(worstC, abs(realign_ccnr(rho) - 1.0))
    print(f"  [C-a product pure]     max|Neg|={worstN:.2e}  max|CCNR-1|={worstC:.2e}")
    # C-b: random separable mixtures -> CCNR <= 1
    worst = -np.inf
    for _ in range(200):
        rho = np.zeros((D, D), complex)
        k = r.integers(2, 8)
        p = r.dirichlet(np.ones(k))
        for i in range(k):
            a = r.normal(size=DS) + 1j * r.normal(size=DS)
            b = r.normal(size=NM) + 1j * r.normal(size=NM)
            rho += p[i] * dm(np.kron(a, b))
        worst = max(worst, realign_ccnr(rho))
    print(f"  [C-b separable mix]    max CCNR = {worst:.4f} (must be <= 1)")
    # C-c: NPT reference — maximally entangled rank-3 in 3x5
    psi = np.zeros(D, complex)
    for i in range(3):
        psi[i * NM + i] = 1 / np.sqrt(3)
    rho = dm(psi)
    print(f"  [C-c max-ent rank-3]   Neg={negativity(rho):.4f}  CCNR={realign_ccnr(rho):.4f} (expect 1.0, 3.0)")
    # KQ0(ii) demonstrators: PPT-entangled states EXIST on 3x5 (embedded 3x3)
    def embed(rho9):
        out = np.zeros((D, D), complex)
        for i in range(3):
            for k in range(3):
                for j in range(3):
                    for l in range(3):
                        out[i * NM + k, j * NM + l] = rho9[i * 3 + k, j * 3 + l]
        return out
    # Horodecki activation family sigma_a
    P = dm(np.array([1, 0, 0, 0, 1, 0, 0, 0, 1], complex))
    sp = sum(dm(np.eye(9, dtype=complex)[i]) for i in (1, 5, 6)) / 3   # |01>,|12>,|20>
    sm = sum(dm(np.eye(9, dtype=complex)[i]) for i in (3, 7, 2)) / 3   # |10>,|21>,|02>
    print("  [KQ0(ii) sigma_a family, embedded 3x3->3x5]  (sep a<=3 | BOUND 3<a<=4 | NPT a>4)")
    for a in (2.5, 3.2, 3.6, 4.0, 4.5):
        rho = embed((2 / 7) * P + (a / 7) * sp + ((5 - a) / 7) * sm)
        print(f"    a={a:.1f}: Neg={negativity(rho):+.4f}  CCNR={realign_ccnr(rho):.4f}"
              + ("  <-- PPT yet entangled" if 3 < a <= 4 else ""))
    # Tiles UPB state
    e = np.eye(3)
    s2 = 1 / np.sqrt(2)
    tiles = [np.kron(e[0], s2 * (e[0] - e[1])), np.kron(e[2], s2 * (e[1] - e[2])),
             np.kron(s2 * (e[0] - e[1]), e[2]), np.kron(s2 * (e[1] - e[2]), e[0]),
             np.kron(np.ones(3) / np.sqrt(3), np.ones(3) / np.sqrt(3))]
    rho9 = (np.eye(9) - sum(dm(t) for t in tiles)) / 4
    rho = embed(rho9)
    print(f"  [KQ0(ii) Tiles UPB]    Neg={negativity(rho):+.4f}  CCNR={realign_ccnr(rho):.4f}"
          f"  (PPT-entangled by construction)")

# ================= KQ2/KQ3: null geometry + verdict pair ==============
MAGFUN = lambda r: np.abs(r.normal(1, 0.3, D)) + 0.1   # canonical ZC150 ensemble

def seed_rho_bars(fr, k_align, seed, sweeps=160, burn=60):
    """paired triple: A = engine stationary, B/C = two independent iid-phase nulls
       with the SAME magnitudes and the same sample count."""
    rng = np.random.default_rng(70_000 + seed)
    theta = rng.uniform(0, 2 * np.pi, M)
    omega = rng.normal(0, SIGMA_OM, M)
    mags = MAGFUN(rng)
    mp = make_lift_perm(rng)
    global K_ALIGN
    K_saved, K_ALIGN = K_ALIGN, k_align
    A = np.zeros((D, D), complex); n = 0
    for t in range(sweeps):
        theta, nf, r = step_nodes(theta, omega, fr, rng)
        if t >= burn:
            A += dm(lift_state(theta, mags, mp)); n += 1
    K_ALIGN = K_saved
    A /= n
    rng2 = np.random.default_rng(90_000 + seed)
    B = sum(dm(mags * np.exp(1j * rng2.uniform(0, 2 * np.pi, D))) for _ in range(n)) / n
    C = sum(dm(mags * np.exp(1j * rng2.uniform(0, 2 * np.pi, D))) for _ in range(n)) / n
    return A, B, C

def kq23(fr, k_align=0.5, seeds=30, label=""):
    dT, dC, dN, dL = [], [], [], []
    offA, offB = [], []
    for s in range(seeds):
        A, B, C = seed_rho_bars(fr, k_align, s)
        dT.append(trace_dist(A, B) - trace_dist(C, B))
        dC.append(realign_ccnr(A) - realign_ccnr(B))
        dN.append(negativity(A) - negativity(B))
        dL.append(pt_lambda_min(A) - pt_lambda_min(B))
        od = ~np.eye(D, dtype=bool)
        offA.append(np.abs(A[od]).mean()); offB.append(np.abs(B[od]).mean())
    out = {}
    for name, v in (("excessT", dT), ("dCCNR", dC), ("dNeg", dN), ("dLmin", dL)):
        v = np.array(v); m, e = v.mean(), v.std(ddof=1) / np.sqrt(len(v))
        out[name] = (m, e, "DEF" if abs(m) > 3 * e else "null")
    print(f"  [{label} fire={fr} K={k_align}] " +
          " | ".join(f"{k}={m:+.5f}±{e:.5f}[{v}]" for k, (m, e, v) in out.items()))
    print(f"      mean|offdiag|: engine={np.mean(offA):.5f}  null={np.mean(offB):.5f}")
    return out

if __name__ == "__main__":
    kq01()
    print("== KQ2/KQ3: paired stationary-vs-null at the rho_bar level ==")
    v1 = kq23(0.1, label="verdict")
    v2 = kq23(0.4, label="verdict")
    print("== KQ3-C attribution panel (unconditional) ==")
    a1 = kq23(0.1, k_align=0.0, label="attrib K=0")
    a2 = kq23(0.9, label="attrib high-f")

# ===== KQ3-D (pre-committed BEFORE run, this session): window-scaling =====
# fire=0.1; K in {0.5, 0.0}; W in {100, 400, 1600} post-burn samples.
# Verdicts: ARTIFACT if excess observables decay monotonically by >=3x from
# W=100 to W=1600 toward the matched-null baseline; PLATEAU (genuine measure
# structure) if excess at W=1600 stays > 3*sem. K=0 plateau must be 0 by
# construction (no locking) — it is the artifact yardstick.
def seed_rho_bars_W(fr, k_align, seed, W, burn=60):
    rng = np.random.default_rng(70_000 + seed)
    theta = rng.uniform(0, 2 * np.pi, M)
    omega = rng.normal(0, SIGMA_OM, M)
    mags = MAGFUN(rng)
    mp = make_lift_perm(rng)
    global K_ALIGN
    K_saved, K_ALIGN = K_ALIGN, k_align
    A = np.zeros((D, D), complex); n = 0
    for t in range(burn + W):
        theta, nf, r = step_nodes(theta, omega, fr, rng)
        if t >= burn:
            A += dm(lift_state(theta, mags, mp)); n += 1
    K_ALIGN = K_saved
    A /= n
    rng2 = np.random.default_rng(90_000 + seed)
    B = sum(dm(mags * np.exp(1j * rng2.uniform(0, 2 * np.pi, D))) for _ in range(n)) / n
    C = sum(dm(mags * np.exp(1j * rng2.uniform(0, 2 * np.pi, D))) for _ in range(n)) / n
    return A, B, C

def kq3d(fr=0.1, seeds=30):
    for k_align in (0.5, 0.0):
        print(f"  -- K={k_align} --")
        for W in (100, 400, 1600):
            dT, dC2, dN = [], [], []
            for s in range(seeds):
                A, B, C = seed_rho_bars_W(fr, k_align, s, W)
                dT.append(trace_dist(A, B) - trace_dist(C, B))
                dC2.append(realign_ccnr(A) - realign_ccnr(B))
                dN.append(negativity(A) - negativity(B))
            line = []
            for name, v in (("excessT", dT), ("dCCNR", dC2), ("dNeg", dN)):
                v = np.array(v); m, e = v.mean(), v.std(ddof=1) / np.sqrt(len(v))
                line.append(f"{name}={m:+.5f}±{e:.5f}[{'DEF' if abs(m)>3*e else 'null'}]")
            print(f"    W={W:5d}: " + " | ".join(line))
