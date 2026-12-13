import mpmath as mp
mp.mp.dps = 40

# ===== Canonical CRF constants (T-canonical, from corpus) =====
ds = mp.mpf(3); nm = mp.mpf(5); n = mp.mpf(8); Z15 = mp.mpf(15)
Ks = 1 - mp.e**(mp.mpf(-1)/n)          # K* = 1 - e^{-1/8}
D0 = n*(1 - mp.e**(mp.mpf(-1)/n))      # D0 = n(1-e^{-1/n})
phi = (1+mp.sqrt(5))/2                  # golden ratio
phi2 = phi**2

# ===== ε floors (corpus exact values) =====
eps_univ = n*Ks**2*phi2/(2*(n-1)*mp.e)    # ε_univ = nK*^2 φ²/[2(n-1)e]  (ZC69)
# sector floors via Born-chain weights C_EM=1+x, C_W=1+2x, x=n·eps_univ
x = n*eps_univ
C_EM = 1+x; C_W = 1+2*x
eps_EM = eps_univ*(C_EM/C_W)**(mp.mpf(1)/4)   # ZC70
eps_W  = eps_univ*(C_W/C_EM)**(mp.mpf(1)/4)

print("=== Corpus floor values (machine precision) ===")
print(f"eps_univ  = {mp.nstr(eps_univ,8)}   (corpus 0.007599)")
print(f"eps_EM    = {mp.nstr(eps_EM,8)}     (corpus 0.007494)")
print(f"eps_W     = {mp.nstr(eps_W,8)}      (corpus 0.007703-705)")
print(f"GM(EM,W)  = {mp.nstr(mp.sqrt(eps_EM*eps_W),8)}  == eps_univ? {mp.nstr(mp.sqrt(eps_EM*eps_W)-eps_univ,3)}")

# ===== The observed bracket and the +0.08% offset =====
eps_SC_obs = mp.mpf('0.007605')
offset = eps_SC_obs/eps_univ - 1
print(f"\n=== The +0.08% offset (the residual ZC85/86 'closed' near-formal) ===")
print(f"eps_SC (obs) = {mp.nstr(eps_SC_obs,8)}")
print(f"eps_SC/eps_univ - 1 = {mp.nstr(offset*100,5)} %   (corpus +0.080%)")

# Channel ratios from FIND-ZC85-02
EM_ch = mp.mpf('0.0009')   # +0.09% (corpus rounded)
W_ch  = mp.mpf('0.00069')  # +0.069%
print(f"\nGM of channel ratios sqrt((1+EMch)(1+Wch))-1 = {mp.nstr((mp.sqrt((1+EM_ch)*(1+W_ch))-1)*100,4)} %")

# ===== PROBE: is the offset a clean closed form in CRF constants? =====
# The offset ~ 0.00080. Search small combos. This is the genuinely-open piece:
# a closed form for the running-shift magnitude (ZC86 left it near-formal).
target = offset
print(f"\n=== Closed-form search for offset = {mp.nstr(target,8)} ===")
cands = {
  "K*^2":         Ks**2,
  "K*^2/2":       Ks**2/2,
  "eps_univ/D0":  eps_univ/D0,
  "eps_univ·K*":  eps_univ*Ks,
  "K*/(n·n_m)":   Ks/(n*nm),
  "1/(2·n_m·Z15)":1/(2*nm*Z15),
  "eps_univ/(ds·...)": eps_univ/ds,
  "K*^3":         Ks**3,
  "eps_univ²·n":  eps_univ**2*n,
  "K*²·ds/(2n)":  Ks**2*ds/(2*n),
  "(K*/n)·... ":  Ks/n*Ks,
  "ds·eps_univ²": ds*eps_univ**2,
}
for name,val in sorted(cands.items(), key=lambda kv: abs(kv[1]-target)):
    gap = abs(val-target)/target*100
    mark = "  <<< CLOSE" if gap<2 else ""
    print(f"  {name:18s} = {mp.nstr(val,6)}  gap {mp.nstr(gap,4)}%{mark}")
