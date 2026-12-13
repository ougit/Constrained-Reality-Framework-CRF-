"""
ZC149 E1 — bit-identity test: arrow (choice) does NOT touch rate (firing).
Pre-committed (PWA-19): same base seed, policy=None vs nibbedha-heavy must
give BIT-IDENTICAL spontaneous firing + state checksum, and be non-vacuous
(agentive events > 0). PASS => charge/rate decoupling clean + no RNG confound.
Requires: CRF_Hybrid_V21_4_chargetracker.py and V21_3.py (shim of V21_3 base).
"""
import numpy as np
from CRF_Hybrid_V21_4_chargetracker import CRFHybridV21_4, RandomPolicy

def run(policy, tag, n_sweeps=120, N=100, seed=12345):
    np.random.seed(seed)
    sim = CRFHybridV21_4(N=N, policy=policy, sigma_crit=0.5)
    fires = [int(sim.sweep(s)[0]) for s in range(n_sweeps)]
    chk = float(np.sum(sim.P)) + float(np.sum(sim.node_mass))
    print(f"  [{tag}] fires={sum(fires)}  agentive={len(sim.agentive_log)}  checksum={chk:.10f}  B={int(sim.B.sum())}")
    return np.array(fires), chk, len(sim.agentive_log), int(sim.B.sum())

if __name__ == "__main__":
    print("=== ZC149 E1: bit-identity under opposite policies ===")
    f0,c0,a0,_  = run(None, "policy=None    ")
    nib = RandomPolicy(p_hana=0.05,p_thiti=0.05,p_visesa=0.10,p_nibbedha=0.80,rng_seed=7)
    f1,c1,a1,bn = run(nib,  "nibbedha-heavy ")
    thi = RandomPolicy(p_hana=0.05,p_thiti=0.80,p_visesa=0.10,p_nibbedha=0.05,rng_seed=7)
    _,_,_,bt    = run(thi,  "thiti-heavy    ")
    ident = bool(np.array_equal(f0,f1)) and abs(c0-c1) < 1e-12
    print()
    print(f"  firing identical: {np.array_equal(f0,f1)}  checksum diff: {abs(c0-c1):.2e}")
    print(f"  agentive (non-vacuous): {a1}   ledger divergence B: {bn} vs {bt}")
    print(f"  E1 VERDICT: {'PASS' if ident and a1>0 else 'FAIL/VACUOUS'}")
