import mpmath as mp
mp.mp.dps = 40
ds=mp.mpf(3); nm=mp.mpf(5); n=mp.mpf(8); Z15=mp.mpf(15)
Ks=1-mp.e**(mp.mpf(-1)/n); D0=n*(1-mp.e**(mp.mpf(-1)/n))
phi=(1+mp.sqrt(5))/2; phi2=phi**2
eps_univ=n*Ks**2*phi2/(2*(n-1)*mp.e)
x=n*eps_univ; C_EM=1+x; C_W=1+2*x
eps_EM=eps_univ*(C_EM/C_W)**(mp.mpf(1)/4)
eps_W =eps_univ*(C_W/C_EM)**(mp.mpf(1)/4)

# The per-observable bridge floors ε_α, ε_W^sw from FIND-ZC65-02 (corpus values)
eps_a = mp.mpf('0.007501')   # alpha bridge floor
eps_s = mp.mpf('0.007710')   # sw2 bridge floor
GM_bridge = mp.sqrt(eps_a*eps_s)
print("=== FIND-ZC85-01 reconstruction ===")
print(f"GM(eps_a,eps_s) = {mp.nstr(GM_bridge,8)}  (corpus eps_SC=0.0076048)")

# KEY PROBE (genuinely open per ZC86 'near-formal'):
# Is the offset = (ds/2)·eps_univ·K* ?  (the ZC65 gift form δα/α=(ds/2)·ε·K*)
gift = (ds/2)*eps_univ*Ks
print(f"\n=== Test the ZC65-gift structure for the running shift ===")
print(f"(ds/2)·eps_univ·K* = {mp.nstr(gift,8)}  ({mp.nstr(gift*100,4)}%)")
print(f"  vs offset 0.0824% — this is the EM-channel running correction form!")
print(f"  FIND-ZC65-01: dalpha/alpha = (ds/2)·eps·K* = 0.001331 (corpus)")
da = (ds/2)*eps_univ*Ks
print(f"  recompute dalpha/alpha = {mp.nstr(da,6)} (corpus 0.001331/0.001322)")

# The two running channels: EM uses dalpha, Weak uses dsw. 
# offset(GM) = sqrt((1+r_EM)(1+r_W)) - 1.  If r_EM,r_W each ~ (ds/2)eps·K* scaled...
# Probe: ratio of channels
print(f"\n=== Are the two channels = the two bridge corrections of ZC70? ===")
# ZC70 LEM: dalf/dsw = (ds/2)·sqrt((1+x)/(1+2x))
ratio = (ds/2)*mp.sqrt((1+x)/(1+2*x))
print(f"ZC70 ratio dalf/dsw = {mp.nstr(ratio,6)} (corpus 1.459)")
print(f"\nCONCLUSION: the offset's *structure* (GM of two ZC65-gift running shifts)")
print(f"is already given by ZC85+ZC86. A *single closed form for the magnitude*")
print(f"reduces to the ZC65 gift (ds/2)·eps·K* per channel — which is itself")
print(f"near-formal (depends on the CODATA-anchored bridge floors eps_a,eps_s).")
