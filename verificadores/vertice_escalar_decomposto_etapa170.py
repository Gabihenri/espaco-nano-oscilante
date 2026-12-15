"""Etapa 170 — decomposição operacional do vértice escalar.

Instrumenta cada produto escalar e cada parcela da soma de três vértices.
Não altera a álgebra física nem tenta simplificação global adicional.
"""
import os
os.environ["ENO_SKIP_PHYSICAL_MATRIX"] = "1"

import importlib.util
import sys
import time
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod

def mark(message):
    print(f"{time.strftime('%H:%M:%S')} ETAPA170: {message}", flush=True)

def measured(label, fn):
    mark(f"INÍCIO {label}")
    start = time.perf_counter()
    value = fn()
    mark(f"FIM {label} ({time.perf_counter()-start:.3f}s)")
    return value

mark("carregando estado físico sem contração matricial")
physical = load("physical_jets_etapa154_etapa170", HERE / "vertices_fisicos_jatos_etapa154.py")
alg = physical.alg

def dot_probe(label, a, b):
    """Mesmo produto escalar da álgebra, mas com fronteiras observáveis."""
    mark(f"{label}: início")
    total = alg.Dual.constant(0)
    for n, (x, y) in enumerate(zip(a, b)):
        product = measured(f"{label}: produto componente {n}", lambda x=x, y=y: x*y)
        total = measured(f"{label}: acumulação componente {n}", lambda total=total, product=product: total+product)
    mark(f"{label}: concluído")
    return total

def scalar_vertex_probe(name, waves, t):
    mark(f"{name}: início da soma de três parcelas")
    total = alg.Dual.constant(0)
    for i in range(3):
        j, k = [n for n in range(3) if n != i]
        ki, wi, ei = waves[i]
        kj, wj, ej = waves[j]
        kk, wk, ek = waves[k]
        prefix = f"{name}/parcela-{i+1}"
        mark(f"{prefix}: início C_i")
        energy = measured(f"{prefix}: w_j*w_k", lambda: wj*wk)
        momentum = dot_probe(f"{prefix}: k_j.k_k", kj, kk)
        C = measured(f"{prefix}: C_i", lambda: energy-momentum)
        mark(f"{prefix}: início dos produtos de polarização")
        ki_ei = dot_probe(f"{prefix}: k_i.e_i", ki, ei)
        ej_ek = dot_probe(f"{prefix}: e_j.e_k", ej, ek)
        ei_ej = dot_probe(f"{prefix}: e_i.e_j", ei, ej)
        ki_ek = dot_probe(f"{prefix}: k_i.e_k", ki, ek)
        ei_ek = dot_probe(f"{prefix}: e_i.e_k", ei, ek)
        ki_ej = dot_probe(f"{prefix}: k_i.e_j", ki, ej)
        first = measured(f"{prefix}: primeiro termo do colchete", lambda: 2*ki_ei*ej_ek)
        second_a = measured(f"{prefix}: produto cruzado A", lambda: ei_ej*ki_ek)
        second_b = measured(f"{prefix}: produto cruzado B", lambda: ei_ek*ki_ej)
        cross_sum = measured(f"{prefix}: soma dos produtos cruzados", lambda: second_a+second_b)
        t_cross = measured(f"{prefix}: multiplicação por t", lambda: t*cross_sum)
        bracket = measured(f"{prefix}: colchete completo", lambda: first+t_cross)
        contribution = measured(f"{prefix}: contribuição 4i C_i colchete", lambda: (C*bracket)*(4*sp.I))
        total = measured(f"{prefix}: acumulação no vértice", lambda: total+contribution)
    mark(f"{name}: soma de três parcelas concluída")
    return total

mark("estado físico preparado; iniciando V_L escalar decomposto")
VL = scalar_vertex_probe("V_L", physical.waves_left, physical.dconst(physical.t))
mark("V_L escalar concluído; iniciando V_R escalar decomposto")
VR = scalar_vertex_probe("V_R", physical.waves_right, physical.dconst(physical.t))
mark("ambos os vértices concluídos; iniciando produto F")
F = measured("F = V_L.derivative * V_R.value", lambda: VL.derivative*VR.value)
mark("produto F concluído; iniciando teste de paridade")
if not alg.pzero(F.odd):
    raise AssertionError(("F não é par", F.odd.c))
mark("paridade exata de F verificada")
for n, coefficient in enumerate(F.even.c):
    print(f"c{2*n} = {sp.N(coefficient, 35)}", flush=True)
print("PASS: decomposição operacional concluída; nenhum confronto matricial foi executado.", flush=True)
