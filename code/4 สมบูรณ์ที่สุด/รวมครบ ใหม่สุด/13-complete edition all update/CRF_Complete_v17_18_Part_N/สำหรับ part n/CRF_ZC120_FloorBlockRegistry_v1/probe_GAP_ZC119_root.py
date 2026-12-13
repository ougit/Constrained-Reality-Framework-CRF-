#!/usr/bin/env python3
# PROBE: GAP-ZC119-01(1) -- derive the root carryover (why 1/sqrt(d_s)
# attaches to the per-event toll).
# Route under test: DIMENSIONAL CLOSURE through the event's entropy unit.
#   kappa is dimensionless; the integral's per-event value is nats/event;
#   the corpus-derived nats-per-event scale is the Resolution event's own
#   entropy, K3: (H_a + H_b)/2 = sqrt(d_s)  [Derived, 0.003%].
#
# PRE-COMMITTED KILL CONDITIONS:
#   K1. Value-blind forcing: the argument selects the divisor by UNITS and
#       corpus tier, never by value. The scan below is a falsification
#       check only (PWA-14 guard).
#   K2. Sector-blind: ONE divisor must serve kappa_C and kappa_R
#       simultaneously. A divisor that lands one and misses the other dies.
#   K3. Consistency: result must keep kappa_R dimensionless in the
#       THM-ZC95-01 bridge.
#   K4. E4: promotion stops below DER while premise (C3) (the two-face
#       mean) and the K3 tier dependency remain.

import numpy as np, json

ds, n, N = 3, 8, 15
alpha = np.log(2)
out = {"probe": "GAP-ZC119-01(1) root carryover via event-entropy unit",
       "checks": {}}

# ---------------------------------------------------------------- V1
# K3 with corpus-measured entropies (CRF_MasterSystem):
Ha_meas, Hb_meas = 1.7925, 1.6717
k3 = (Ha_meas + Hb_meas) / 2
out["checks"]["V1_K3_corpus"] = {
    "mean_HaHb": k3, "sqrt_ds": float(np.sqrt(ds)),
    "gap_pct": round(abs(k3 - np.sqrt(ds))/np.sqrt(ds)*100, 4)}

# ---------------------------------------------------------------- V2
# K12 over-determination: H_b = pi/(2 D0), H_a = 2 sqrt(ds) - H_b,
# both from (D0, ds) alone. D0 = n(1 - e^{-1/n})  [K2, exact].
D0 = n * (1 - np.exp(-1/n))
Hb_pred = np.pi / (2 * D0)
Ha_pred = 2*np.sqrt(ds) - Hb_pred
out["checks"]["V2_K12_overdetermination"] = {
    "D0": float(D0), "Hb_pred": float(Hb_pred), "Hb_meas": Hb_meas,
    "Hb_gap_pct": round(abs(Hb_pred-Hb_meas)/Hb_meas*100, 3),
    "Ha_pred": float(Ha_pred), "Ha_meas": Ha_meas,
    "Ha_gap_pct": round(abs(Ha_pred-Ha_meas)/Ha_meas*100, 3),
    "note": "sharp falsifiable for V21-type sims: mean MUST stay sqrt(ds)"}

# ---------------------------------------------------------------- V3
# Unit closure, both sectors (the carryover itself):
tollC, tollR = np.log(n)/n, np.log(N)/N          # nats per event
kapC = tollC / np.sqrt(ds)
kapR = tollR / np.sqrt(ds)
out["checks"]["V3_unit_closure"] = {
    "kappa_C": float(kapC), "corpus_K7": 0.15007,
    "kappa_C_gap_pct": round(abs(kapC-0.15007)/0.15007*100, 4),
    "kappa_R": float(kapR), "extracted": 0.10447,
    "kappa_R_gap_pct": round(abs(kapR-0.10447)/0.10447*100, 3)}

# ---------------------------------------------------------------- V4
# SECTOR-BLIND inversion (the strong K2 test): what divisor does each
# sector DEMAND, independently?  x_C = tollC/0.15007, x_R = tollR/0.10447.
xC = tollC / 0.15007
xR = tollR / 0.10447
out["checks"]["V4_sector_blind_demand"] = {
    "divisor_demanded_by_kappa_C": float(xC),
    "divisor_demanded_by_kappa_R": float(xR),
    "sqrt_ds": float(np.sqrt(ds)),
    "xC_vs_sqrtds_pct": round(abs(xC-np.sqrt(ds))/np.sqrt(ds)*100, 3),
    "xR_vs_sqrtds_pct": round(abs(xR-np.sqrt(ds))/np.sqrt(ds)*100, 3),
    "note": "two independent sectors demand the same divisor to <0.25%"}

# ---------------------------------------------------------------- V5
# Falsification-check scan (NOT evidence; PWA-14 guard): every corpus
# quantity with plausible nats/event reading, applied to BOTH sectors.
beta = ds*np.sqrt(n*(n+1)*0.0019)  # K35 form needs eps0; use K11 instead:
beta_K11 = np.log(n)/D0
cands = {"sqrt_ds (K3 mean event entropy)": np.sqrt(ds),
         "H_a alone": Ha_meas, "H_b alone": Hb_meas,
         "ln n = ds*alpha": np.log(n), "d_s": float(ds),
         "alpha = ln 2": alpha, "beta (K11)": float(beta_K11),
         "1 (no divisor)": 1.0}
scan = {}
for name, x in cands.items():
    eC = abs(tollC/x - 0.15007)/0.15007*100
    eR = abs(tollR/x - 0.10447)/0.10447*100
    scan[name] = {"kappa_C_miss_pct": round(float(eC), 2),
                  "kappa_R_miss_pct": round(float(eR), 2),
                  "passes_BOTH_<0.5pct": bool(eC < 0.5 and eR < 0.5)}
out["checks"]["V5_divisor_scan_falsification_only"] = scan

# ---------------------------------------------------------------- V6
# Quantum-arc disambiguation: the MUB amplitude scale is 1/sqrt(|G|),
# NOT 1/sqrt(ds). Show conflation would fail badly (guard against a
# tempting wrong unification).
kapR_wrong = tollR / np.sqrt(N)
out["checks"]["V6_disambiguation_sqrtG_vs_sqrtds"] = {
    "kappa_R_if_divided_by_sqrt15": float(kapR_wrong),
    "miss_pct": round(abs(kapR_wrong-0.10447)/0.10447*100, 1),
    "note": "1/sqrt(|G|) (ZC117 MUB amplitudes) is a different object; conflation misses by ~33%"}

out["verdict"] = {
    "K1": "PASS (divisor selected by units + corpus tier; scan is falsification check only)",
    "K2": "PASS (both sectors independently demand x = sqrt(ds) to <0.25%; no other candidate passes both)",
    "K3": "PASS (nats/event / nats/event = dimensionless, matching the ZC95 bridge)",
    "K4": "RESPECTED: route named; remaining = (C3) two-face mean premise + K3 tier dependency -> stops below DER"}

print(json.dumps(out, indent=2, ensure_ascii=False))
with open("/home/claude/probe_GAP_ZC119_root_results.json", "w") as f:
    json.dump(out, f, indent=2, ensure_ascii=False)
