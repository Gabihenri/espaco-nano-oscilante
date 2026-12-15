#!/usr/bin/env python3
"""Verificacoes simbolicas da forma de Mukhanov-Sasaki e da variavel Q."""
import sympy as sp

tau, k = sp.symbols("tau k", real=True)
a = sp.Function("a")(tau)
z = sp.Function("z")(tau)
v = sp.Function("v")(tau)
Q = sp.Function("Q")(tau)
M2 = sp.Function("M_Q_squared")(tau)
Hc = sp.diff(a, tau)/a

# Euler-Lagrange equation from L = 1/2[v'^2 - (k^2-z''/z)v^2].
L = sp.Rational(1, 2)*(sp.diff(v,tau)**2 - (k**2-sp.diff(z,tau,2)/z)*v**2)
EL = sp.simplify(sp.diff(sp.diff(L,sp.diff(v,tau)),tau)-sp.diff(L,v))
expected = sp.diff(v,tau,2)+(k**2-sp.diff(z,tau,2)/z)*v
assert sp.simplify(EL-expected) == 0

# Verify v=aQ maps Q''+2Hc Q'+(k^2+a^2 M_Q^2)Q=0
# to v''+(k^2+a^2 M_Q^2-a''/a)v=0.
qeq = sp.diff(Q,tau,2)+2*Hc*sp.diff(Q,tau)+(k**2+a**2*M2)*Q
v_substituted = sp.diff(a*Q,tau,2)+(k**2+a**2*M2-sp.diff(a,tau,2)/a)*(a*Q)
assert sp.simplify(v_substituted-a*qeq) == 0

print("PASS: variacao da acao quadratica produz a equacao de Mukhanov-Sasaki.")
print("PASS: transformacao v=a Q reproduz a equacao canonica para Q.")
print("ESCOPO: identidades formais; nao integra fundo nem demonstra estabilidade global.")
