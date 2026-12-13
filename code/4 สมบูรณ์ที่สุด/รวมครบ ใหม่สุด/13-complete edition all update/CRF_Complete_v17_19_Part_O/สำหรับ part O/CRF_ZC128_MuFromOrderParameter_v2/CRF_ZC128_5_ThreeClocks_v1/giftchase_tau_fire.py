#!/usr/bin/env python3
# giftchase_tau_fire.py — ZC128.5 source-grounded verification (run separately)
# Forward closed-forms (zero free params), three-timescale resolution, honest
# non-closure of tau_c vs tau_fire. See session log for full narrative.
import numpy as np
n=8; eps0=0.00755; Kstar=1-np.exp(-1/n); p=(n+1)/(n+2); one_mp=1-p
phi=(1+np.sqrt(5))/2; sqrt_phi=np.sqrt(phi)
sigPsi=eps0*(n+2)/np.sqrt(2*n+3); sigPsi2=sigPsi**2; F1=sigPsi2/one_mp
T_avg=2*n*Kstar/((n-1)*eps0); Gamma_inf=Kstar*(1-0.997**2)/2
nu_fire=sqrt_phi*(n-1)*eps0/(2*n**2*Kstar); tau_fire=1/nu_fire
print("nu_fire =", round(nu_fire,6), "/sweep ; tau_fire =", round(tau_fire,1), "sw")
print("three timescales: tau_OU=%.1f  tau_R=%.1f  tau_fire=%.1f"%(1/one_mp,T_avg,tau_fire))
print("tau_c: early=%.1f late=%.3f (drops x%.1f) — OPPOSITE to tau_fire (rises). NOT closed."%(
    1/one_mp, Gamma_inf/sigPsi2, (1/one_mp)/(Gamma_inf/sigPsi2)))
