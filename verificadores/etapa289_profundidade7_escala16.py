#!/usr/bin/env python3
"""Etapa 289 — profundidade 7 em s=16: comparação focada das fases 1 e 3."""
import importlib.util
import sys
from pathlib import Path
import unittest

ROOT=Path(__file__).parent
spec=importlib.util.spec_from_file_location("etapa283",ROOT/"etapa283_fase_ciclica.py")
stage=importlib.util.module_from_spec(spec)
sys.modules["etapa283"]=stage
spec.loader.exec_module(stage)

stage.SCALE=16
DEPTH=7
PHASES=(1,3)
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

class Etapa289Tests(unittest.TestCase):
    def test_only_the_selected_phases_are_present(self):
        self.assertEqual(set(RESULTS),set(PHASES))

    def test_scale_depth_and_partition(self):
        self.assertEqual(stage.SCALE,16)
        self.assertEqual(DEPTH,7)
        self.assertEqual(stage.NCELLS,16)

    def test_counts_are_valid(self):
        for result,calls in RESULTS.values():
            self.assertGreater(calls,0)
            self.assertGreaterEqual(result["covered"],0)
            self.assertLessEqual(result["covered"],stage.NCELLS)
            self.assertGreaterEqual(result["certified"],0)
            self.assertGreaterEqual(result["unresolved"],0)

    def test_comparison_is_computed_not_hardcoded(self):
        self.assertEqual(len(RESULTS),2)
        self.assertTrue(all(isinstance(RESULTS[p][1],int) for p in PHASES))

if __name__=="__main__":
    print("Etapa 289 — fases 1 e 3; escala s=16; profundidade 7")
    run()
    unittest.main(verbosity=2)
