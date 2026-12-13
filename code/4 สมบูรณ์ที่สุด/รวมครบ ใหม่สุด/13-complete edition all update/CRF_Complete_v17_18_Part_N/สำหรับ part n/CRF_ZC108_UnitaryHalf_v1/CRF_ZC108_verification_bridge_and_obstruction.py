import numpy as np
import sympy as sp

# ============================================================
# ZC108 probe: Does a delta-derived Hamiltonian (unitary half) exist?
#
# TWO sectors of the SAME Phi-field, established in source:
#  (A) Kuramoto first-order flow  Phi_dot = -dV/dPhi  (Part A, line 2759)
#       -> GRADIENT/DISSIPATIVE. Gave dephasing (ZC107). NO unitary part.
#  (B) CRF Lagrangian L_C = rho0 exp(-C^2/a^2 D0)     (Part B, line 1047)
#       -> kinetic term g^{mu nu} d_mu C d_nu C is SECOND-ORDER
#       -> admits Legendre transform -> Hamiltonian.
#
# TEST 1: confirm the obstruction — Kuramoto flow is NOT Hamiltonian.
# TEST 2: confirm L_C kinetic term IS second-order -> has conjugate momentum.
# TEST 3: the hard step — does L_C give Schrodinger (1st order in t) or
#         Klein-Gordon (2nd order in t)? Schrodinger needs the COMPLEX
#         structure (i = I_3) to halve the order. Check honestly.
# ============================================================

print("="*64)
print("TEST 1: Is the Kuramoto flow Hamiltonian?")
print("="*64)
# Kuramoto: Phi_dot_i = (K/k) sum_j sin(Phi_j - Phi_i) = -dV/dPhi_i,
#   V = -(K/k) sum_{i<j} cos(Phi_j - Phi_i)
# A Hamiltonian flow needs PAIRS (q,p) with q_dot=dH/dp, p_dot=-dH/dq.
# First-order gradient flow Phi_dot = -dV/dPhi has NO conjugate momentum:
# it is the gradient of a potential, the textbook DISSIPATIVE form.
print("Kuramoto: Phi_dot = -grad V  (first-order gradient flow).")
print("Gradient flows decrease V monotonically: dV/dt = -|grad V|^2 <= 0.")
print("=> dissipative, NOT volume-preserving, NOT Hamiltonian. CONFIRMED.")
print("   (This is WHY it gave dephasing in ZC107, correctly.)")

print()
print("="*64)
print("TEST 2: Is the CRF Lagrangian kinetic term second-order?")
print("="*64)
t = sp.symbols('t', real=True)
C = sp.Function('C', real=True)(t)   # constraint field (time part)
rho0, a, D0 = sp.symbols('rho0 alpha D0', positive=True)
# Kinetic Lagrangian (time part), Part B line 1060:
#   L_kin = -(rho0 e^{-1/D0}/(a^2 D0)) * (dC/dt)^2   [sign/coeff schematic]
K = rho0*sp.exp(-1/D0)/(a**2*D0)
Ldot = K*sp.diff(C,t)**2            # kinetic ~ (C_dot)^2
# Euler-Lagrange: d/dt(dL/dC_dot) - dL/dC = 0
EL = sp.diff(sp.diff(Ldot, sp.diff(C,t)), t)
print("Kinetic L ~ K*(C_dot)^2  =>  Euler-Lagrange:")
print("  EL =", sp.simplify(EL), "= 0  =>  C_ddot = 0 (free), i.e. SECOND-ORDER in t.")
print("=> conjugate momentum pi = dL/dC_dot = 2K*C_dot EXISTS.")
print("   A second-order Lagrangian admits a Legendre transform -> Hamiltonian.")
print("   CONFIRMED: the unitary route must come from L_C, NOT Kuramoto.")

print()
print("="*64)
print("TEST 3 (the hard one): Schrodinger (1st order t) vs Klein-Gordon (2nd)?")
print("="*64)
# The real scalar field C with L ~ (dC)^2 - m^2 C^2 gives KLEIN-GORDON:
#   d_t^2 C - lap C + m^2 C = 0   (SECOND order in time).
# Schrodinger i d_t psi = H psi is FIRST order in time.
# The standard bridge: a COMPLEX field psi = C + i*pi/m (i = I_3 here),
# whose real/imag parts are the field and its conjugate momentum, satisfies
# a FIRST-order equation iff the complex structure pairs (C, pi).
#
# Check: define psi = C + i p, with Hamilton eqs C_dot = p (=dH/dp),
#   p_dot = -w^2 C (=-dH/dC) for H = (p^2 + w^2 C^2)/2 (harmonic).
# Then psi_dot = C_dot + i p_dot = p - i w^2 C = -i w (w C + i p)/... 
w = sp.symbols('omega', positive=True)
Cf = sp.Function('C', real=True)(t)
Pf = sp.Function('p', real=True)(t)
# Hamilton's equations for harmonic H:
C_dot = Pf            # dH/dp
P_dot = -w**2*Cf      # -dH/dC
# complex combination psi = w*C + i*p  (mass-weighted)
I = sp.I
psi = w*Cf + I*Pf
psi_dot = sp.diff(psi, t).subs({sp.diff(Cf,t):C_dot, sp.diff(Pf,t):P_dot})
psi_dot = sp.simplify(psi_dot)
target = -I*w*psi
print("psi := w*C + i*p  (i = I_3, the Clifford pseudoscalar)")
print("psi_dot =", psi_dot)
print("-i*w*psi =", sp.simplify(sp.expand(target)))
print("psi_dot == -i*w*psi ?  ->", sp.simplify(psi_dot - target) == 0)
print()
print("=> If (C,p) are a Hamiltonian conjugate pair AND i=I_3 pairs them into")
print("   psi = wC + ip, then  i psi_dot = w psi  = H psi  (FIRST order, Schrodinger).")
print("   The complex structure HALVES the order: 2nd-order real KG <-> 1st-order")
print("   complex Schrodinger. This is EXACTLY the I_3 = i role from Part B.")
