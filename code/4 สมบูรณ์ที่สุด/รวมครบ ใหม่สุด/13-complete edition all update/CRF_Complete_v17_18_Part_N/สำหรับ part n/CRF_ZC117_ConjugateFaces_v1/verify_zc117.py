# ZC117 verification — finite Weyl-Heisenberg pair on the matter split
import numpy as np, math
def shift(n):
    M = np.zeros((n,n),complex)
    for j in range(n): M[(j+1)%n, j] = 1.0
    return M
def clock(n):
    return np.diag([np.exp(2j*np.pi*k/n) for k in range(n)])

X15, Z15 = shift(15), clock(15)
w15 = np.exp(2j*np.pi/15)

print("=== Check 1: exact Weyl commutation Z15 X15 = w15 X15 Z15 ===")
print("holds:", np.allclose(Z15@X15, w15*(X15@Z15)))

print("\n=== Check 2: sector factorization of the commutation under CRT ===")
crt = [(k%3,k%5) for k in range(15)]; pos = {p:p[0]*5+p[1] for p in crt}
P = np.zeros((15,15))
for k in range(15): P[pos[crt[k]],k]=1.0
X3,Z3,X5,Z5 = shift(3),clock(3),shift(5),clock(5)
a = np.allclose(P@X15@P.T, np.kron(X3,X5))
# Z15 in group basis: diag(w15^k). Under CRT k -> (k mod 3, k mod 5): w15^k = w3^{a*5^{-1}...}
# direct check: is P Z15 P^T a product of sector clocks (with CRT exponents)?
PZ = P@Z15@P.T
# candidate: w15^k with k = CRT^{-1}(a,b) = 10a+6b mod 15 (since 10=5*inv(5,3)... check: 10 mod3=1,10mod5=0; 6mod3=0,6mod5=1)
cand = np.zeros((15,15),complex)
for A in range(3):
    for B in range(5):
        cand[pos[(A,B)],pos[(A,B)]] = w15**((10*A+6*B)%15)
b = np.allclose(PZ, cand)
# and w15^10 = w3 (since 10/15=2/3), w15^6 = w5 (6/15=2/5)? w15^10 = e^{2pi i 10/15}=e^{4pi i/3}=w3^2; w15^6=e^{4pi i/5}=w5^2
# so Z15 ~ Z3^2 (x) Z5^2 — a product of sector clocks (powers)
c = np.allclose(PZ, np.kron(np.diag([w15**(10*A%15) for A in range(3)]), np.diag([w15**(6*B%15) for B in range(5)])))
print(f"X15 = X3⊗X5: {a}; Z15 = (sector clock)⊗(sector clock) [Z3^2 ⊗ Z5^2]: {b and c} -> conjugacy lives per sector")

print("\n=== Check 3: the two eigenbases (G-face / G^-face) are mutually unbiased ===")
F = np.array([[np.exp(2j*np.pi*j*k/15)/np.sqrt(15) for k in range(15)] for j in range(15)])
ov = np.abs(F)**2
print(f"|<z_j|x_k>|^2 = 1/15 for all 225 pairs: {np.allclose(ov, 1/15)}")

print("\n=== Check 4: Maassen–Uffink entropic floor H_G + H_G^ >= ln 15 ===")
rng = np.random.default_rng(15)
def H(p):
    p = p[p>1e-15]; return float(-(p*np.log(p)).sum())
mins = []
for _ in range(20000):
    psi = rng.normal(size=15)+1j*rng.normal(size=15); psi/=np.linalg.norm(psi)
    pZ = np.abs(psi)**2          # group (G) basis
    pX = np.abs(F.conj().T@psi)**2  # Fourier (G^) basis
    mins.append(H(pZ)+H(pX))
mn = min(mins)
print(f"min(H_G + H_G^) over 20000 random states = {mn:.6f} >= ln 15 = {math.log(15):.6f}: {mn >= math.log(15)-1e-9}")
e = np.zeros(15); e[0]=1.0   # sharp group state
print(f"basis state saturates: H_G + H_G^ = {H(np.abs(e)**2)+H(np.abs(F.conj().T@e)**2):.6f} = ln 15 exactly")

print("\n=== Check 5: the kappa echo ===")
ds = 3
kR = math.log(15)/(15*math.sqrt(ds))
print(f"kappa_R = ln(15)/(15*sqrt(3)) = {kR:.5f}  (corpus ZC101: 0.10423)")
print(f"numerator ln 15 = {math.log(15):.6f} = the two-face uncertainty floor (Check 4)")
print("-> kappa_R = (uncertainty floor of the conjugate faces) / (|Z15| * sqrt(d_s))  [OBS-grade echo]")
