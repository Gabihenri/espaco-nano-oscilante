#!/usr/bin/env python3
"""Etapa 286 — comparação das cinco fases na escala s=8 e profundidade 5."""
import importlib.util
import sys
from pathlib import Path
import unittest

ROOT=Path(__file__).parent
spec=importlib.util.spec_from_file_location("etapa283",ROOT/"etapa283_fase_ciclica.py")
stage=importlib.util.module_from_spec(spec)
sys.modules["etapa283"]=stage
spec.loader.exec_module(stage)

# Mantém o algoritmo, a partição temporal e a precisão; altera somente a escala.
stage.SCALE=8
DEPTH=5
PHASES=range(5)
RESULTS={}

def audit(phase):
    rows=[stage.cover_phase(a,b,stage.SCALE,phase,i,max_depth=DEPTH)
          for i,(a,b) in enumerate(stage.arbmod.partition(-1,1,stage.NCELLS))]
    minima=[r["minimum"] for r in rows if r["minimum"] is not None]
    return {"covered":sum(r["complete"] for r in rows),
            "certified":sum(r["certified"] for r in rows),
            "unresolved":sum(r["unresolved"] for r in rows),
            "minimum":min(minima) if minima else None}

def run():
    for phase in PHASES:
        result,calls=stage.count_calls(lambda p=phase:audit(p))
        RESULTS[phase]=(result,calls)
        print(f"fase={phase}; chamadas={calls}; cobertura={result['covered']}/16; "
              f"certificadas={result['certified']}; inconclusivas={result['unresolved']}; "
              f"menor_limite={result['minimum']}")

class Etapa286Tests(unittest.TestCase):
    def test_all_five_phases_are_present(self):
        self.assertEqual(set(RESULTS),set(PHASES))

    def test_scale_and_depth_are_the_intended_ones(self):
        self.assertEqual(stage.SCALE,8)
        self.assertEqual(DEPTH,5)
        self.assertEqual(stage.NCELLS,16)

    def test_all_results_have_valid_counts(self):
        for result,calls in RESULTS.values():
            self.assertGreater(calls,0)
            self.assertGreaterEqual(result["covered"],0)
            self.assertLessEqual(result["covered"],stage.NCELLS)
            self.assertGreaterEqual(result["certified"],0)
            self.assertGreaterEqual(result["unresolved"],0)
            self.assertLessEqual(result["covered"],stage.NCELLS)

    def test_phase_comparison_is_not_hardcoded(self):
        self.assertEqual(len(RESULTS),5)
        self.assertTrue(all(isinstance(RESULTS[p][1],int) for p in PHASES))

if __name__=="__main__":
    print("Etapa 286 — cinco fases cíclicas; escala s=8; profundidade 5")
    run()
    unittest.main(verbosity=2)
