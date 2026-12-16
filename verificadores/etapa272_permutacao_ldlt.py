#!/usr/bin/env python3
"""Etapa 272 — busca de ordenamento para LDL^T intervalar."""
from fractions import Fraction
from itertools import permutations
import importlib.util
from pathlib import Path
import unittest

from flint import ctx

ROOT = Path(__file__).parent
spec = importlib.util.spec_from_file_location("etapa268", ROOT / "etapa268_auditoria_arb.py")
etapa268 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(etapa268)
spec2 = importlib.util.spec_from_file_location("etapa271", ROOT / "etapa271_ldlt_intervalar.py")
etapa271 = importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(etapa271)

ORDERS = tuple(permutations(range(4)))

def permute_symmetric(matrix, order):
    if sorted(order) != list(range(len(matrix))):
        raise ValueError("ordem deve ser uma permutação dos índices")
    return [[matrix[i][j] for j in order] for i in order]

def best_ldlt_order(matrix):
    """Try every symmetric coordinate ordering; any positive-pivot result certifies SPD."""
    best = None
    for order in ORDERS:
        ok, pivots = etapa271.ldlt_lower_bounds(permute_symmetric(matrix, order))
        lowers = [v for v in pivots]
        if ok:
            return True, order, lowers
        if best is None or len(lowers) > len(best[1]):
            best = (order, lowers)
    return False, best[0], best[1]

def audit(scale, ncells, precision=70):
    ctx.dps = precision
    s = Fraction(scale)
    box = tuple(v*s for v in etapa268.AMPLITUDES)
    rows = []
    for left, right in etapa268.partition(-1, 1, ncells):
        matrix = etapa268.hessian_arb(left, right, box)
        g = etapa271.gershgorin_certifies(matrix)
        l, order, pivots = best_ldlt_order(matrix)
        rows.append((left, right, g, l, order, pivots))
    return {
        "scale": scale, "cells": ncells,
        "gershgorin": sum(r[2] for r in rows),
        "ldlt_permuted": sum(r[3] for r in rows),
        "rows": rows,
    }

class Etapa272PermutationTests(unittest.TestCase):
    def test_all_24_coordinate_orders_are_enumerated(self):
        self.assertEqual(len(ORDERS), 24)
        self.assertEqual(len(set(ORDERS)), 24)

    def test_symmetric_permutation_preserves_diagonal_identity(self):
        from flint import arb
        m = [[arb(2), arb(1), arb(0), arb(0)],
             [arb(1), arb(3), arb(0), arb(0)],
             [arb(0), arb(0), arb(4), arb(1)],
             [arb(0), arb(0), arb(1), arb(5)]]
        p = permute_symmetric(m, (2,0,3,1))
        self.assertEqual(p[0][0], m[2][2])
        self.assertEqual(p[1][0], m[0][2])

    def test_identity_is_certified_under_permutation_search(self):
        from flint import arb
        m = [[arb(1 if i == j else 0) for j in range(4)] for i in range(4)]
        ok, order, pivots = best_ldlt_order(m)
        self.assertTrue(ok)
        self.assertEqual(len(order), 4)
        self.assertTrue(all(v > 0 for v in pivots))

    def test_invalid_permutation_is_rejected(self):
        from flint import arb
        m = [[arb(1), arb(0)], [arb(0), arb(1)]]
        with self.assertRaises(ValueError):
            permute_symmetric(m, (0,0))

    def test_temporal_partitions_cover_exactly(self):
        for n in (16,32):
            cells = etapa268.partition(-1,1,n)
            self.assertEqual(cells[0][0], Fraction(-1))
            self.assertEqual(cells[-1][1], Fraction(1))
            self.assertTrue(all(a[1] == b[0] for a,b in zip(cells,cells[1:])))

if __name__ == "__main__":
    print("Etapa 272 — busca de 24 ordenamentos LDL^T")
    for scale in (4,8,12,16):
        for n in (16,32):
            r = audit(scale,n)
            print(f"s={scale}; células={n}; Gershgorin={r['gershgorin']}/{n}; "
                  f"LDL permutado={r['ldlt_permuted']}/{n}")
    unittest.main(verbosity=2)
