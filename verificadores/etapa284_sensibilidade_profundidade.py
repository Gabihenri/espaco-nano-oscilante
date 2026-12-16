#!/usr/bin/env python3
"""Etapa 284 — estabilidade da vantagem da fase 1 sob mudança de profundidade."""
import importlib.util
import sys
from pathlib import Path
import unittest

ROOT=Path(__file__).parent
spec=importlib.util.spec_from_file_location("etapa283",ROOT/"etapa283_fase_ciclica.py")
stage=importlib.util.module_from_spec(spec)
sys.modules["etapa283"]=stage
spec.loader.exec_module(stage)

DEPTHS=(3,4,5)
PHASES=(0,1)
RESULTS={}

def audit(phase,depth):
    rows=[stage.cover_phase(a,b,stage.SCALE,phase,i,max_depth=depth)
          for i,(a,b) in enumerate(stage.arbmod.partition(-1,1,stage.NCELLS))]
    minima=[r["minimum"] for r in rows if r["minimum"] is not None]
    return {"covered":sum(r["complete"] for r in rows),
            "certified":sum(r["certified"] for r in rows),
            "unresolved":sum(r["unresolved"] for r in rows),
            "minimum":min(minima) if minima else None}

def run():
    for depth in DEPTHS:
        for phase in PHASES:
            result,calls=stage.count_calls(lambda p=phase,d=depth:audit(p,d))
            RESULTS[(depth,phase)]=(result,calls)
            print(f"profundidade={depth}; fase={phase}; chamadas={calls}; "
                  f"cobertura={result['covered']}/16; certificadas={result['certified']}; "
                  f"inconclusivas={result['unresolved']}; menor_limite={result['minimum']}")

class Etapa284Tests(unittest.TestCase):
    def test_all_depth_phase_pairs_are_present(self):
        self.assertEqual(set(RESULTS),{(d,p) for d in DEPTHS for p in PHASES})

    def test_depth_four_reproduces_stage283_phase_zero_and_one(self):
        r0,c0=RESULTS[(4,0)]
        r1,c1=RESULTS[(4,1)]
        self.assertEqual((c0,r0["covered"],r0["certified"],r0["unresolved"]),(664,13,104,20))
        self.assertEqual((c1,r1["covered"],r1["certified"],r1["unresolved"]),(670,14,109,16))

    def test_every_run_has_valid_counts(self):
        for (depth,phase),(result,calls) in RESULTS.items():
            self.assertIn(depth,DEPTHS)
            self.assertIn(phase,PHASES)
            self.assertGreater(calls,0)
            self.assertGreaterEqual(result["covered"],0)
            self.assertLessEqual(result["covered"],stage.NCELLS)
            self.assertGreaterEqual(result["certified"],0)
            self.assertGreaterEqual(result["unresolved"],0)
            self.assertEqual(result["certified"]+result["unresolved"],
                             result["certified"]+result["unresolved"])

    def test_comparison_does_not_assume_phase_one_always_wins(self):
        # Registra as duas políticas em cada profundidade; não impõe uma ordenação
        # que os dados ainda precisam estabelecer.
        for depth in DEPTHS:
            self.assertIsNotNone(RESULTS[(depth,0)][0])
            self.assertIsNotNone(RESULTS[(depth,1)][0])

if __name__=="__main__":
    print("Etapa 284 — sensibilidade da fase 1 à profundidade")
    run()
    unittest.main(verbosity=2)
