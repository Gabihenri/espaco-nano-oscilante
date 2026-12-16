#!/usr/bin/env python3
"""Etapa 294 — profundidade 9 em s=18, fase 3."""
import importlib.util
import sys
from pathlib import Path
import unittest

ROOT=Path(__file__).parent
spec=importlib.util.spec_from_file_location("etapa283",ROOT/"etapa283_fase_ciclica.py")
stage=importlib.util.module_from_spec(spec)
sys.modules["etapa283"]=stage
spec.loader.exec_module(stage)

stage.SCALE=18
DEPTH=9
PHASE=3
RESULT=None
CALLS=None

def audit():
    rows=[stage.cover_phase(a,b,stage.SCALE,PHASE,i,max_depth=DEPTH)
          for i,(a,b) in enumerate(stage.arbmod.partition(-1,1,stage.NCELLS))]
    minima=[r["minimum"] for r in rows if r["minimum"] is not None]
    pending=[i for i,r in enumerate(rows) if not r["complete"]]
    return {"roots":len(rows),"pending_roots":pending,
            "covered":sum(r["complete"] for r in rows),
            "certified":sum(r["certified"] for r in rows),
            "unresolved":sum(r["unresolved"] for r in rows),
            "minimum":min(minima) if minima else None}

def run():
    global RESULT,CALLS
    RESULT,CALLS=stage.count_calls(audit)
    print(f"fase={PHASE}; escala={stage.SCALE}; profundidade={DEPTH}; chamadas={CALLS}; "
          f"macrocélulas={RESULT['roots']}; pendentes={RESULT['pending_roots']}; "
          f"cobertura={RESULT['covered']}/16; certificadas={RESULT['certified']}; "
          f"inconclusivas={RESULT['unresolved']}; menor_limite={RESULT['minimum']}")

class Etapa294Tests(unittest.TestCase):
    def test_fixed_configuration(self):
        self.assertEqual(stage.SCALE,18)
        self.assertEqual(DEPTH,9)
        self.assertEqual(PHASE,3)
        self.assertEqual(stage.NCELLS,16)

    def test_all_initial_cells_are_accounted_for(self):
        self.assertEqual(RESULT["roots"],16)
        self.assertEqual(RESULT["covered"]+len(RESULT["pending_roots"]),16)
        self.assertEqual(len(RESULT["pending_roots"]),RESULT["roots"]-RESULT["covered"])

    def test_result_counts_are_valid(self):
        self.assertGreater(CALLS,0)
        self.assertGreaterEqual(RESULT["covered"],0)
        self.assertLessEqual(RESULT["covered"],16)
        self.assertGreaterEqual(RESULT["certified"],0)
        self.assertGreaterEqual(RESULT["unresolved"],0)

    def test_lower_bound_is_present_when_certificates_exist(self):
        if RESULT["certified"]:
            self.assertIsNotNone(RESULT["minimum"])

if __name__=="__main__":
    print("Etapa 294 — escala s=18; fase 3; profundidade 9")
    run()
    unittest.main(verbosity=2)
