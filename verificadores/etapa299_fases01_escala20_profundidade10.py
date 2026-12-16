#!/usr/bin/env python3
"""Etapa 299 — auditoria comparativa das fases 0 e 1 em s=20, profundidade 10."""
import importlib.util
import sys
from pathlib import Path
import unittest

ROOT=Path(__file__).parent
spec=importlib.util.spec_from_file_location("etapa283",ROOT/"etapa283_fase_ciclica.py")
stage=importlib.util.module_from_spec(spec)
sys.modules["etapa283"]=stage
spec.loader.exec_module(stage)

stage.SCALE=20
DEPTH=10
PHASES=(0,1)
RESULTS={}

def audit(phase):
    rows=[stage.cover_phase(a,b,stage.SCALE,phase,i,max_depth=DEPTH)
          for i,(a,b) in enumerate(stage.arbmod.partition(-1,1,stage.NCELLS))]
    minima=[r["minimum"] for r in rows if r["minimum"] is not None]
    pending=[i for i,r in enumerate(rows) if not r["complete"]]
    return {"roots":len(rows),"pending_roots":pending,
            "covered":sum(r["complete"] for r in rows),
            "certified":sum(r["certified"] for r in rows),
            "unresolved":sum(r["unresolved"] for r in rows),
            "minimum":min(minima) if minima else None}

def run():
    for phase in PHASES:
        result,calls=stage.count_calls(lambda p=phase:audit(p))
        RESULTS[phase]=(result,calls)
        print(f"fase={phase}; chamadas={calls}; macrocélulas={result['roots']}; "
              f"pendentes={result['pending_roots']}; cobertura={result['covered']}/16; "
              f"certificadas={result['certified']}; inconclusivas={result['unresolved']}; "
              f"menor_limite={result['minimum']}")

class Etapa299Tests(unittest.TestCase):
    def test_selected_phases_are_present(self):
        self.assertEqual(set(RESULTS),set(PHASES))

    def test_scale_depth_and_partition_are_fixed(self):
        self.assertEqual(stage.SCALE,20)
        self.assertEqual(DEPTH,10)
        self.assertEqual(stage.NCELLS,16)

    def test_all_initial_cells_are_accounted_for(self):
        for result,_ in RESULTS.values():
            self.assertEqual(result["roots"],16)
            self.assertEqual(result["covered"]+len(result["pending_roots"]),16)
            self.assertEqual(len(result["pending_roots"]),16-result["covered"])

    def test_all_results_have_valid_counts(self):
        for result,calls in RESULTS.values():
            self.assertGreater(calls,0)
            self.assertGreaterEqual(result["covered"],0)
            self.assertLessEqual(result["covered"],16)
            self.assertGreaterEqual(result["certified"],0)
            self.assertGreaterEqual(result["unresolved"],0)
            if result["certified"]:
                self.assertIsNotNone(result["minimum"])

if __name__=="__main__":
    print("Etapa 299 — fases 0 e 1; escala s=20; profundidade 10")
    run()
    unittest.main(verbosity=2)
