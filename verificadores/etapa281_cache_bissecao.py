#!/usr/bin/env python3
"""Etapa 281 — elimina reavaliações redundantes na bisseção adaptativa."""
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

def adaptive_cover_cached(t0,t1,scale,max_depth=MAX_DEPTH):
    """Mesma política gulosa, reutilizando a avaliação dos filhos escolhidos."""
    from flint import ctx
    ctx.dps=PRECISION
    s=Fraction(scale)
    initial=tuple(v*s for v in arbmod.AMPLITUDES)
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
        candidates=[]
        for coordinate in range(5):
            children=adaptive.split_candidate(a,b,box,coordinate)
            evaluated=[]
            for child in children:
                result=arbmod.certify_cell(*child)
                evaluated.append(result)
            score=min(min(v.lower() for v in bounds) for ok,bounds in evaluated)
            candidates.append((score,coordinate,children,evaluated))
        # Mantém exatamente o desempate da Etapa 279.
        _,_,chosen,evaluations=max(candidates,key=lambda item:(item[0],-item[1]))
        for child,result in zip(chosen,evaluations):
            visit(*child,depth+1,evaluation=result)

    visit(Fraction(t0),Fraction(t1),initial,0)
    lowers=[v.lower() for bounds in certified for v in bounds]
    return {"complete":not unresolved,"certified":len(certified),
            "unresolved":len(unresolved),"minimum":min(lowers) if lowers else None}

def audit_cached():
    rows=[adaptive_cover_cached(a,b,SCALE,MAX_DEPTH)
          for a,b in arbmod.partition(-1,1,NCELLS)]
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
    baseline,baseline_calls=count_calls(adaptive.audit_adaptive)
    cached,cached_calls=count_calls(audit_cached)
    RESULTS.update(baseline=baseline,cached=cached,
                   baseline_calls=baseline_calls,cached_calls=cached_calls)
    print(f"baseline_etapa279; chamadas={baseline_calls}; cobertura={baseline['covered']}/16; "
          f"certificadas={baseline['certified']}; inconclusivas={baseline['unresolved']}; "
          f"menor_limite={baseline['minimum']}")
    print(f"cache_etapa281; chamadas={cached_calls}; cobertura={cached['covered']}/16; "
          f"certificadas={cached['certified']}; inconclusivas={cached['unresolved']}; "
          f"menor_limite={cached['minimum']}")
    saved=baseline_calls-cached_calls
    print(f"chamadas_evitadas={saved}; reducao_percentual={100*saved/baseline_calls:.6f}")

class Etapa281Tests(unittest.TestCase):
    def test_protocol_is_unchanged(self):
        self.assertEqual((SCALE,NCELLS,MAX_DEPTH,PRECISION),(12,16,4,70))

    def test_cached_results_equal_baseline(self):
        self.assertEqual(RESULTS["baseline"]["covered"],RESULTS["cached"]["covered"])
        self.assertEqual(RESULTS["baseline"]["certified"],RESULTS["cached"]["certified"])
        self.assertEqual(RESULTS["baseline"]["unresolved"],RESULTS["cached"]["unresolved"])
        self.assertEqual(str(RESULTS["baseline"]["minimum"]),str(RESULTS["cached"]["minimum"]))

    def test_cache_reduces_certifier_calls(self):
        self.assertLess(RESULTS["cached_calls"],RESULTS["baseline_calls"])
        self.assertEqual(RESULTS["baseline_calls"],1312)
        self.assertEqual(RESULTS["cached_calls"],1096)

    def test_selected_children_are_reused(self):
        original=arbmod.certify_cell
        calls=[0]
        def fake(a,b,box):
            calls[0]+=1
            # Parent [0,1] é inconclusivo; todos os filhos são certificados.
            if Fraction(b)-Fraction(a) <= Fraction(1,2):
                return True,[arbmod.q(1)]*4
            return False,[arbmod.q(-1)]*4
        arbmod.certify_cell=fake
        try:
            result=adaptive_cover_cached(0,1,1,max_depth=1)
        finally:
            arbmod.certify_cell=original
        self.assertTrue(result["complete"])
        self.assertEqual(calls[0],11)  # 1 pai + 5 pares candidatos; filhos escolhidos não são reavaliados.

if __name__=="__main__":
    print("Etapa 281 — cache das avaliações de filhos escolhidos")
    run()
    unittest.main(verbosity=2)
