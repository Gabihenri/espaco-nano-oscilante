"""Etapa 171 — teste de aritmética preguiçosa para jatos.

A construção física existente é preservada. Antes de montar os vértices,
substitui-se apenas a soma/produto de coeficientes Jet por árvores SymPy
não expandidas. Esta etapa mede viabilidade; não certifica coeficientes.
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
    print(f"{time.strftime('%H:%M:%S')} ETAPA171: {message}", flush=True)

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod

mark("carregando estado físico de referência")
physical = load("physical_jets_etapa154_etapa171", HERE / "vertices_fisicos_jatos_etapa154.py")
alg = physical.alg
Jet = physical.Jet

# Substituições locais: nenhuma simplificação/expansão global é executada.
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

# Teste unitário da convolução truncada em uma série pequena.
probe_a = Jet((sp.Integer(1), sp.Integer(2), sp.Integer(3)))
probe_b = Jet((sp.Integer(4), sp.Integer(5), sp.Integer(6)))
assert tuple(sp.expand(x) for x in lazy_mul(probe_a, probe_b).c) == (4, 13, 28)
assert tuple(sp.expand(x) for x in lazy_add(probe_a, probe_b).c) == (5, 7, 9)
mark("teste unitário da soma e convolução preguiçosas aprovado")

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
