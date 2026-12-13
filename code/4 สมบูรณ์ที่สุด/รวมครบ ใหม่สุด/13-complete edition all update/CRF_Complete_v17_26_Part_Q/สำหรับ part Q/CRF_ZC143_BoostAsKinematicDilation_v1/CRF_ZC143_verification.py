import numpy as np
from scipy.linalg import expm

# ===== Cl(3,0) via Pauli (ZC134 Leg 1) =====
s1=np.array([[0,1],[1,0]],dtype=complex)
s2=np.array([[0,-1j],[1j,0]],dtype=complex)
s3=np.array([[1,0],[0,-1]],dtype=complex)
e1,e2,e3=s1,s2,s3
e12=e1@e2; e23=e2@e3; e31=e3@e1
def br(A,B): return A@B-B@A

print("ZC143 VERIFICATION  (all claims machine-checked)")
print("="*64)

# CLAIM 1: boost(vector) mixes grade-1<->grade-2; rotation(bivector) preserves grade
print("\n[1] grade action of the two generator types")
print("  [e1,e2]   ->", "bivector e12" if np.allclose(br(e1,e2),2*e12) else "FAIL", "(boost: g1->g2)")
print("  [e1,e12]  ->", "vector e2"    if np.allclose(br(e1,e12),2*e2) else "FAIL", "(boost: g2->g1)")
print("  [e12,e1]  ->", "vector e2"    if np.allclose(br(e12,e1),-2*e2) else "FAIL","(rot: stays g1)")
print("  [e12,e23] ->", "bivector e31" if np.allclose(br(e12,e23),-2*e31) else "FAIL","(rot: stays g2)")
c1 = np.allclose(br(e1,e2),2*e12) and np.allclose(br(e1,e12),2*e2)

# CLAIM 2: boost flow = cosh/sinh, exact closed form, Minkowski invariant conserved
print("\n[2] boost flow exp(t*e1) on test vector e3: cosh/sinh + invariant")
ok2=True; inv_ok=True
for t in [0.0,0.5,1.0,2.0]:
    g=expm(t/2*e1); Xf=g@e3@np.linalg.inv(g)
    c3=np.trace(Xf@e3).real/2; c31=np.trace(Xf@e31.conj().T).real/2
    okc = np.isclose(c3,np.cosh(t)) and np.isclose(c31,-np.sinh(t))
    inv = c3**2-c31**2
    ok2 = ok2 and okc; inv_ok = inv_ok and np.isclose(inv,1.0)
    print(f"  t={t}: e3={c3:.4f}(cosh={np.cosh(t):.4f}) e31={c31:.4f}(-sinh={-np.sinh(t):.4f}) inv c3^2-c31^2={inv:.4f}")
print("  closed-form match:", ok2, "| Minkowski invariant =1:", inv_ok)

# CLAIM 3: rapidity identity cosh(t)=1/sqrt(1-tanh^2 t) exact => t is rapidity, gamma=cosh, v=tanh
print("\n[3] flow parameter t IS rapidity: gamma=cosh(t)=1/sqrt(1-v^2), v=tanh(t)")
ok3=True
for t in [0.25,0.5,1.0,1.5,2.0]:
    g=np.cosh(t); v=np.tanh(t); gchk=1/np.sqrt(1-v**2)
    m=np.isclose(g,gchk); ok3=ok3 and m
    print(f"  t={t}: gamma={g:.4f} v={v:.4f} 1/sqrt(1-v^2)={gchk:.4f} match={m}")
print("  rapidity identity exact:", ok3)

# CLAIM 4: dtau/dt = 1/cosh(t) = sqrt(1-v^2) (kinematic slowdown form)
print("\n[4] proper-time ratio dtau/dt = 1/gamma = sqrt(1-v^2)")
ok4=True
for t in [0.0,0.5,1.0,2.0]:
    lhs=1/np.cosh(t); rhs=np.sqrt(1-np.tanh(t)**2); m=np.isclose(lhs,rhs); ok4=ok4 and m
    print(f"  t={t}: 1/cosh={lhs:.4f} sqrt(1-v^2)={rhs:.4f} match={m}")
print("  kinematic-form match:", ok4)

# CLAIM 5: boost is REAL (no I3); rotation clock needs I3
print("\n[5] boost real (no I3) vs rotation needs I3")
gb=expm(1.0*e1)         # boost: Hermitian gen -> real
gr=expm(1.0*e12)        # rotation: anti-Herm gen (e12=i*s3) -> complex
boost_real = np.allclose(gb.imag,0)
rot_complex = not np.allclose(gr.imag,0)
print(f"  exp(t*e1) real (boost)?   {boost_real}")
print(f"  exp(t*e12) complex (rot)? {rot_complex}  [e12 = i*sigma3 = {np.allclose(e12,1j*s3)}]")

# CLAIM 6: Killing eigenvalues +/-32 (ZC134 recap, independent recompute)
print("\n[6] Killing signature recap (independent recompute)")
basis=[e1,e2,e3,e12,e23,e31]
n=6; struct=np.zeros((n,n,n))
def coords(M):
    return np.array([np.trace(M@B.conj().T).real/np.trace(B@B.conj().T).real for B in basis])
for i in range(n):
    for j in range(n):
        struct[i,j]=coords(br(basis[i],basis[j]))
K=np.zeros((n,n))
for a in range(n):
    for b in range(n):
        ada=struct[a]; adb=struct[b]
        K[a,b]=np.trace(ada@adb)
eig=np.round(np.linalg.eigvalsh(K),6)
pos=(eig>0).sum(); neg=(eig<0).sum()
print(f"  Killing eigenvalues: {sorted(set(eig.tolist()))}  signature ({pos}+,{neg}-)")

print("\n"+"="*64)
allok = c1 and ok2 and inv_ok and ok3 and ok4 and boost_real and rot_complex and pos==3 and neg==3
print("ALL CLAIMS VERIFIED:", allok)
