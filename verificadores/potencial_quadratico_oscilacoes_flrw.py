#!/usr/bin/env python3
"""Verificacoes simbolicas para V(chi)=m^2 chi^2/2 em FLRW."""
import sympy as sp

t, m, A, delta = sp.symbols("t m A delta", positive=True, real=True)
G = sp.symbols("G_N", positive=True)
a = sp.Function("a")(t)
chi = sp.Function("chi")(t)
H = sp.diff(a, t) / a

V = sp.Rational(1, 2) * m**2 * chi**2
rho = sp.Rational(1, 2) * sp.diff(chi, t)**2 + V
p = sp.Rational(1, 2) * sp.diff(chi, t)**2 - V
kg = sp.diff(chi, t, 2) + 3*H*sp.diff(chi, t) + m**2*chi

# Klein-Gordon implies covariant fluid continuity.
continuity = sp.simplify(
    sp.diff(rho, t) + 3*H*(rho+p) - sp.diff(chi, t)*kg
)
assert continuity == 0

# Harmonic, frozen-amplitude limit: average over one period.
theta = m*t + delta
chi_h = A*sp.cos(theta)
chid_h = sp.diff(chi_h, t)
kin = sp.Rational(1, 2)*chid_h**2
pot = sp.Rational(1, 2)*m**2*chi_h**2
period = 2*sp.pi/m
avg_kin = sp.simplify(sp.integrate(kin, (t, 0, period))/period)
avg_pot = sp.simplify(sp.integrate(pot, (t, 0, period))/period)
avg_pressure = sp.simplify(avg_kin-avg_pot)
assert sp.simplify(avg_kin - m**2*A**2/4) == 0
assert sp.simplify(avg_pot - m**2*A**2/4) == 0
assert avg_pressure == 0

print("PASS: Klein-Gordon quadratica implica continuidade.")
print("PASS: media da energia cinetica = m^2 A^2/4.")
print("PASS: media da energia potencial = m^2 A^2/4.")
print("PASS: pressao media nula no limite harmonico de amplitude congelada.")
print("ESCOPO: media de um periodo; regime cosmologico requer m/H >> 1.")
