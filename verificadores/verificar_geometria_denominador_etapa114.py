"""Etapa 114 — auditoria da degenerescência do denominador longitudinal.
Execute da raiz: python verificadores/verificar_geometria_denominador_etapa114.py
Dependência: SymPy.
Este teste verifica a identidade cinemática na família já usada; não
substitui uma parametrização completa do espaço de fase 2->2.
"""
import sympy as sp

a, b, theta = sp.symbols("a b theta", positive=True, real=True)
r = 2*a/(a+b)
Omega = b*r - a
Q2 = 1 + r**2 - 2*r*sp.cos(theta)
D = sp.factor(Omega**2 - a**2*Q2)
expected = 2*a**2*r*(sp.cos(theta)-1)

assert sp.simplify(D-expected) == 0
assert sp.simplify(D.subs(theta, 0)) == 0
assert sp.simplify(sp.diff(D, theta).subs(theta, 0)) == 0
assert sp.simplify(sp.diff(D, b).subs(theta, 0)) == 0
assert sp.simplify(sp.diff(D, theta, 2).subs(theta, 0)) == -2*a**2*r
assert sp.simplify(sp.diff(D, b, 2).subs(theta, 0)) == 0
assert sp.simplify(sp.diff(D, theta, b).subs(theta, 0)) == 0

series = sp.series(D, theta, 0, 6)
print("PASS: D_L = 2 a^2 r (cos(theta)-1), with r=2a/(a+b).")
print("PASS: D_L(theta=0,b)=0 for every admissible b>0.")
print("PASS: both first derivatives in (theta,b) vanish on theta=0.")
print("D_L expansion =", series)
print("Hessian at theta=0 =")
print(sp.hessian(D, (theta, b)).subs(theta, 0).applyfunc(sp.factor))
print("Scope: b is a theory parameter, not a second independent kinematic coordinate.")
print("No conclusion about the complete on-shell phase space or the full amplitude.")
