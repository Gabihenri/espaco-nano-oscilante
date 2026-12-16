#!/usr/bin/env python3
"""Etapa 277 — refinamento comparativo das duas ordens candidatas."""
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).parent
spec = importlib.util.spec_from_file_location("etapa276", ROOT / "etapa276_triagem_bissecao.py")
etapa276 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(etapa276)

CANDIDATES = {
    "23401": (2, 3, 4, 0, 1),
    "34012": (3, 4, 0, 1, 2),
}
SCALE = 12
NCELLS = 16
MAX_DEPTH = 6

def run_refinement():
    for label, schedule in CANDIDATES.items():
        result = etapa276.etapa275.audit_schedule(
            SCALE, schedule, ncells=NCELLS, max_depth=MAX_DEPTH
        )
        print(
            f"ordem={label}; escala={SCALE}; profundidade={MAX_DEPTH}; "
            f"macrocélulas={result['covered']}/{NCELLS}; "
            f"folhas certificadas={result['certified']}; "
            f"inconclusivas={result['unresolved']}; "
            f"menor limite={result['minimum']}"
        )

class Etapa277RefinementTests(unittest.TestCase):
    def test_only_two_observed_candidates(self):
        self.assertEqual(set(CANDIDATES), {"23401", "34012"})

    def test_schedules_are_valid_permutations(self):
        for schedule in CANDIDATES.values():
            self.assertEqual(set(schedule), set(range(5)))

    def test_refinement_is_deeper_than_triage(self):
        self.assertEqual(SCALE, 12)
        self.assertEqual(NCELLS, 16)
        self.assertEqual(MAX_DEPTH, 6)
        self.assertGreater(MAX_DEPTH, etapa276.MAX_DEPTH)

    def test_reference_cell_still_certifies(self):
        result = etapa276.etapa275.ordered_cover(0, 0, SCALE, max_depth=0)
        self.assertTrue(result["complete"])
        self.assertEqual(result["certified"], 1)

if __name__ == "__main__":
    print("Etapa 277 — refinamento comparativo")
    run_refinement()
    unittest.main(verbosity=2)
