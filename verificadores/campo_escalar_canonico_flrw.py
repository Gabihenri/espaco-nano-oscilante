#!/usr/bin/env python3
"""Verificações simbólicas do campo escalar canônico homogêneo em FLRW.

Assinatura (-+++), ação EH + escalar canônico minimamente acoplado.
Confere continuidade a partir de Klein-Gordon, Raychaudhuri e aceleração.
"""
import sympy as sp

t = sp.symbols("t", real=True)
G = sp.symbols("G_N", positive=True)
a = sp.Function("a")(t)
chi = sp.Function("chi")(t)
V = sp.Function("V")
H = sp.diff(a, t) / a
chid = sp.diff(chi, t)
chidd = sp.diff(chi, t, 2)
Vchi = sp.diff(V(chi), chi)

rho = sp.Rational(1, 2)*chid**2 + V(chi)
p = sp.Rational(1, 2)*chid**2 - V(chi)
kg = chidd + 3*H*chid + Vchi

# Continuity equation is exactly KG multiplied by chi_dot.
continuity = sp.simplify(sp.diff(rho, t) + 3*H*(rho+p) - chid*kg)
assert continuity == 0

# Raychaudhuri plus Friedmann implies the standard acceleration equation.
Hdot = -4*sp.pi*G*chid**2
friedmann_rhs = 8*sp.pi*G*rho/3
accel_from_H = sp.simplify(friedmann_rhs + Hdot)
accel_expected = sp.Rational(8, 3)*sp.pi*G*(V(chi)-chid**2)
assert sp.simplify(accel_from_H - accel_expected) == 0

# Energy-condition identities.
nec = sp.simplify(rho+p)
dec_difference = sp.simplify(rho-p)
sec_combination = sp.simplify(rho+3*p)
assert nec == chid**2
assert dec_difference == 2*V(chi)
assert sec_combination == 2*(chid**2-V(chi))

print("PASS: continuidade decorre da equacao de Klein-Gordon.")
print("PASS: Raychaudhuri + Friedmann reproduzem a equacao de aceleracao.")
print("PASS: rho+p = chi_dot**2 >= 0 (NEC).")
print("PASS: rho-p = 2 V; DEC vale se V >= 0.")
print("PASS: rho+3p = 2(chi_dot**2 - V); SEC pode falhar durante aceleracao.")
print("ESCOPO: modelo canonico homogeneo FLRW; nao identifica o campo com phi.")
