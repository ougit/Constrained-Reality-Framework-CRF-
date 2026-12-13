#!/usr/bin/env python3
"""
zc196_field_probe.py  --  Probe class (Governance Manifest v2.4, Taxonomy Sec 0)
One paper, one arc; does NOT enter the Rule 8 registry.

Pre-committed kill conditions (PWA-19), registered before any output was read:

  KILL-F1  factorisation uniqueness.  If any rival split of w_k into
           (field) x (projection) reproduces BOTH known vectors
           v1 = (0,21,36,15) and v2 = (24,42,18,0), THM-ZC196-02 dies.
  KILL-F2  field endpoints.  If M_0 = n or M_{d_s} = n_m fails at any
           d in 2..7, COR-ZC196-01 dies.
  KILL-F3  space share.  If M_1 != d_s (n-1) at any d in 2..7,
           COR-ZC196-02 dies.
  KILL-F4  gauge marking.  If sum(v1) = n(n+1) holds family-wide,
           OBS-ZC196-01 must NOT be marked gauge-dependent.

Exact integer arithmetic throughout. No engine. No RNG. No seeds.
"""
from math import comb

D_RANGE = range(2, 8)


def field(d):
    n = 2 ** d
    return [comb(d, k) * (n - k) for k in range(d + 1)]


def face_active(d):
    return [k * m for k, m in enumerate(field(d))]


def face_passive(d):
    return [(d - k) * m for k, m in enumerate(field(d))]


def report():
    out = []
    out.append("=== field M_k = C(d,k)(n-k) ===")
    for d in D_RANGE:
        n, nm = 2 ** d, 2 ** d - d
        M = field(d)
        out.append(f"  d={d} n={n} n_m={nm}  M={M}")

    out.append("")
    out.append("=== KILL-F2 : endpoints ===")
    f2 = all(field(d)[0] == 2 ** d and field(d)[d] == 2 ** d - d for d in D_RANGE)
    out.append(f"  M_0 == n and M_d == n_m for all d in 2..7 : {f2}")

    out.append("")
    out.append("=== KILL-F3 : space share ===")
    f3 = all(field(d)[1] == d * (2 ** d - 1) for d in D_RANGE)
    out.append(f"  M_1 == d(n-1) for all d in 2..7 : {f3}")

    out.append("")
    out.append("=== KILL-F1 : rival splits at the gauge ===")
    d, n = 3, 8
    A = field(3)
    B = [comb(d, k) * k for k in range(d + 1)]
    out.append(f"  split A  field C(d,k)(n-k) = {A}")
    out.append(f"           x k     -> {[k*A[k] for k in range(d+1)]}")
    out.append(f"           x (d-k) -> {[(d-k)*A[k] for k in range(d+1)]}")
    out.append(f"  split B  field C(d,k)k     = {B}")
    out.append(f"           x (n-k) -> {[(n-k)*B[k] for k in range(d+1)]}")
    out.append(f"           x k     -> {[k*B[k] for k in range(d+1)]}")
    v1, v2 = [0, 21, 36, 15], [24, 42, 18, 0]
    a_ok = [k*A[k] for k in range(d+1)] == v1 and [(d-k)*A[k] for k in range(d+1)] == v2
    b_ok = [(n-k)*B[k] for k in range(d+1)] == v1 and [k*B[k] for k in range(d+1)] == v2
    out.append(f"  A reproduces both faces : {a_ok}")
    out.append(f"  B reproduces both faces : {b_ok}")

    out.append("")
    out.append("=== closure and sums ===")
    for d in D_RANGE:
        n = 2 ** d
        M, va, vp = field(d), face_active(d), face_passive(d)
        closure = all(va[k] + vp[k] == d * M[k] for k in range(d + 1))
        out.append(f"  d={d}: sum M={sum(M)}  sum v1={sum(va)}  n(n+1)={n*(n+1)}"
                   f"  v1==n(n+1)? {sum(va)==n*(n+1)}  sum v2={sum(vp)}"
                   f"  closure {closure}")

    out.append("")
    out.append("=== KILL-F4 : is sum(v1) = n(n+1) family-wide? ===")
    f4 = all(sum(face_active(d)) == 2 ** d * (2 ** d + 1) for d in D_RANGE)
    out.append(f"  holds for all d in 2..7 : {f4}   (False => OBS gauge-marked)")

    out.append("")
    out.append("=== rejected: drift construction (recorded, not used) ===")
    Pv1 = list(reversed(face_active(3)))
    drift = [face_passive(3)[i] - Pv1[i] for i in range(4)]
    out.append(f"  P v1 = {Pv1}   v2 - P v1 = {drift}")
    out.append("  arithmetic correct; obtained by solving backward from v2 (G2). "
               "Not used in any result.")
    return "\n".join(out)


if __name__ == "__main__":
    print(report())
