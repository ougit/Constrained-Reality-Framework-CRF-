import numpy as np

# ============================================================
# AUDIT HEADER (read before trusting output, per PM-PROBE-A-CONTAM-01)
# Goal: derive nu_fire^run(r) from the OA phase distribution at coherence r,
#       WITHOUT using the contaminated early endpoint (0.1) and WITHOUT
#       inverting the branch (that would be PWA-14/PWA-19 circularity).
# Inputs are delta-constants ONLY. No fitted parameters. No target value baked in.
# Two things this script must NOT do:
#   (1) assume a shape for nu(r) and read it back  -> we compute OA moments directly
#   (2) anchor on 0.1                              -> we only anchor on sqrt(phi)/n
# Self-check: closed forms are verified against numerical integration; if they
#   disagree the closed form is WRONG (a caught bug), not the numerics.
# ============================================================

phi   = (1+np.sqrt(5))/2
sphi  = np.sqrt(phi)
n     = 8
Kst   = 0.117503
eps   = 0.00755
sigPsi2 = (eps*(n+2)/np.sqrt(2*n+3))**2
Tavg  = 2*n*Kst/((n-1)*eps)
nu_eq = sphi/(n*Tavg)
rstar = 0.997
theta = Kst*sphi                      # mind threshold K* sqrt(phi)
F1    = sigPsi2/(1-(n+1)/(n+2))

print("=== delta-constant inputs ===")
print(f"sqrt(phi)={sphi:.6f}  n={n}  K*={Kst}  eps={eps}")
print(f"sigPsi^2={sigPsi2:.6e}  T_avg={Tavg:.4f}")
print(f"nu_eq (anchor) = sqrt(phi)/(n T_avg) = {nu_eq:.6f}/sweep   tau_fire={1/nu_eq:.2f}")
print(f"threshold theta=K* sqrt(phi)={theta:.6f}   F1={F1:.6f}   branch(r*)={Kst*(1-rstar**2)/2:.6e}")
print(f"lambda_eq = sqrt(phi)/n = {sphi/n:.6f} per T_avg ;  1-r*^2={1-rstar**2:.6f}")

# ---- OA / wrapped-Cauchy phase density at coherence r (ZC126 Poisson kernel) ----
def f_OA(phi_ang, r):
    return (1/(2*np.pi))*(1-r**2)/(1-2*r*np.cos(phi_ang)+r**2)

# numerical grid
th = np.linspace(-np.pi, np.pi, 400001)
dth = th[1]-th[0]

print("\n=== OA distribution moments (numeric vs closed form) ===")
print(" r      norm     D_KL(f||U)  -ln(1-r^2)   <1-cos>   (1-r)    f(pi)*2pi   (1-r)/(1+r)")
for r in [0.05, 0.3, 0.6, 0.9, 0.97, 0.997]:
    f = f_OA(th, r)
    norm = np.trapezoid(f, th)
    # collective divergence from uniform
    Dkl = np.trapezoid(f*np.log(2*np.pi*f), th)
    Dkl_cf = -np.log(1-r**2)
    # mean phase divergence (node->mean-field)
    m1 = np.trapezoid(f*(1-np.cos(th)), th)
    # anti-aligned tail density
    fpi = f_OA(np.pi, r)*2*np.pi
    print(f"{r:5.3f}  {norm:.5f}  {Dkl:9.5f}  {Dkl_cf:9.5f}   {m1:.5f}  {1-r:.5f}   {fpi:.5f}    {(1-r)/(1+r):.5f}")

# ---- candidate nu_fire^run(r) shapes, each anchored ONLY at r* to nu_eq ----
def anchored(shape_fn, r):
    return nu_eq*shape_fn(r)/shape_fn(rstar)
shapes = {
    "A: (1-r^2)  [disorder-injection / branch-proportional]": lambda r: 1-r**2,
    "B: (1-r)    [mean phase divergence <1-cos>]"            : lambda r: 1-r,
    "C:(1-r)/(1+r)[anti-aligned tail density f(pi)]"         : lambda r: (1-r)/(1+r),
}
print("\n=== candidate nu_fire^run(r) (anchored at r*=0.997 -> nu_eq only) ===")
print(" r       shapeA      shapeB      shapeC")
for r in [0.05, 0.3, 0.6, 0.9, 0.97, 0.997]:
    row = "  ".join(f"{anchored(s,r):.6f}" for s in shapes.values())
    print(f"{r:5.3f}   {row}")

# ---- the discriminator: each shape implies Gamma=sig_step^2 * nu ; the branch is K*(1-r^2)/2.
#      Shape-vs-branch ratio is sig_step^2-INDEPENDENT (cancels in the r-shape).
print("\n=== shape(r)/branch_shape(r) , normalised to 1 at r* ; reveals the (1+r)-power family ===")
print("    (branch shape = (1-r^2). A matches by construction; B,C deviate by powers of (1+r))")
branch = lambda r: 1-r**2
print(" r        A/branch    B/branch    C/branch    (1+r)      (1+r)^2")
for r in [0.05, 0.3, 0.6, 0.9, 0.97, 0.997]:
    def ratio(s):
        return (s(r)/branch(r))/(s(rstar)/branch(rstar))
    print(f"{r:5.3f}    {ratio(shapes['A: (1-r^2)  [disorder-injection / branch-proportional]']):.5f}     "
          f"{ratio(shapes['B: (1-r)    [mean phase divergence <1-cos>]']):.5f}     "
          f"{ratio(shapes['C:(1-r)/(1+r)[anti-aligned tail density f(pi)]']):.5f}     "
          f"{(1+r)/(1+rstar):.5f}    {((1+r)/(1+rstar))**2:.5f}")
