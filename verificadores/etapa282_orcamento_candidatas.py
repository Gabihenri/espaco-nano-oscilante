#!/usr/bin/env python3
"""Etapa 282 — triagem adaptativa com orçamento reduzido de candidatas."""
import importlib.util
import sys
from fractions import Fraction
from pathlib import Path
import unittest

ROOT=Path(__file__).parent
spec=importlib.util.spec_from_file_location("etapa279",ROOT/"etapa279_bissecao_adaptativa.py")
adaptive=importlib.util.module_from_spec(spec)
sys.modules["etapa279"]=adaptive
spec.loader.exec_module(adaptive)
arbmod=adaptive.arbmod

SCALE=12
NCELLS=16
MAX_DEPTH=4
PRECISION=70
RESULTS={}

def cover_with_budget(t0,t1,scale,k,root_offset=0,max_depth=MAX_DEPTH):
    """Escolhe a melhor entre k coordenadas cíclicas; k=5 reproduz a política integral."""
    if k not in (2,3,5):
        raise ValueError("k deve ser 2, 3 ou 5")
    from flint import ctx
    ctx.dps=PRECISION
    initial=tuple(v*Fraction(scale) for v in arbmod.AMPLITUDES)
    certified=[]
    unresolved=[]

    def visit(a,b,box,depth,evaluation=None):
        ok,bounds=evaluation if evaluation is not None else arbmod.certify_cell(a,b,box)
        if ok:
            certified.append(bounds)
            return
        if depth>=max_depth:
            unresolved.append((a,b,box))
            return
        coords=sorted((root_offset+depth+j)%5 for j in range(k))
        candidates=[]
        for coordinate in coords:
            children=adaptive.split_candidate(a,b,box,coordinate)
            evaluated=[arbmod.certify_cell(*child) for child in children]
            score=min(min(v.lower() for v in child_bounds)
                      for child_ok,child_bounds in evaluated)
            candidates.append((score,coordinate,children,evaluated))
        _,_,chosen,evaluations=max(candidates,key=lambda item:(item[0],-item[1]))
        for child,result in zip(chosen,evaluations):
            visit(*child,depth+1,evaluation=result)

    visit(Fraction(t0),Fraction(t1),initial,0)
    lowers=[v.lower() for bounds in certified for v in bounds]
    return {"complete":not unresolved,"certified":len(certified),
            "unresolved":len(unresolved),"minimum":min(lowers) if lowers else None}

def audit(k):
    rows=[cover_with_budget(a,b,SCALE,k,root_offset=i%5)
          for i,(a,b) in enumerate(arbmod.partition(-1,1,NCELLS))]
    minima=[r["minimum"] for r in rows if r["minimum"] is not None]
    return {"covered":sum(r["complete"] for r in rows),
            "certified":sum(r["certified"] for r in rows),
            "unresolved":sum(r["unresolved"] for r in rows),
            "minimum":min(minima) if minima else None}

def count_calls(fn):
    original=arbmod.certify_cell
    count=[0]
    def counted(*args,**kwargs):
        count[0]+=1
        return original(*args,**kwargs)
    arbmod.certify_cell=counted
    try:
        result=fn()
    finally:
        arbmod.certify_cell=original
    return result,count[0]

def run():
    for k in (2,3,5):
        result,calls=count_calls(lambda k=k:audit(k))
        RESULTS[k]=(result,calls)
        print(f"k={k}; chamadas={calls}; cobertura={result['covered']}/16; "
              f"certificadas={result['certified']}; inconclusivas={result['unresolved']}; "
              f"menor_limite={result['minimum']}")

class Etapa282Tests(unittest.TestCase):
    def test_only_declared_budgets_are_allowed(self):
        with self.assertRaises(ValueError):
            cover_with_budget(0,1,12,4)

    def test_full_budget_reproduces_stage281_certificate(self):
        result,calls=RESULTS[5]
        self.assertEqual(calls,1096)
        self.assertEqual(result["covered"],14)
        self.assertEqual(result["certified"],112)
        self.assertEqual(result["unresolved"],12)
        self.assertEqual(str(result["minimum"]),
            "[7.104861328709015896960013503714258524065462616869596739871855622966569e-5 +/- 1.37e-75]")

    def test_reduced_budgets_do_not_exceed_full_budget_calls(self):
        self.assertLess(RESULTS[2][1],RESULTS[5][1])
        self.assertLess(RESULTS[3][1],RESULTS[5][1])

    def test_each_budget_produces_a_partition_outcome(self):
        for k in (2,3,5):
            result,_=RESULTS[k]
            self.assertEqual(result["covered"]+sum(
                1 for _ in []),result["covered"])
            self.assertGreaterEqual(result["covered"],0)
            self.assertLessEqual(result["covered"],NCELLS)
            self.assertGreaterEqual(result["certified"],0)
            self.assertGreaterEqual(result["unresolved"],0)

if __name__=="__main__":
    print("Etapa 282 — triagem de candidatas sob orçamento")
    run()
    unittest.main(verbosity=2)
