"""
c1_promotion_probe.py — Rule 8-bis criterion 1 (bridge reproduction) for
V23.0 "Sector Bridge" promotion B -> A.

QUESTION (single, pre-committed): does V23-flat reproduce the ZC176
registered tables (OBS-ZC176-01 / OBS-ZC176-02, Part S L6135-6200) under
BOTH mass laws, on the identical grid?

GRID (verbatim from Part S probebox L6106-6127):
  N in {100, 400, 1600}; seeds {2000, 2001, 2002}; 400 sweeps; k=20.
  Arm 1 (count):     gain=8 only (Phi is a passenger; gain moot by construction)
  Arm 2 (coherence): gains {8, 32}

METRICS (as registered):
  Fano(N_eff); CV(Omega) at sweep 399; median per-node ISI CV (nodes with
  >=2 ISIs); Pearson corr(Omega@200, fires in [200,400)).

PRE-COMMITTED VERDICT CONDITIONS (written before any grid run; read once
after the full grid; PWA-19):
  Registered targets:
    Arm1 per-N rows (Part S L6141-6149):
      N=100 : CV .045  Fano .024  ISI .39  corr -.62
      N=400 : CV .054  Fano .027  ISI .37  corr -.66
      N=1600: CV .069  Fano .033  ISI .35  corr -.54
    Arm2 ranges (Part S L6186-6199): Fano 117-186; corr +.72..+.91;
      ISI 1.05-1.39; CV(Om) 0.70-1.79.
  C1-PASS-STRONG: every Arm-1 seed-mean within +-0.005 (Fano, CV),
    +-0.03 (ISI), +-0.05 (corr) of its registered row; every Arm-2
    per-cell seed-mean inside the registered min-max range.
  C1-PASS: all values inside registered ranges widened by 10% relative.
  C1-KILL (any one suffices):
    - Arm-1 corr >= 0 or Fano > 0.5 in any cell (sub-Poisson lost)
    - Arm-2 Fano < 1 or corr <= 0 in any cell (inversion lost)
    - any value outside the widened range
  A KILL means criterion 1 FAILS and promotion is not proposed.

Seed note: seeds {2000-2002} are the ZC176 registered seeds, reused here
deliberately — this is a REPRODUCTION run (same-instrument comparison),
not a new N-scan; PWA-30 targets discovery scans, not bridge reruns.
r0 recorded per run (DEF-ZC175-01).
"""
import json, time
import numpy as np
import importlib.util, os

spec = importlib.util.spec_from_file_location(
    "V23", os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "CRF_Hybrid_V23_0_SectorBridge.py"))
V23 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(V23)

def metrics(r):
    lt_final = np.array([len(f) for f in r["fire_times"]], float)
    fano = r["fano_neff"]
    om = np.array(r["final_omega"])
    cv_om = om.std() / om.mean() if om.mean() > 0 else 0.0
    # median ISI CV
    iscv = []
    for f in r["fire_times"]:
        if len(f) >= 3:
            isi = np.diff(f)
            if isi.mean() > 0:
                iscv.append(isi.std() / isi.mean())
    isi_med = float(np.median(iscv)) if iscv else float('nan')
    # corr(Omega@200, fires in [200,400))
    om200 = np.array(r["omega_snaps"][200]["nodes"])
    fut = np.array([sum(1 for t in f if t >= 200) for f in r["fire_times"]], float)
    corr = float(np.corrcoef(om200, fut)[0, 1]) if om200.std() > 0 and fut.std() > 0 else 0.0
    return dict(fano=float(fano), cv_om=float(cv_om), isi=isi_med,
                corr=corr, r0=r["r0"])

grid = []
for law, gains in (("count", (8,)), ("coherence", (8, 32))):
    for g in gains:
        for N in (100, 400, 1600):
            for seed in (2000, 2001, 2002):
                grid.append((law, g, N, seed))

results = {}
t0 = time.time()
for law, g, N, seed in grid:
    r = V23.run(N, 20, g, seed, 400, mass_law=law, topology='flat',
                record=('r0', 'omega', 'fires', 'omega_nodes'))
    m = metrics(r)
    results[f"{law}_g{g}_N{N}_s{seed}"] = m
    print(f"{law:9s} g={g:2d} N={N:4d} s={seed}: Fano={m['fano']:8.3f} "
          f"CV={m['cv_om']:.3f} ISI={m['isi']:.3f} corr={m['corr']:+.3f} "
          f"r0={m['r0']:.4f}  [{time.time()-t0:.0f}s]")

json.dump(results, open("c1_probe_raw.json", "w"), indent=1)
print(f"\nRaw saved. Total {time.time()-t0:.0f}s. Verdict read separately (once).")
