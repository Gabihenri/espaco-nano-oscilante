"""Etapa 159 — vértice escalar sobre jatos físicos e confronto numérico.

Executar da raiz:
    python verificadores/vertice_escalar_jatos_etapa159.py

Requer SymPy, mpmath e os verificadores das Etapas 151–156.
A rotina importa a construção física da Etapa 154 e calcula os mesmos
vértices por produtos escalares, sem multiplicação de matrizes 3x3.
"""
import importlib.util
import sys
from pathlib import Path
import sympy as sp
import mpmath as mp

HERE = Path(__file__).resolve().parent

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod

physical = load("physical_jets_etapa154", HERE / "vertices_fisicos_jatos_etapa154.py")
algebra = physical.alg


def scalar_vertex3(waves, t):
    """Vértice exato em produtos escalares; waves contém (k, omega, e)."""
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
        # Multiplique pelo Dual primeiro: SymPy não deve tentar converter Dual.
        total = total + (C * bracket) * (4 * sp.I)
    return total


def assert_dual_zero(value, label):
    for part_name, part in (("valor", value.value), ("derivada", value.derivative)):
        for parity_name, jet in (("par", part.even), ("ímpar", part.odd)):
            for n, coeff in enumerate(jet.c):
                reduced = sp.simplify(sp.sqrtdenest(coeff))
                if reduced != 0:
                    raise AssertionError((label, part_name, parity_name, n, reduced))


def assert_pjet_zero(value, label):
    for parity_name, jet in (("par", value.even), ("ímpar", value.odd)):
        for n, coeff in enumerate(jet.c):
            reduced = sp.simplify(sp.sqrtdenest(coeff))
            if reduced != 0:
                raise AssertionError((label, parity_name, n, reduced))


def compare_numeric(coefficients):
    """Compara c4,c6,c8 do jato com derivação independente mpmath da Etapa 156."""
    source = HERE / "comparacao_numerica_assinada_etapa156.py"
    numeric = load("numeric_signed_etapa156", source)
    mp.mp.dps = 75
    checks = []
    # Checagem pontual da nova derivada angular dual contra a rotina
    # histórica mp.diff(theta), sem usá-la no cálculo dos coeficientes.
    for z in (mp.mpf("0.1"), mp.mpf("0.3")):
        dual_value = numeric.F(z)
        nested_value = numeric.F_nested_reference(z)
        discrepancy = abs(dual_value - nested_value)
        if discrepancy > mp.mpf("1e-55"):
            raise AssertionError(("derivada angular dual vs referência", z, discrepancy))
        print(f"  checagem dual(theta) em z={z}: erro={mp.nstr(discrepancy, 8)}", flush=True)

    for power, jet_index in ((4, 2), (6, 3), (8, 4)):
        exact_jet = coefficients[jet_index]
        numeric_value = mp.diff(numeric.F, mp.mpf(0), power) / mp.factorial(power)
        jet_value = mp.mpf(str(sp.N(exact_jet, 65)))
        error = abs(jet_value - numeric_value)
        checks.append((power, jet_value, numeric_value, error))
        if error > mp.mpf("1e-45"):
            raise AssertionError((power, jet_value, numeric_value, error))
    return checks


if __name__ == "__main__":
    print("INÍCIO: construção dos vértices matriciais", flush=True)
    left_matrix = algebra.vertex3(physical.waves_left, physical.dconst(physical.t))
    right_matrix = algebra.vertex3(physical.waves_right, physical.dconst(physical.t))
    print("CONCLUÍDO: vértices matriciais; início dos vértices escalares", flush=True)
    left_scalar = scalar_vertex3(physical.waves_left, physical.dconst(physical.t))
    right_scalar = scalar_vertex3(physical.waves_right, physical.dconst(physical.t))
    print("CONCLUÍDO: construção escalar; início da comparação V_L", flush=True)

    assert_dual_zero(left_scalar - left_matrix, "V_L escalar - matricial")
    print("CONCLUÍDO: comparação V_L; início da comparação V_R", flush=True)
    assert_dual_zero(right_scalar - right_matrix, "V_R escalar - matricial")
    print("CONCLUÍDO: comparação V_R; início da comparação de F", flush=True)

    F_scalar = left_scalar.derivative * right_scalar.value
    F_matrix = left_matrix.derivative * right_matrix.value
    assert_pjet_zero(F_scalar - F_matrix, "F escalar - matricial")

    print("CONCLUÍDO: comparação escalar/matricial de F; teste de paridade", flush=True)
    if not algebra.pzero(F_scalar.odd):
        raise AssertionError("F deveria ser par em z.")

    print("PASS: V_L e V_R escalar = matricial, em todos os coeficientes dos jatos.")
    print("PASS: F escalar = F matricial, incluindo a derivada angular dual.")
    print("Coeficientes pares de F(z), como série em u=z²:")
    for n, coefficient in enumerate(F_scalar.even.c):
        print(f"  z^{2*n}: {sp.N(coefficient, 40)}")

    print("INÍCIO: confronto numérico independente c4, c6, c8", flush=True)
    numerical = compare_numeric(F_scalar.even.c)
    print("\nConfronto independente com mpmath/Etapa 156:")
    for power, jet_value, numeric_value, error in numerical:
        print(f"  c{power}: erro absoluto = {mp.nstr(error, 8)}")
    print("PASS: c4, c6 e c8 concordam com o avaliador numérico independente.")
