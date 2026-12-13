# CRF ZC131 / ZC132 — Verification Script

**File:** `CRF_ZC131_132_Verification_v1.py`
**Author:** Ougit Jarittum (ORCID 0009-0009-4451-6811) · Zenodo 10.5281/zenodo.18977059
**Gauge:** T-canonical (d_s = 3, n_m = 5)
**Dependencies:** numpy only · **Run:** `python3 CRF_ZC131_132_Verification_v1.py`

Reproduces every machine result quoted in ZC131 and ZC132. Fixed seed
(`default_rng(0)`); each block self-checks with a PASS/FAIL line and the
script prints `ALL CHECKS PASS` on success.

## Result map (block → atomic unit)

| Block | Atomic unit | What it verifies |
|---|---|---|
| **T1** | LEM-ZC131-01 | negativity identical across reg-rep / DFT / random bases, though the PT *operator* residual is nonzero (DFT = 2/3) — basis-invariance is spectral |
| **T2** | THM-ZC131-02 | onset `p* = 1/(max(d_s,n_m)+1)` on 8 cuts × 3 bases; 2⊗2 recovers Werner 1/3 |
| **T3** | LEM-ZC132-01 | all 14 registered generators have operator-Schmidt rank 1 |
| **T4** | LEM-ZC132-01 | closure stays product-form (5000 random words, len 1–11) |
| **T5** | THM-ZC132-01 | δ-reachable set separable: max negativity ~1e-16 (pure + mixed) |
| **T6** | NOT-ZC132-01 | 3×5 lies outside the Horodecki PPT=separable zone {2×2, 2×3} |
| **T7** | THM-ZC132-01 | E4 cross-cut reachable-separable on 3⊗5, 2⊗3, 2⊗5, 3⊗3 |

## Pre-registered predictions (PWA-19, committed before output)

- T1: negativity equal across all bases; PT operator residual **nonzero** for DFT/random (the Good-Thomas mismatch is real but certifier-invisible).
- T2: onset = 1/(max+1) for every cut and basis.
- T3/T4: every generator and every word has operator-Schmidt rank 1.
- T5/T7: max reachable negativity ~ machine zero (1e-16).
- T6: 3×5 outside {2×2, 2×3} ⇒ bound entanglement geometrically possible.

All predictions confirmed on the committed run.
