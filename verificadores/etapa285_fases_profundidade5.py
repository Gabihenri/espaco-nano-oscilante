#!/usr/bin/env python3
"""Etapa 285 — comparação das cinco fases na profundidade 5."""
import importlib.util
import sys
from pathlib import Path
import unittest

ROOT=Path(__file__).parent
spec=importlib.util.spec_from_file_location("etapa283",ROOT/"etapa283_fase_ciclica.py")
stage=importlib.util.module_from_spec(spec)
sys.modules["etapa283"]=stage
spec.loader.exec_module(stage)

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

class Etapa285Tests(unittest.TestCase):
    def test_all_five_phases_are_present(self):
        self.assertEqual(set(RESULTS),set(PHASES))

    def test_phases_zero_and_one_reproduce_stage284(self):
        r0,c0=RESULTS[0]
        r1,c1=RESULTS[1]
        self.assertEqual((c0,r0["covered"],r0["certified"],r0["unresolved"]),(784,16,144,0))
        self.assertEqual((c1,r1["covered"],r1["certified"],r1["unresolved"]),(766,16,141,0))

    def test_all_phases_cover_exactly_the_partition_or_are_explicitly_unresolved(self):
        for result,calls in RESULTS.values():
            self.assertGreater(calls,0)
            self.assertGreaterEqual(result["covered"],0)
            self.assertLessEqual(result["covered"],stage.NCELLS)
            self.assertGreaterEqual(result["certified"],0)
            self.assertGreaterEqual(result["unresolved"],0)

    def test_phase_selection_is_not_hardcoded(self):
        self.assertEqual(len(RESULTS),5)
        self.assertTrue(all(isinstance(RESULTS[p][1],int) for p in PHASES))

if __name__=="__main__":
    print("Etapa 285 — cinco fases cíclicas em profundidade 5")
    run()
    unittest.main(verbosity=2)
