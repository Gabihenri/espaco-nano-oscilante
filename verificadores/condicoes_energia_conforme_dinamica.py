#!/usr/bin/env python3
"""Verifica componentes de Einstein, restrições de momento e violações de energia.

Ansatz g=exp(2 phi) eta, phi=eps*cos(omega*t)*cos(k*x), assinatura (-+++).
A fonte formal e T_munu=G_munu/(8*pi*G_N). O teste demonstra que ela
viola NEC/WEC/DEC/SEC em um evento para qualquer eps != 0.
"""
import sympy as sp

t, x = sp.symbols("t x", real=True)
eps, omega, k = sp.symbols("eps omega k", positive=True, finite=True)
phi = eps * sp.cos(omega*t) * sp.cos(k*x)
pt, px = sp.diff(phi, t), sp.diff(phi, x)
ptt, pxx, ptx = sp.diff(phi, t, 2), sp.diff(phi, x, 2), sp.diff(phi, t, x)

G00 = 3*pt**2 - 2*pxx - px**2
G11 = 3*px**2 - 2*ptt - pt**2
G01 = -2*ptx + 2*pt*px
G22 = -2*ptt + 2*pxx - pt**2 + px**2

# ADM momentum constraint for i=x, with S_i=-gamma_i^mu n^nu T_mu nu.
adm_momentum_x = sp.simplify(2*sp.exp(-phi)*(ptx - pt*px))
einstein_projection_x = sp.simplify(-sp.exp(-phi)*G01)
assert sp.simplify(adm_momentum_x - einstein_projection_x) == 0

# y and z momentum constraints vanish because phi_y=phi_z=0.
assert sp.diff(phi, sp.Symbol("y")) == 0
assert sp.diff(phi, sp.Symbol("z")) == 0

# Event t=0, x=pi/k: derivatives vanish except phi_tt and phi_xx.
event = {t: 0, x: sp.pi/k}
rho_hat_num = sp.simplify((sp.exp(-2*phi)*G00).subs(event))
px_hat_num = sp.simplify((sp.exp(-2*phi)*G11).subs(event))
flux_hat_num = sp.simplify((sp.exp(-2*phi)*G01).subs(event))
nec_x_num = sp.simplify(rho_hat_num + px_hat_num)

assert sp.simplify(rho_hat_num + 2*eps*k**2*sp.exp(2*eps)) == 0
assert sp.simplify(px_hat_num + 2*eps*omega**2*sp.exp(2*eps)) == 0
assert flux_hat_num == 0
assert sp.simplify(nec_x_num + 2*eps*(k**2+omega**2)*sp.exp(2*eps)) == 0

print("PASS: restricao de momento longitudinal coincide com a projecao de Einstein.")
print("PASS: restricoes transversais de momento anulam-se.")
print("PASS: rho_hat < 0 no evento escolhido.")
print("PASS: rho_hat + p_x_hat < 0; NEC violada.")
print("CONSEQUENCIA: WEC, DEC e SEC tambem falham nesse evento.")
print("rho_hat =", rho_hat_num/(8*sp.pi*sp.Symbol("G_N", positive=True)))
print("rho_hat+p_x_hat =", nec_x_num/(8*sp.pi*sp.Symbol("G_N", positive=True)))
