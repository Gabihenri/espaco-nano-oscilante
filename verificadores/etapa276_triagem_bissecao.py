#!/usr/bin/env python3
"""Etapa 276 — triagem de ordens com orçamento uniforme e limitado."""
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).parent
spec = importlib.util.spec_from_file_location("etapa275", ROOT / "etapa275_ordem_bissecao.py")
etapa275 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(etapa275)

ROTATIONS = [etapa275.BASE_SCHEDULE[i:] + etapa275.BASE_SCHEDULE[:i] for i in range(5)]
SCALE = 12
NCELLS = 16
MAX_DEPTH = 4

def run_triage():
    rows = []
    for schedule in ROTATIONS:
        result = etapa275.audit_schedule(SCALE, schedule, ncells=NCELLS, max_depth=MAX_DEPTH)
        rows.append(result)
        minimum = result["minimum"]
        print(
            f"ordem={''.join(map(str, schedule))}; escala={SCALE}; "
            f"macrocélulas={result['covered']}/{NCELLS}; "
            f"folhas certificadas={result['certified']}; "
            f"inconclusivas={result['unresolved']}; "
            f"menor limite={minimum}"
        )
    return rows

class Etapa276BudgetTests(unittest.TestCase):
    def test_five_distinct_cyclic_orders(self):
        self.assertEqual(len(ROTATIONS), 5)
        self.assertEqual(len({tuple(x) for x in ROTATIONS}), 5)
        self.assertTrue(all(set(x) == set(range(5)) for x in ROTATIONS))

    def test_budget_parameters_are_fixed_and_bounded(self):
        self.assertEqual((SCALE, NCELLS, MAX_DEPTH), (12, 16, 4))
        # Binary tree with depth four has at most 2^(4+1)-1 visited nodes.
        self.assertLessEqual(NCELLS * (2 ** (MAX_DEPTH + 1) - 1), 496)

    def test_reference_cell_is_certified(self):
        result = etapa275.ordered_cover(0, 0, SCALE, max_depth=0)
        self.assertTrue(result["complete"])
        self.assertEqual(result["certified"], 1)

    def test_depth_zero_inconclusive_is_preserved(self):
        result = etapa275.ordered_cover(-1, 1, SCALE, max_depth=0)
        self.assertFalse(result["complete"])
        self.assertEqual(result["unresolved"], 1)

if __name__ == "__main__":
    print("Etapa 276 — triagem com orçamento uniforme")
    run_triage()
    unittest.main(verbosity=2)
