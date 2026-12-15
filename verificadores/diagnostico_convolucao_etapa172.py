"""Etapa 172 — diagnóstico mínimo da convolução preguiçosa.

Reproduz o teste unitário da Etapa 171 e imprime a estrutura real do Jet,
a saída da convolução e as diferenças exatas. Não calcula vértices físicos.
"""
import importlib.util
import sys
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
source = HERE / "jatos_cinematicos_u_etapa152.py"
spec = importlib.util.spec_from_file_location("kinematica_probe_etapa172", source)
kin = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = kin
spec.loader.exec_module(kin)
Jet = kin.Jet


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


a = Jet((sp.Integer(1), sp.Integer(2), sp.Integer(3)))
b = Jet((sp.Integer(4), sp.Integer(5), sp.Integer(6)))
print("Jet class:", Jet, flush=True)
print("a:", a, "order:", a.order, "length:", len(a.c), flush=True)
print("b:", b, "order:", b.order, "length:", len(b.c), flush=True)
product = lazy_mul(a, b)
summation = lazy_add(a, b)
print("product raw:", product.c, flush=True)
print("product expanded:", tuple(sp.expand(x) for x in product.c), flush=True)
print("sum raw:", summation.c, flush=True)
print("sum expanded:", tuple(sp.expand(x) for x in summation.c), flush=True)
expected_product = (sp.Integer(4), sp.Integer(13), sp.Integer(28))
expected_sum = (sp.Integer(5), sp.Integer(7), sp.Integer(9))
print("product differences:", tuple(sp.simplify(x-y) for x, y in zip(product.c, expected_product)), flush=True)
print("sum differences:", tuple(sp.simplify(x-y) for x, y in zip(summation.c, expected_sum)), flush=True)
assert len(product.c) == 3 and all(sp.simplify(x-y) == 0 for x, y in zip(product.c, expected_product))
assert len(summation.c) == 3 and all(sp.simplify(x-y) == 0 for x, y in zip(summation.c, expected_sum))
print("PASS: convolução e soma preguiçosas reproduzem os coeficientes exatos.", flush=True)
