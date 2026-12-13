"""
===============================================================================
  CRF Hybrid V21.5 — Appointment Instruments (the V21-class confirmation run)
===============================================================================
  Pre-registration: CRF_Simulator_Appointment_Card_v1.md (FROZEN before run).
  Targets committed in ZC121/ZC122 BEFORE any run; session is
  confirmation-class by construction.

  READ-ONLY OVERLAY on CRF_Hybrid_V21_3 (V21.4 pattern):
    - Base-class dynamics untouched (CRF-Specific Lock: ZERO items).
    - Instruments are pure functions of state; NO additional RNG draws
      → dynamics remain bit-identical to plain V21.3 at equal seed.

  INSTRUMENTS (spec frozen 2026-06-12, before reading any appointment value):

  I1 — Sync-wave period (PRED-ZC122-01)
    Per sweep: Kuramoto order parameter r(t) = |mean_i exp(j*Phi_i)|.
    Post-lock window (sweep >= W0): period via (a) autocorrelation first
    dominant peak, (b) FFT dominant frequency. Reported in SWEEPS, judged
    against the card's own band: 239.5 sw (T) / 236.6 sw (measured T_avg);
    event units via run-measured mean per-node wait reported alongside.
    TWO-CLOCK GUARD: N_fire(t) autocorrelation reported as the SEPARATE
    renewal channel (expected T_global ≈ 80–100 sw); peaks are labelled by
    channel and never cross-reported (PWA-14 guard, card §2).

  I2 — Peaked-component entropy (PRED-ZC122-02), TWO-SPEC READING
    At Crit-activity sweeps (threshold regime): per-node Shannon entropy of
    P_i split by component — peaked = Phase II (mass>1.3), uniform = Phase I.
    Pre-registered comparison values (all three reported, none adjudicated
    in advance):  T-ideal inversion 0.1315 | digamma-machinery inversion
    0.2747 | archived Born/digamma 0.3040 (Part B #21 / TLS v3).
    Mixture closure check: event H_after at Crit vs (1-f)H_u + f H_p.

  I3 — Rate pin (FS-ZC121 items 1–2)
    seam = mean K3_val over Crit, burn-in-passed events (engine's own log).
    Reading A (entropy):  seam = sqrt(3)*(1 - ln λ)  → λ_H = exp(1 - seam/√3)
    Reading B (sigma):    seam = sqrt(3)/λ           → λ_σ = √3 / seam
    Both must coincide and contain λ=1 within the run's own error bar.

  I4 — σ_pre/σ_post → √3  (FS-ZC121 item 3; GeomLock two-regime σ)
    Operational definition READ FROM SOURCE (Part B, Two-Regime σ box):
    σ(d_s) scatter of the spatial-d_s estimator, pre-threshold (N<N*≈503,
    bistability, 0.64) vs post-threshold (N≥N*, shot noise, 0.36).
    Instrument: multi-N runs; per-N pooled late-window per-sweep d_s scatter;
    ratio at the threshold pair. (Heavy half → external-run package.)

  I5 — Renewal-cycle sanity (fifth channel, card §2)
    T_global from N_fire(t) autocorrelation; healthy ≈ 80–100 sw.

  AUTHOR: Ougit Jarittum (ORCID 0009-0009-4451-6811)
          V21.5 instruments: Claude session, June 2026
===============================================================================
"""
from __future__ import annotations
import argparse, json, os, sys, time
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from CRF_Hybrid_V21_3 import (CRFHybridV21_3, CANONICAL, ACT_CRIT,
                              compute_audit, print_audit)

SQRT3 = np.sqrt(3.0)

# Card targets (frozen; from CRF_Simulator_Appointment_Card_v1.md)
CARD = {
    "T_wave_events":   2*np.pi / 0.9400248,    # 6.6841 events
    "T_wave_sw_T":     239.5,                  # T-form band centre
    "T_wave_sw_meas":  236.6,                  # measured-T_avg band centre
    "H_peak_T":        0.1315,                 # T-ideal inversion (ln 8)
    "H_peak_digamma":  0.2747,                 # digamma-H_unif inversion
    "H_peak_archived": 0.3040,                 # Part B #21 / TLS v3 Born value
    "sigma_ratio":     SQRT3,
    "T_global_band":   (80.0, 100.0),
}


class CRFHybridV21_5(CRFHybridV21_3):
    """V21.3 + appointment instruments. Dynamics bit-identical to base."""

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.inst_log: list[dict] = []

    def sweep(self, sweep_idx: int):
        out = super().sweep(sweep_idx)          # dynamics (incl. its RNG) first
        # ---- instruments: pure functions of state, no RNG ----
        z = np.exp(1j * self.Phi)
        r = float(np.abs(np.mean(z)))
        psi = float(np.angle(np.mean(z)))
        H_i = -(self.P * np.log(self.P + self.EPS)).sum(axis=1)
        m2 = self.node_mass > 1.3
        n2 = int(m2.sum())
        rec = {
            "sweep": int(sweep_idx),
            "r": r, "psi": psi,
            "N_fire": int(out[0]),
            "act_regime": int(out[3]),
            "fII_pop": n2 / self.N,
            "H_peaked_mean": float(H_i[m2].mean()) if n2 else None,
            "H_unif_mean":   float(H_i[~m2].mean()) if n2 < self.N else None,
        }
        self.inst_log.append(rec)
        return out


# ────────────────────────────────────────────────────────────────────────
# Post-run analysis
# ────────────────────────────────────────────────────────────────────────
def _autocorr_period(x: np.ndarray, lo: int, hi: int):
    """Dominant period of detrended series via autocorrelation peak in
    lag window [lo, hi]. Returns (lag, ac_value, full_ac)."""
    x = np.asarray(x, float)
    # detrend: subtract moving mean with window >> expected period? No —
    # window must be longer than the sought period; use global linear detrend
    t = np.arange(len(x))
    coef = np.polyfit(t, x, 1)
    xd = x - np.polyval(coef, t)
    xd -= xd.mean()
    ac = np.correlate(xd, xd, mode="full")[len(xd)-1:]
    ac /= (ac[0] if ac[0] != 0 else 1.0)
    hi = min(hi, len(ac)-1)
    if hi <= lo:
        return None, None, ac
    seg = ac[lo:hi]
    k = int(np.argmax(seg)) + lo
    return k, float(ac[k]), ac

def _fft_period(x: np.ndarray, p_lo: float, p_hi: float):
    """Dominant period via FFT power within period band [p_lo, p_hi] sweeps."""
    x = np.asarray(x, float)
    t = np.arange(len(x))
    xd = x - np.polyval(np.polyfit(t, x, 1), t)
    n = len(xd)
    f = np.fft.rfftfreq(n, d=1.0)
    P = np.abs(np.fft.rfft(xd))**2
    band = (f > 1.0/p_hi) & (f < 1.0/p_lo)
    if not band.any():
        return None, None
    idx = np.where(band)[0]
    k = idx[np.argmax(P[idx])]
    return (1.0/f[k]), float(P[k]/P[band].sum())

def analyze(sim: CRFHybridV21_5, W0: int = 150) -> dict:
    sw  = [s for s in sim.inst_log if s["sweep"] >= W0]
    res = {"W0": W0, "n_sweeps_window": len(sw), "card": CARD}

    # ── I1: wave channel on r(t) ──
    r = np.array([s["r"] for s in sw])
    lagA, acA, _ = _autocorr_period(r, lo=150, hi=400)     # wave band ~237±
    perF, fracF  = _fft_period(r, p_lo=150, p_hi=450)
    res["I1_wave"] = {
        "r_mean": float(r.mean()), "r_std": float(r.std()),
        "autocorr_period_sw": lagA, "autocorr_value": acA,
        "fft_period_sw": perF, "fft_band_power_frac": fracF,
        "target_band_sw": [CARD["T_wave_sw_meas"], CARD["T_wave_sw_T"]],
    }
    # also scan the renewal band on r(t) to label any 80–100 sw leakage
    lagR_r, acR_r, _ = _autocorr_period(r, lo=60, hi=130)
    res["I1_wave"]["renewal_band_on_r"] = {"lag": lagR_r, "ac": acR_r}

    # ── I5: renewal channel on N_fire(t) — separate clock ──
    nf = np.array([s["N_fire"] for s in sw], float)
    lagG, acG, _ = _autocorr_period(nf, lo=40, hi=160)
    perG, fracG  = _fft_period(nf, p_lo=40, p_hi=160)
    res["I5_renewal"] = {"autocorr_period_sw": lagG, "autocorr_value": acG,
                         "fft_period_sw": perG,
                         "target_band_sw": list(CARD["T_global_band"])}

    # event-unit conversion from the run's own clock (reported, not primary)
    ev = [e for e in sim.event_log if e["burn_in_pass"] and e["sweep"] >= W0]
    Tw = np.array([e["T_inter"] for e in ev if 0 < e["T_inter"] < 10000], float)
    res["run_clock"] = {"mean_node_wait_sw": float(Tw.mean()) if len(Tw) else None,
                        "n_events_window": len(ev)}

    # ── I2: peaked-component entropy at Crit sweeps ──
    crit = [s for s in sw if s["act_regime"] == ACT_CRIT and s["H_peaked_mean"]]
    allm = [s for s in sw if s["H_peaked_mean"] is not None]
    use  = crit if len(crit) >= 5 else allm     # Crit rare post-lock; fall back, labelled
    Hp = np.array([s["H_peaked_mean"] for s in use], float)
    Hu = np.array([s["H_unif_mean"] for s in use if s["H_unif_mean"] is not None], float)
    res["I2_mixture"] = {
        "window": "Crit" if len(crit) >= 5 else "all_postlock(FALLBACK)",
        "n_sweeps": len(use),
        "H_peaked_meas": float(Hp.mean()), "H_peaked_std": float(Hp.std()),
        "H_unif_meas": float(Hu.mean()) if len(Hu) else None,
        "fII_pop_mean": float(np.mean([s["fII_pop"] for s in use])),
        "compare": {"T_ideal": CARD["H_peak_T"],
                    "digamma_inversion": CARD["H_peak_digamma"],
                    "archived_Born": CARD["H_peak_archived"]},
    }
    # mixture closure from events: H_after at Crit
    Ha_crit = np.array([e["H_after"] for e in sim.event_log
                        if e["act_regime"] == ACT_CRIT and e["burn_in_pass"]], float)
    if len(Ha_crit):
        res["I2_mixture"]["Ha_crit_events"] = float(Ha_crit.mean())

    # ── I3: rate pin from seam mean ──
    k3 = np.array([e["K3_val"] for e in sim.event_log
                   if e["act_regime"] == ACT_CRIT and e["burn_in_pass"]], float)
    if len(k3) >= 30:
        seam = k3.mean(); se = k3.std(ddof=1)/np.sqrt(len(k3))
        lamH = float(np.exp(1.0 - seam/SQRT3))
        lamS = float(SQRT3/seam)
        res["I3_rate_pin"] = {
            "n_events": int(len(k3)),
            "seam_mean": float(seam), "seam_se": float(se),
            "seam_gap_vs_sqrt3_pct": float((seam-SQRT3)/SQRT3*100),
            "lambda_entropy_reading": lamH,
            "lambda_sigma_reading": lamS,
            "readings_coincide_gap": float(abs(lamH-lamS)),
            "lambda_se_propagated": float(se/SQRT3),   # both readings, 1st order
        }
    return res


def main():
    ap = argparse.ArgumentParser(description="CRF V21.5 appointment run")
    ap.add_argument("--N", type=int, default=500)
    ap.add_argument("--seed", type=int, default=777)
    ap.add_argument("--sweeps", type=int, default=2400)
    ap.add_argument("--out_dir", type=str, default="/home/claude/v21/appt")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    tag = f"N{args.N}_s{args.seed}_sw{args.sweeps}"

    sim = CRFHybridV21_5(N=args.N, seed=args.seed)
    sim.run(max_sweeps=args.sweeps, verbose=not args.quiet)
    res = analyze(sim)

    with open(f"{args.out_dir}/V21_5_appt_{tag}.json", "w") as f:
        json.dump(res, f, indent=2, default=str)
    # raw series for figures
    np.savez_compressed(f"{args.out_dir}/V21_5_series_{tag}.npz",
        sweep=np.array([s["sweep"] for s in sim.inst_log]),
        r=np.array([s["r"] for s in sim.inst_log]),
        N_fire=np.array([s["N_fire"] for s in sim.inst_log]),
        fII=np.array([s["fII_pop"] for s in sim.inst_log]),
        Hp=np.array([s["H_peaked_mean"] or np.nan for s in sim.inst_log]),
        Hu=np.array([s["H_unif_mean"] or np.nan for s in sim.inst_log]))
    print(json.dumps(res, indent=2, default=str))
    print(f"\nWritten: {args.out_dir}/V21_5_appt_{tag}.json")

if __name__ == "__main__":
    main()
