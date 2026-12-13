"""I4 — sigma_pre/sigma_post multi-N profile (GeomLock two-regime sigma).
Per N x seed: 800-sweep V21.3 run; sigma = late-window per-sweep d_s scatter.
Pre-threshold N<N*~503 vs post-threshold N>=N*. Read-only use of base engine."""
import sys, json, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from CRF_Hybrid_V21_3 import CRFHybridV21_3

def one(N, seed, sweeps=800):
    sim = CRFHybridV21_3(N=N, seed=seed)
    for s in range(sweeps):
        sim.sweep(s)
    ds = [r["ds_spatial"] for r in sim.sweep_log
          if r["ds_spatial"] is not None and r["sweep"] >= sweeps//2]
    return {"N": N, "seed": seed, "n": len(ds),
            "ds_mean": float(np.mean(ds)), "ds_std": float(np.std(ds, ddof=1))}

if __name__ == "__main__":
    N = int(sys.argv[1]); seed = int(sys.argv[2])
    out = one(N, seed)
    print(json.dumps(out))
    os.makedirs("sigma", exist_ok=True)
    with open(f"sigma/sig_N{N}_s{seed}.json", "w") as f:
        json.dump(out, f)
