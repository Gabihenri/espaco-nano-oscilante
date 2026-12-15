"""Etapa 177 — integração isolada DAG/cinemática, sem alterar motor canônico."""
import importlib.util
import sys
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent

def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module

dag = load("dag_etapa177", "prototipo_dag_jatos_etapa175.py")
ref = load("cinematica_ref_etapa177", "jatos_cinematicos_u_etapa152.py")
LazyJet = dag.LazyJet

N = 6
u = LazyJet((0, 1, 0, 0, 0, 0, 0))
one = LazyJet.constant(1, N)
sqrt3 = sp.sqrt(3)

x = (one-u)/(one+7*u)
ybar = 4*(one+3*u).sqrt()/(one+7*u)
rad = 25+58*u-51*u*u
S0 = (569+143*u-80*sqrt3*rad.sqrt())/(230*(-one-7*u))
R0 = (LazyJet.constant(17, N)-10*S0)/(8*sqrt3)
a = 1/sqrt3
b = sp.Rational(4,5)
P = sp.Integer(1)
Q = sp.Rational(7,10)
den = a*R0-b*(LazyJet.constant(Q, N)-S0-x)
sdotbar = b*P*S0*ybar/den

def compare(label, lazy, eager):
    actual = lazy.materialize().c
    expected = eager.c
    assert len(actual) == len(expected), (label, len(actual), len(expected))
    for n, (a, b) in enumerate(zip(actual, expected)):
        delta = sp.simplify(a-b)
        assert delta == 0, (label, n, delta)
    print(f"PASS: {label} — {len(actual)} coeficientes iguais exatamente.")

for name in ("x", "ybar", "S0", "R0", "den", "sdotbar"):
    compare(name, locals()[name], getattr(ref, name))

# Verificações estruturais: denominador localmente invertível e campo algébrico.
assert sp.simplify(den.materialize().c[0] - 2*sqrt3/3) == 0
assert sp.simplify(sdotbar.materialize().c[0] -
                   (sp.Rational(192,23)-sp.Rational(2276,575)*sqrt3)) == 0
print("PASS: den(0) != 0 e termo constante de Sdot/z coincidem.")
print("Limite: teste cinemático escalar isolado; não inclui vértices nem benchmark.")
