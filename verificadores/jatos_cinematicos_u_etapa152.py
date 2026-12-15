"""Etapa 152 — jatos cinemáticos exatos em u=z².

Executar da raiz:
    python verificadores/jatos_cinematicos_u_etapa152.py

Requer SymPy. Importa o motor Jet da Etapa 151.
Esta etapa deriva a cinemática escalar; ainda não o vértice completo.
"""
import importlib.util
import sys
from pathlib import Path
import sympy as sp

source = Path(__file__).with_name("jatos_formais_u_etapa151.py")
spec = importlib.util.spec_from_file_location("jatos151", source)
mod = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = mod  # dataclasses exige registro durante exec_module
spec.loader.exec_module(mod)
Jet = mod.Jet

N = 6
u = Jet.variable(N)
one = Jet.constant(1, N)
sqrt3 = sp.sqrt(3)

# t=-1-u; x=(1-u)/(1+7u); y=z*ybar(u), signed analytic branch.
x = (one-u)/(one+7*u)
ybar = 4*(one+3*u).sqrt()/(one+7*u)

# The radicand in S0 simplifies exactly to 25+58u-51u².
rad = 25+58*u-51*u*u
S0 = (569+143*u-80*sqrt3*rad.sqrt())/(230*(-one-7*u))
R0 = (17-10*S0)/(8*sqrt3)
a = 1/sqrt3
b = sp.Rational(4,5)
P = sp.Integer(1)
Q = sp.Rational(7,10)
den = a*R0-b*(Q-S0-x)

# Since y=z*ybar(u), Sdot=z*sdotbar(u).
sdotbar = b*P*S0*ybar/den

def check_coefficients(jet, expected, label):
    for n, value in enumerate(expected):
        delta = sp.simplify(jet.c[n]-value)
        assert delta == 0, (label, n, delta)

if __name__ == "__main__":
    check_coefficients(x, [1,-8,56,-392,2744,-19208,134456], "x")
    check_coefficients(ybar, [4,-22,sp.Rational(299,2),-sp.Rational(4159,4),
                              sp.Rational(232499,32),-sp.Rational(3253285,64),
                              sp.Rational(91076671,256)], "ybar")
    check_coefficients(S0, [
        -sp.Rational(569,230)+40*sqrt3/23,
        sp.Rational(384,23)-1168*sqrt3/115,
        -sp.Rational(2688,23)+195936*sqrt3/2875,
        sp.Rational(18816,23)-34043344*sqrt3/71875
    ], "S0")

    assert sp.simplify(den.c[0]-2*sqrt3/3) == 0
    assert sp.simplify(sdotbar.c[0]-(sp.Rational(192,23)-sp.Rational(2276,575)*sqrt3)) == 0

    # Every coefficient remains in Q(sqrt(3)): reduction modulo r²-3.
    r = sp.Symbol("r")
    for name, jet in (("x",x),("ybar",ybar),("S0",S0),
                      ("R0",R0),("den",den),("sdotbar",sdotbar)):
        for coeff in jet.c:
            reduced = sp.Poly(sp.together(coeff).as_numer_denom()[0].subs(sqrt3,r),r)
            assert sp.degree(reduced,r) <= 1, (name, coeff)

    print("PASS: jatos cinemáticos exatos até u^6.")
    print("den(0) =", sp.simplify(den.c[0]), " != 0")
    print("Sdot/z at u=0 =", sp.simplify(sdotbar.c[0]))
    for name, jet in (("x",x),("y/z",ybar),("S0",S0),
                      ("R0",R0),("den",den),("Sdot/z",sdotbar)):
        print("\\n"+name+":")
        for n, coeff in enumerate(jet.c):
            print(f"  [{n}] {sp.simplify(coeff)}")
