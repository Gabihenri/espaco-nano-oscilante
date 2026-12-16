#!/usr/bin/env python3
"""Etapa 278 — sensibilidade das ordens candidatas a profundidade 7."""
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).parent
spec = importlib.util.spec_from_file_location("etapa277", ROOT / "etapa277_refinamento_ordens.py")
etapa277 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(etapa277)

CANDIDATES = etapa277.CANDIDATES
SCALE = 12
NCELLS = 16
MAX_DEPTH = 7

def run_audit():
    for label, schedule in CANDIDATES.items():
        result = etapa277.etapa276.etapa275.audit_schedule(
            SCALE, schedule, ncells=NCELLS, max_depth=MAX_DEPTH
        )
        print(
            f"ordem={label}; escala={SCALE}; profundidade={MAX_DEPTH}; "
            f"macrocélulas={result['covered']}/{NCELLS}; "
            f"folhas certificadas={result['certified']}; "
            f"inconclusivas={result['unresolved']}; "
            f"menor limite={result['minimum']}"
        )

class Etapa278DepthTests(unittest.TestCase):
    def test_same_two_candidates(self):
        self.assertEqual(set(CANDIDATES), {"23401", "34012"})

    def test_depth_is_incremented(self):
        self.assertEqual(MAX_DEPTH, 7)
        self.assertGreater(MAX_DEPTH, etapa277.MAX_DEPTH)

    def test_domain_and_scale_unchanged(self):
        self.assertEqual((SCALE, NCELLS), (etapa277.SCALE, etapa277.NCELLS))

    def test_reference_cell_certifies(self):
        result = etapa277.etapa276.etapa275.ordered_cover(0, 0, SCALE, max_depth=0)
        self.assertTrue(result["complete"])
        self.assertEqual(result["certified"], 1)

if __name__ == "__main__":
    print("Etapa 278 — sensibilidade à profundidade")
    run_audit()
    unittest.main(verbosity=2)
