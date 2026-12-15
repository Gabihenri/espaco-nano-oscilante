"""Etapa 168 — diagnóstico isolado da contração escalar dos vértices."""
import os
os.environ["ENO_SKIP_PHYSICAL_MATRIX"] = "1"

import importlib.util
import sys
from pathlib import Path
import sympy as sp
import time

HERE = Path(__file__).resolve().parent

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod

print("ETAPA168: carregando estado físico sem contração matricial", flush=True)
physical = load("physical_jets_etapa154_etapa168", HERE / "vertices_fisicos_jatos_etapa154.py")
algebra = physical.alg
print("ETAPA168: estado físico pronto; iniciando V_L escalar", flush=True)

def scalar_vertex3(waves, t):
    total = algebra.Dual.constant(0)
    for i in range(3):
        j, k = [n for n in range(3) if n != i]
        ki, wi, ei = waves[i]
        kj, wj, ej = waves[j]
        kk, wk, ek = waves[k]
        C = wj * wk - algebra.dot(kj, kk)
        bracket = (
            2 * algebra.dot(ki, ei) * algebra.dot(ej, ek)
            + t * (
                algebra.dot(ei, ej) * algebra.dot(ki, ek)
                + algebra.dot(ei, ek) * algebra.dot(ki, ej)
            )
        )
        total = total + (C * bracket) * (4 * sp.I)
    return total

start = time.perf_counter()
VL = scalar_vertex3(physical.waves_left, physical.dconst(physical.t))
print(f"ETAPA168: V_L escalar concluído em {time.perf_counter()-start:.3f}s", flush=True)
print("ETAPA168: iniciando V_R escalar", flush=True)
start = time.perf_counter()
VR = scalar_vertex3(physical.waves_right, physical.dconst(physical.t))
print(f"ETAPA168: V_R escalar concluído em {time.perf_counter()-start:.3f}s", flush=True)
print("ETAPA168: iniciando produto F e teste de paridade", flush=True)
F = VL.derivative * VR.value
if not algebra.pzero(F.odd):
    raise AssertionError(("F não é par", F.odd.c))
print("Coeficientes pares de F(z), como série em u=z²:")
for n, coefficient in enumerate(F.even.c):
    print(f"  c{2*n} = {sp.N(coefficient, 35)}", flush=True)
print("PASS: contrações escalares isoladas e paridade de F verificadas.")
print("Limite: esta etapa não compara ainda os vértices escalares com os matriciais.")
