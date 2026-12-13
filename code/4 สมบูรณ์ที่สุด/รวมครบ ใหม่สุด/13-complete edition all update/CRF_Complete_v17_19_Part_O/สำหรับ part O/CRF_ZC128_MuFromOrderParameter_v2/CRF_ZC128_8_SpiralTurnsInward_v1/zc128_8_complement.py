import math
# ZC128.8 verify: mu as complement of Derived Delta (ZC128.3); mu-block closure.
phi=(1+5**0.5)/2; sphi=phi**0.5; n=8; Kst=0.117503; eps=0.00755
p=(n+1)/(n+2); omp=1-p; wcyc=0.070; Tglob=2*math.pi/wcyc
Delta=lambda r: Kst*(1-r**2)/2          # disordering rate (Derived, ZC128.3)
mu   =lambda r: Kst*r**2/2              # growth rate = K*/2 - Delta (complement)
print(f"pillars: alpha=ln2={math.log(2):.5f} (Part L);  (1-p)=1/(n+2)={omp:.4f} (ZC109);  K*/2={Kst/2:.6f}")
for lbl,r in [("Face A (OU, r=0.974)",0.974),("Face B (op pt, r*=0.997)",0.997)]:
    D,M=Delta(r),mu(r)
    print(f"{lbl}: Delta={D:.6f}  mu=K*/2-Delta={Kst/2-D:.6f}=K*r^2/2={M:.6f}  sum={M+D:.6f}")
r=0.997; M=mu(r); J=M/2; A=M**0.5
print(f"\nmu(r*)={M:.4f}  in [0.011,0.070]? {0.011<=M<=0.070}  < wcyc? {M<wcyc}")
print(f"J_barami=mu/2={J:.4f}  in [0.0055,0.035]? {0.0055<=J<=0.035}")
print(f"sqrt(mu)={A:.4f}  (amplitude, GAP-ZC110-02)")
print(f"\nZC126 candidate 0.0555 = mu at Face A = {Kst/2-0.003:.4f}; operating = {M:.4f}: SAME running mu, two faces")
