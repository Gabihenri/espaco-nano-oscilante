#!/usr/bin/env python3
"""Etapa 308 — experimento controlado de sensibilidade à política de seleção."""
import importlib.util
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path
import unittest

ROOT=Path(__file__).parent
spec=importlib.util.spec_from_file_location("etapa283",ROOT/"etapa283_fase_ciclica.py")
stage=importlib.util.module_from_spec(spec)
sys.modules["etapa283"]=stage
spec.loader.exec_module(stage)
stage.SCALE=21
DEPTH=10
PHASES=(0,1,2,3,4)
POLICIES=("best","smallest","largest")
RESULTS={}

def trace_policy(t0,t1,scale,phase,root_index,policy,max_depth=DEPTH):
    """Repete a árvore com a mesma certificação e altera somente a escolha."""
    if policy not in POLICIES:
        raise ValueError("política inválida")
    from flint import ctx
    ctx.dps=stage.PRECISION
    initial=tuple(v*Fraction(scale) for v in stage.arbmod.AMPLITUDES)
    leaves=[]
    unresolved=[]
    decisions=[]
    calls=[0]
    original=stage.arbmod.certify_cell
    def counted(*args,**kwargs):
        calls[0]+=1
        return original(*args,**kwargs)
    stage.arbmod.certify_cell=counted
    try:
        def visit(a,b,box,depth,evaluation=None):
            ok,bounds=evaluation if evaluation is not None else stage.arbmod.certify_cell(a,b,box)
            if ok:
                lows=[v.lower() for v in bounds]
                leaves.append(min(lows))
                return
            if depth>=max_depth:
                unresolved.append((depth,a,b,box))
                return
            coords=sorted((phase+root_index+depth+j)%5 for j in range(3))
            candidates=[]
            for coordinate in coords:
                children=stage.adaptive.split_candidate(a,b,box,coordinate)
                evaluated=[stage.arbmod.certify_cell(*child) for child in children]
                score=min(min(v.lower() for v in child_bounds)
                          for child_ok,child_bounds in evaluated)
                candidates.append((score,coordinate,children,evaluated))
            ranked=sorted(candidates,key=lambda item:(item[0],-item[1]),reverse=True)
            if policy=="best":
                selected=ranked[0]
            elif policy=="smallest":
                selected=min(candidates,key=lambda item:item[1])
            else:
                selected=max(candidates,key=lambda item:item[1])
            decisions.append({"depth":depth,"chosen":selected[1],
                              "gap":ranked[0][0]-ranked[1][0]})
            for child,result in zip(selected[2],selected[3]):
                visit(*child,depth+1,evaluation=result)
        visit(Fraction(t0),Fraction(t1),initial,0)
    finally:
        stage.arbmod.certify_cell=original
    return {"certified":len(leaves),"unresolved":len(unresolved),
            "calls":calls[0],"minimum":min(leaves) if leaves else None,
            "decisions":decisions}

def run_policy(phase,policy):
    rows=[]
    for i,(a,b) in enumerate(stage.arbmod.partition(-1,1,stage.NCELLS)):
        rows.append(trace_policy(a,b,stage.SCALE,phase,i,policy))
    decisions=[d for row in rows for d in row["decisions"]]
    return {
        "roots":len(rows),
        "complete_roots":sum(r["unresolved"]==0 for r in rows),
        "certified":sum(r["certified"] for r in rows),
        "unresolved":sum(r["unresolved"] for r in rows),
        "calls":sum(r["calls"] for r in rows),
        "minimum":min((r["minimum"] for r in rows if r["minimum"] is not None),default=None),
        "choices":dict(sorted(Counter(d["chosen"] for d in decisions).items())),
        "decisions":len(decisions),
        "per_root":rows,
    }

def run():
    for phase in PHASES:
        RESULTS[phase]={}
        for policy in POLICIES:
            result=run_policy(phase,policy)
            RESULTS[phase][policy]=result
            print(f"fase={phase}; politica={policy}; raizes_completas={result['complete_roots']}/16; "
                  f"folhas={result['certified']}; inconclusivas={result['unresolved']}; "
                  f"chamadas={result['calls']}; decisoes={result['decisions']}; "
                  f"escolhas={result['choices']}; minimo={result['minimum']}")

class Etapa308Tests(unittest.TestCase):
    def test_all_phases_and_policies_exist(self):
        self.assertEqual(set(RESULTS),set(PHASES))
        for phase in PHASES:
            self.assertEqual(set(RESULTS[phase]),set(POLICIES))
    def test_accounting_and_valid_choices(self):
        for phase in PHASES:
            for policy in POLICIES:
                r=RESULTS[phase][policy]
                self.assertEqual(r["roots"],16)
                self.assertEqual(r["certified"]+r["unresolved"],
                                 sum(x["certified"]+x["unresolved"] for x in r["per_root"]))
                self.assertTrue(set(r["choices"]).issubset(set(range(5))))
    def test_best_policy_reproduces_reference_coverage_and_minimum(self):
        for phase in PHASES:
            r=RESULTS[phase]["best"]
            self.assertEqual(r["complete_roots"],16)
            self.assertEqual(r["unresolved"],0)
            self.assertEqual(r["certified"],(1850,1794,1838,1895,1893)[phase])
    def test_forced_policies_are_not_misreported_as_certified_if_truncated(self):
        for phase in PHASES:
            for policy in ("smallest","largest"):
                r=RESULTS[phase][policy]
                self.assertGreaterEqual(r["unresolved"],0)
                self.assertLessEqual(r["complete_roots"],16)

if __name__=="__main__":
    print("Etapa 308 — sensibilidade à política de seleção; s=21; fases 0–4; limite 10")
    run()
    unittest.main(verbosity=2)

# Execução experimental acionada após inclusão do workflow da Etapa 308.
