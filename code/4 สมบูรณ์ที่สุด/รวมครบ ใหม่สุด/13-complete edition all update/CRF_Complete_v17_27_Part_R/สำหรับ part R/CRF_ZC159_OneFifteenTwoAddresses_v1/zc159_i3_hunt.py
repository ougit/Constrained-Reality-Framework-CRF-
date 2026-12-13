import numpy as np
from math import gcd

# K5a: Cl(3,0) via Pauli -- I3 = s1 s2 s3, I3^2 = -1
s1=np.array([[0,1],[1,0]],dtype=complex)
s2=np.array([[0,-1j],[1j,0]],dtype=complex)
s3=np.array([[1,0],[0,-1]],dtype=complex)
I3=s1@s2@s3
print("K5a I3 = s1s2s3 =", "i*Id" if np.allclose(I3,1j*np.eye(2)) else I3)
print("    I3^2 = -Id:", np.allclose(I3@I3, -np.eye(2)))

# K5b: Cl(3,1) via Dirac gammas (signature +---), I4 = g0g1g2g3
I2=np.eye(2); Z2=np.zeros((2,2))
g0=np.block([[I2,Z2],[Z2,-I2]])
def gk(sk): return np.block([[Z2,sk],[-sk,Z2]])
g1,g2,g3=gk(s1),gk(s2),gk(s3)
# verify Clifford relations {g_mu,g_nu} = 2 eta
eta=np.diag([1,-1,-1,-1])
ok=all(np.allclose(g@h+h@g, 2*eta[m,n]*np.eye(4))
       for m,g in enumerate([g0,g1,g2,g3]) for n,h in enumerate([g0,g1,g2,g3]))
I4=g0@g1@g2@g3
print("K5b Clifford relations Cl(3,1):", ok, "; I4^2 = -Id:", np.allclose(I4@I4,-np.eye(4)))
print("    I4 = g0*(g1g2g3): I4 == g0 @ (g1@g2@g3):", np.allclose(I4, g0@(g1@g2@g3)))

# K5c: grade polynomial identity
from math import comb
P4=[comb(4,k) for k in range(5)]            # (1+x)^4 grades of Cl(p,q), p+q=4
spec=[1,4,6,4]
print("K5c Cl(4) grades:", P4, "; minus pseudoscalar grade:", P4[:4], "== spectrum:", P4[:4]==spec)
P3=[comb(3,k) for k in range(4)]
print("    Cl(3) grades:", P3, "sum =", sum(P3), "= n = 8:", sum(P3)==8)

# K3a: n_m = 2d-1 mod 4 for all odd d
print("K3a n_m=2d-1 mod 4, d odd 3..21:", [(d,(2*d-1)%4) for d in range(3,22,2)])

# K3b: inert/split in Z[i]: p inert iff p%4==3; subfamily d=3 mod 4
def gauss_class(p):
    return "inert" if p%4==3 else ("split" if p%4==1 else "ramified")
print("K3b gauge (3,5):", gauss_class(3), "/", gauss_class(5))
print("    subfamily d=7: (7,13):", gauss_class(7), "/", gauss_class(13))
print("    d=11: (11,21=3*7): 11", gauss_class(11), "/ 21 composite (3*7 both inert)")
print("    5 = (2+i)(2-i):", (2+1j)*(2-1j))

# K4: v5 roots modulus vs Fourier phases
r5=np.roots([2,2,1])
print("K4 v5 roots:", np.round(r5,6), "moduli:", np.round(np.abs(r5),6), "(1/sqrt2 =",round(1/np.sqrt(2),6),") -> NOT unit-modulus phases")

# bonus: v5 as norm in R[i]: ((1+x)+ix)((1+x)-ix)
import numpy.polynomial.polynomial as P
a=P.polymul([1,1+1j],[1,1-1j])  # careful ordering: poly (1+x)+ix = 1+(1+i)x
print("norm check ((1)+(1+i)x)((1)+(1-i)x) =", np.real_if_close(a), "= v5 (1,2,2):", np.allclose(np.real(a),[1,2,2]))
