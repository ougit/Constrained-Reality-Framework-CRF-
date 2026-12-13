import numpy as np

# ============================================================
# ZC109 probe (user hint: R1 Wave). Does the R1 layer supply the confining/
# oscillatory structure ZC108 found missing?
#
# SOURCE FACTS (read, not assumed):
#  - R1 (Wave): Phi = propagating D_KL, condition 0 < D_KL < theta_eff,
#    cost T(R1) = eps0^2 Sigma_inv dt  (Part A line 2896). CONTINUOUS cost.
#  - R0 (Current): J = grad Pr, D_KL=0, T=0. (the gradient flow, ZC108 LEM)
#  - The wave amplitude F = (1+phi_var)(1+psi_grad), phi_var = Kuramoto phase
#    variance (Part A). Same Kuramoto field, in its propagating phase.
#
# KEY QUESTION: is R1 a TRUE second-order wave (restoring force, omega^2>0),
# or is "propagating" only transport of the same first-order/dissipative
# Kuramoto structure? A confining H needs omega^2 > 0.
#
# Three candidate readings of R1, tested for whether each gives omega^2>0:
# ============================================================

n = 8
alpha = np.log(2)
D0 = n*(1-np.exp(-1/n))
eps0 = 0.00755

print("="*64)
print("READING 1: R1 as overdamped transport of the R0 gradient flow")
print("="*64)
print("If R1 is just the R0 Kuramoto flow PROPAGATING spatially (reaction-")
print("diffusion of phase), the time part stays FIRST-ORDER:")
print("   d_t Phi = -grad_Phi V + D_spatial * lap_x Phi")
print("This is a parabolic (diffusion) equation: still dissipative, NO omega^2.")
print("=> Reading 1 does NOT supply a confining H. (Same obstruction as ZC108.)")
print()

print("="*64)
print("READING 2: R1 as a genuine second-order wave (hyperbolic)")
print("="*64)
print("If 'propagating D_KL' means a real wave d_t^2 Phi = c^2 lap_x Phi,")
print("then in Fourier space omega^2 = c^2 k^2 >= 0: oscillatory, conservative.")
print("BUT a pure wave d_t^2 Phi = c^2 lap Phi has NO MASS TERM => omega->0 as")
print("k->0 (no gap). The k=0 (spatially uniform) mode does NOT oscillate:")
print("omega^2(k=0) = 0. So even a genuine wave gives a confining H only for")
print("k>0 modes; the zero mode (the single-oscillator analogue we need for")
print("the qubit/two-level coherence) still has omega=0.")
print("=> Reading 2 supplies omega^2>0 ONLY for spatial modes k>0, NOT the")
print("   homogeneous mode. Partial.")
print()

print("="*64)
print("READING 3: R1 wave with the theta-threshold as restoring term")
print("="*64)
# The R1 condition is 0 < D_KL < theta_eff. The threshold theta = 1-e^{-D_KL/D0}
# acts as a NONLINEAR RESTORING term: below theta the wave is held in the
# 'possibility regime'. Linearize theta about an operating point D_KL = d*:
#   theta(D_KL) ~ theta(d*) + theta'(d*)(D_KL - d*)
# theta'(D_KL) = (1/D0) e^{-D_KL/D0} > 0 ALWAYS.
# A restoring force needs the SECOND derivative sign (curvature of an effective
# potential). theta'' = -(1/D0^2) e^{-D_KL/D0} < 0 ALWAYS (concave).
thetapp_sign = -1
print("theta(D_KL) = 1 - e^{-D_KL/D0}:  theta' > 0 (always), theta'' < 0 (always).")
print(f"  theta'(0) = 1/D0 = {1/D0:.4f} > 0")
print(f"  theta''(D_KL) = -(1/D0^2) e^{{-D_KL/D0}} < 0  (concave everywhere)")
print("A CONCAVE threshold gives a DESTABILIZING (anti-restoring) curvature,")
print("i.e. omega^2 < 0 again — the SAME tachyonic sign ZC108 found for rho_R.")
print("=> Reading 3 does NOT supply a confining H either. Consistent with ZC108.")
print()

print("="*64)
print("SYNTHESIS")
print("="*64)
print("""
R1 (Wave) is the RIGHT place to look (user's intuition is correct: it is the
ONLY layer in CRF where Phi is oscillatory/propagating rather than a pure
gradient flow). But:

  - Its TIME structure, if parabolic (Reading 1), is still dissipative.
  - If hyperbolic (Reading 2), it gives omega^2>0 only for SPATIAL modes k>0;
    the homogeneous (two-level/qubit) mode still has omega=0 — no gap.
  - The theta-threshold (Reading 3) is concave => anti-restoring (tachyonic),
    the SAME sign obstruction as rho_R in ZC108.

CONCLUSION: R1 SHARPENS the gap rather than closing it. The confining H needs
a MASS GAP (omega^2>0 at k=0). CRF's wave layer is GAPLESS (massless), and its
only curvature sources (rho_R, theta) are concave/tachyonic at the relevant
points. The missing piece is now even more precisely named:

   a delta-derived POSITIVE MASS GAP (omega^2>0 for the homogeneous mode).

The Phi/Psi pair remains the candidate: a two-field coupling CAN open a gap
(one field's gradient provides the other's restoring term) even when each
single field is gapless. This is the precise ZC109 -> ZC110 handoff.
""")
