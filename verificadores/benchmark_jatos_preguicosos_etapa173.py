"""Etapa 173 — benchmark de vértices com teste preguiçoso corrigido.

A única correção em relação à Etapa 171 é validar coeficientes por
simplificação exata das diferenças, sem exigir que expand() reescreva
árvores Add construídas com evaluate=False.
"""
import os
os.environ["ENO_SKIP_PHYSICAL_MATRIX"] = "1"

import importlib.util
import sys
import time
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent


def mark(message):
    print(f"{time.strftime('%H:%M:%S')} ETAPA173: {message}", flush=True)


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


mark("carregando estado físico de referência")
physical = load("physical_jets_etapa154_etapa173", HERE / "vertices_fisicos_jatos_etapa154.py")
alg = physical.alg
Jet = physical.Jet


def lazy_add(self, other):
    other = self._coerce(other)
    return Jet(tuple(sp.Add(a, b, evaluate=False) for a, b in zip(self.c, other.c)))


def lazy_mul(self, other):
    other = self._coerce(other)
    n = self.order
    coeffs = []
    for k in range(n + 1):
        terms = [self.c[j] * other.c[k-j] for j in range(k + 1)]
        coeffs.append(sp.Add(*terms, evaluate=False) if len(terms) > 1 else terms[0])
    return Jet(tuple(coeffs))


def assert_coefficients(actual, expected, label):
    actual, expected = tuple(actual), tuple(map(sp.sympify, expected))
    if len(actual) != len(expected):
        raise AssertionError((label, "comprimento", len(actual), len(expected)))
    differences = tuple(sp.simplify(a-b) for a, b in zip(actual, expected))
    if any(delta != 0 for delta in differences):
        raise AssertionError((label, "diferenças", differences))


probe_a = Jet((sp.Integer(1), sp.Integer(2), sp.Integer(3)))
probe_b = Jet((sp.Integer(4), sp.Integer(5), sp.Integer(6)))
assert_coefficients(lazy_mul(probe_a, probe_b).c, (4, 13, 28), "convolução")
assert_coefficients(lazy_add(probe_a, probe_b).c, (5, 7, 9), "soma")
mark("teste unitário corrigido aprovado")

Jet.__add__ = lazy_add
Jet.__mul__ = lazy_mul
Jet.__radd__ = lazy_add
Jet.__rmul__ = lazy_mul
mark("aritmética preguiçosa ativada; iniciando V_L")


def scalar_vertex(waves, t, label):
    total = alg.Dual.constant(0)
    for i in range(3):
        j, k = [n for n in range(3) if n != i]
        ki, wi, ei = waves[i]
        kj, wj, ej = waves[j]
        kk, wk, ek = waves[k]
        mark(f"{label}: parcela {i+1}/3, C_i")
        C = wj * wk - alg.dot(kj, kk)
        mark(f"{label}: parcela {i+1}/3, produtos de polarização")
        bracket = (
            2 * alg.dot(ki, ei) * alg.dot(ej, ek)
            + t * (
                alg.dot(ei, ej) * alg.dot(ki, ek)
                + alg.dot(ei, ek) * alg.dot(ki, ej)
            )
        )
        mark(f"{label}: parcela {i+1}/3, contribuição")
        contribution = (C * bracket) * (4 * sp.I)
        total = total + contribution
        mark(f"{label}: parcela {i+1}/3 concluída")
    return total


start = time.perf_counter()
VL = scalar_vertex(physical.waves_left, physical.dconst(physical.t), "V_L")
mark(f"V_L concluído em {time.perf_counter()-start:.3f}s")
start = time.perf_counter()
VR = scalar_vertex(physical.waves_right, physical.dconst(physical.t), "V_R")
mark(f"V_R concluído em {time.perf_counter()-start:.3f}s")
start = time.perf_counter()
F = VL.derivative * VR.value
mark(f"produto F construído em {time.perf_counter()-start:.3f}s")
print(f"Jatos F: parte par com {len(F.even.c)} coeficientes; parte ímpar com {len(F.odd.c)} coeficientes.", flush=True)
print("PASS: construção preguiçosa concluída; paridade e equivalência matricial permanecem por verificar.", flush=True)
