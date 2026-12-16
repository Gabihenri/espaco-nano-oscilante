#!/usr/bin/env python3
"""Etapa 283 — robustez da triagem k=3 à fase cíclica inicial."""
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

def cover_phase(t0,t1,scale,phase,root_index,max_depth=MAX_DEPTH):
    if phase not in range(5):
        raise ValueError("fase deve estar entre 0 e 4")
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
        coords=sorted((phase+root_index+depth+j)%5 for j in range(3))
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

def audit_phase(phase):
    rows=[cover_phase(a,b,SCALE,phase,i)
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
    for phase in range(5):
        result,calls=count_calls(lambda phase=phase:audit_phase(phase))
        RESULTS[phase]=(result,calls)
        print(f"fase={phase}; chamadas={calls}; cobertura={result['covered']}/16; "
              f"certificadas={result['certified']}; inconclusivas={result['unresolved']}; "
              f"menor_limite={result['minimum']}")

class Etapa283Tests(unittest.TestCase):
    def test_phase_zero_reproduces_stage282_k3(self):
        result,calls=RESULTS[0]
        self.assertEqual(calls,664)
        self.assertEqual(result["covered"],13)
        self.assertEqual(result["certified"],104)
        self.assertEqual(result["unresolved"],20)
        self.assertEqual(str(result["minimum"]),
            "[7.104861328709015896960013503714258524065462616869596739871855622966569e-5 +/- 1.37e-75]")

    def test_all_five_phases_are_present(self):
        self.assertEqual(set(RESULTS),set(range(5)))

    def test_every_phase_has_valid_coverage_counts(self):
        for result,calls in RESULTS.values():
            self.assertGreater(calls,0)
            self.assertGreaterEqual(result["covered"],0)
            self.assertLessEqual(result["covered"],NCELLS)
            self.assertGreaterEqual(result["certified"],0)
            self.assertGreaterEqual(result["unresolved"],0)

    def test_invalid_phase_is_rejected(self):
        with self.assertRaises(ValueError):
            cover_phase(0,1,SCALE,5,0)

if __name__=="__main__":
    print("Etapa 283 — robustez à fase da seleção cíclica k=3")
    run()
    unittest.main(verbosity=2)
