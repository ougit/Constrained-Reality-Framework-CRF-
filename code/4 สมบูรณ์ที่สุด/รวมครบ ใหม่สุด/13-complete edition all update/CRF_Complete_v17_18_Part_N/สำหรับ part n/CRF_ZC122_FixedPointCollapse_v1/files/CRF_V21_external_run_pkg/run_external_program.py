"""
================================================================================
 CRF V21-class external-run program  (heavy half of the appointment session)
================================================================================
 Pre-registration: CRF_Simulator_Appointment_Card_v1.md (frozen).
 Run on the fast machine; send back the entire ./results/ directory.

 PROGRAM (edit WORKERS to your core count):
   A. I4 sigma profile  — N in PRE=[125,250,350,450], POST=[550,650,750,1000,1500]
                          x seeds [42,123,777,2024,31415], 800 sweeps each
   B. I1 long wave runs — N=500, 4800 sweeps, seeds [777,123,42,2024,31415]
                          (~20 wave cycles for tight period extraction)
================================================================================
"""
import subprocess, itertools, os, sys
from concurrent.futures import ProcessPoolExecutor

WORKERS = int(sys.argv[1]) if len(sys.argv) > 1 else 6
HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs("results/sigma", exist_ok=True)
os.makedirs("results/wave", exist_ok=True)

SEEDS_WAVE  = [42, 123, 777, 2024, 31415]
SEEDS_SIGMA = [42,123,777,2024,31415,7,11,13,17,19,23,29]  # 12/N — sigma needs across-seed scatter of run-mean ds
NS    = [125, 250, 350, 450, 550, 650, 750, 1000, 1500]

def sigma_job(args):
    N, s = args
    out = subprocess.run([sys.executable, f"{HERE}/run_sigma_profile.py",
                          str(N), str(s)], capture_output=True, text=True,
                         cwd=f"{HERE}/results")
    return f"sigma N={N} s={s}: {'OK' if out.returncode==0 else out.stderr[-200:]}"

def wave_job(s):
    out = subprocess.run([sys.executable,
                          f"{HERE}/CRF_Hybrid_V21_5_appointments.py",
                          "--N", "500", "--seed", str(s), "--sweeps", "4800",
                          "--quiet", "--out_dir", f"{HERE}/results/wave"],
                         capture_output=True, text=True)
    return f"wave s={s}: {'OK' if out.returncode==0 else out.stderr[-200:]}"

if __name__ == "__main__":
    jobs_s = list(itertools.product(NS, SEEDS_SIGMA))
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        for msg in ex.map(sigma_job, jobs_s):
            print(msg, flush=True)
        for msg in ex.map(wave_job, SEEDS_WAVE):
            print(msg, flush=True)
    print("ALL DONE — send back ./results/")
