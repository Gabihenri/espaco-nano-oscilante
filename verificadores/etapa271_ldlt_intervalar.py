#!/usr/bin/env python3
"""Etapa 271 — fatoração intervalar LDL^T como critério espectral alternativo."""
from fractions import Fraction
import importlib.util
from pathlib import Path
import unittest

from flint import arb, ctx

ROOT = Path(__file__).parent
spec = importlib.util.spec_from_file_location("etapa268", ROOT / "etapa268_auditoria_arb.py")
etapa268 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(etapa268)

def ldlt_lower_bounds(matrix):
    """Outward Arb enclosure of no-pivot LDL^T pivots for a symmetric matrix."""
    n = len(matrix)
    if any(len(row) != n for row in matrix):
        raise ValueError("matriz deve ser quadrada")
    L = [[arb(0) for _ in range(n)] for _ in range(n)]
    D = [arb(0) for _ in range(n)]
    for i in range(n):
        L[i][i] = arb(1)
    for j in range(n):
        pivot = matrix[j][j]
        for k in range(j):
            pivot -= L[j][k]**2 * D[k]
        D[j] = pivot
        if not bool(pivot.lower() > 0):
            return False, [d.lower() for d in D[:j+1]]
        for i in range(j+1, n):
            numerator = matrix[i][j]
            for k in range(j):
                numerator -= L[i][k] * L[j][k] * D[k]
            L[i][j] = numerator / D[j]
    lowers = [d.lower() for d in D]
    return all(bool(v > 0) for v in lowers), lowers

def gershgorin_certifies(matrix):
    """General-dimensional Gershgorin check for Arb matrices."""
    n = len(matrix)
    if any(len(row) != n for row in matrix):
        raise ValueError("matriz deve ser quadrada")
    for i in range(n):
        radius = arb(0)
        for j in range(n):
            if i != j:
                radius += matrix[i][j].abs_upper()
        if not bool((matrix[i][i].lower() - radius).lower() > 0):
            return False
    return True

def compare_cell(left, right, scale, precision=70):
    ctx.dps = precision
    matrix = etapa268.hessian_arb(left, right, tuple(
        v for i in range(4) for v in (-Fraction(scale), Fraction(scale))
    ))
    g_ok = gershgorin_certifies(matrix)
    l_ok, pivots = ldlt_lower_bounds(matrix)
    return {
        "left": left, "right": right, "scale": scale,
        "gershgorin": g_ok, "ldlt": l_ok,
        "pivot_lowers": pivots,
    }

class Etapa271LDLTests(unittest.TestCase):
    def test_identity_is_certified_by_both_criteria(self):
        identity = [[arb(1 if i == j else 0) for j in range(4)] for i in range(4)]
        self.assertTrue(gershgorin_certifies(identity))
        self.assertTrue(ldlt_lower_bounds(identity)[0])

    def test_ldlt_certifies_spd_matrix_when_gershgorin_fails(self):
        raw = [
            [1, Fraction(3,5), Fraction(3,5)],
            [Fraction(3,5), 1, Fraction(3,10)],
            [Fraction(3,5), Fraction(3,10), 1],
        ]
        matrix = [[arb(str(v)) for v in row] for row in raw]
        self.assertFalse(gershgorin_certifies(matrix))
        ok, pivots = ldlt_lower_bounds(matrix)
        self.assertTrue(ok, pivots)
        self.assertTrue(all(bool(v > 0) for v in pivots))

    def test_ldlt_rejects_nonpositive_pivot_example(self):
        matrix = [[arb(1), arb(2)], [arb(2), arb(1)]]
        self.assertFalse(ldlt_lower_bounds(matrix)[0])

    def test_matrix_shape_is_validated(self):
        with self.assertRaises(ValueError):
            ldlt_lower_bounds([[arb(1), arb(0)]])

    def test_temporal_partition_is_exact_and_contiguous(self):
        cells = etapa268.partition(-1, 1, 16)
        self.assertEqual(cells[0][0], Fraction(-1))
        self.assertEqual(cells[-1][1], Fraction(1))
        self.assertTrue(all(a[1] == b[0] for a,b in zip(cells,cells[1:])))

if __name__ == "__main__":
    print("Etapa 271 — comparação Gershgorin versus LDL^T intervalar")
    for scale in (4,8,12,16):
        for n in (16,32,64):
            rows = [compare_cell(a,b,scale) for a,b in etapa268.partition(-1,1,n)]
            g_count = sum(r["gershgorin"] for r in rows)
            l_count = sum(r["ldlt"] for r in rows)
            print(f"s={scale}; células={n}; Gershgorin={g_count}/{n}; "
                  f"LDL={l_count}/{n}; ganho={l_count-g_count}")
    unittest.main(verbosity=2)
