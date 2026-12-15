"""Etapa 116 — completude da família COM para L+L -> T+L.
Execute da raiz: python verificadores/verificar_completude_cinematica_com_etapa116.py
Dependência: SymPy.
"""
import sympy as sp

rho, theta, a, b = sp.symbols("rho theta a b", positive=True, real=True)
r = sp.simplify(2*a/(a+b))
ex = sp.Matrix([1, 0])
n = sp.Matrix([sp.cos(theta), sp.sin(theta)])

# All momenta incoming; physical incoming L,L and outgoing T,L are
# represented with negative energies and reversed spatial momenta.
k0 = rho*ex
k1 = -rho*ex
k2 = -rho*r*n
k3 = rho*r*n
w0, w1, w2, w3 = a*rho, a*rho, -b*rho*r, -a*rho*r

assert sp.simplify(k0+k1+k2+k3) == sp.zeros(2, 1)
assert sp.simplify(w0+w1+w2+w3) == 0
assert sp.simplify((w2 + b*sp.sqrt(k2.dot(k2)))) == 0
assert sp.simplify((w3 + a*sp.sqrt(k3.dot(k3)))) == 0

Q = sp.simplify(-(k0+k2))
Omega = sp.simplify(-(w0+w2))
Q2 = sp.trigsimp(sp.simplify(Q.dot(Q)))
D = sp.factor(Omega**2-a**2*Q2)
D_expected = 2*a**2*r*rho**2*(sp.cos(theta)-1)

assert sp.trigsimp(D-D_expected) == 0
assert sp.simplify(sp.diff(D, theta).subs(theta, 0)) == 0
assert sp.simplify(sp.diff(D, rho).subs(theta, 0)) == 0
assert sp.simplify(sp.diff(D, theta, 2).subs(theta, 0)
                   + 2*a**2*r*rho**2) == 0

# u = 1-cos(theta) is a natural transfer-deficit variable.
u = sp.symbols("u", nonnegative=True)
D_u = sp.simplify(D_expected.subs(sp.cos(theta), 1-u))
assert sp.simplify(D_u + 2*a**2*r*rho**2*u) == 0

print("PASS: exact spatial momentum conservation.")
print("PASS: exact energy conservation.")
print("PASS: outgoing L/T dispersion relations.")
print("PASS: D_L = 2 a^2 r rho^2 (cos(theta)-1).")
print("PASS: D_L = -2 a^2 r rho^2 u, u=1-cos(theta).")
print("PASS: angular derivative vanishes at forward configuration.")
print("Scope: complete two-body center-of-momentum family for incoming equal-speed L modes")
print("and outgoing T+L modes; not the general non-COM kinematic manifold.")
