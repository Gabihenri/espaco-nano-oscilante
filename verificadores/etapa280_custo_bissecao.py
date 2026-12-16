#!/usr/bin/env python3
"""Etapa 280 — comparação de custo por chamadas ao certificador."""
import importlib.util
import sys
from pathlib import Path
from time import perf_counter
import unittest

ROOT=Path(__file__).parent
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,ROOT/path)
    mod=importlib.util.module_from_spec(spec); sys.modules[name]=mod; spec.loader.exec_module(mod); return mod

fixed=load("etapa275","etapa275_ordem_bissecao.py")
# Compartilha explicitamente as instâncias dos módulos para instrumentação global.
sys.modules["etapa268"]=fixed.etapa268
adaptive=load("etapa279","etapa279_bissecao_adaptativa.py")
arb=fixed.etapa268
SCALE=12; NCELLS=16; DEPTH=4
ROTATIONS=[fixed.BASE_SCHEDULE[i:]+fixed.BASE_SCHEDULE[:i] for i in range(5)]

def measured(label,fn):
    original=arb.certify_cell
    calls=[0]
    def counted(*args,**kwargs):
        calls[0]+=1
        return original(*args,**kwargs)
    arb.certify_cell=counted
    start=perf_counter()
    try: result=fn()
    finally:
        elapsed=perf_counter()-start
        arb.certify_cell=original
    return {"label":label,"calls":calls[0],"seconds":elapsed,**result}

def run():
    rows=[]
    for order in ROTATIONS:
        rows.append(measured("fixa-"+''.join(map(str,order)),
            lambda order=order: fixed.audit_schedule(SCALE,order,ncells=NCELLS,max_depth=DEPTH)))
    rows.append(measured("adaptativa",
        lambda: adaptive.audit_adaptive()))
    for r in rows:
        print("estrategia={label}; chamadas_certify_cell={calls}; segundos={seconds:.6f}; "
              "cobertura={covered}/16; folhas_certificadas={certified}; "
              "inconclusivas={unresolved}; menor_limite={minimum}".format(**r))
    return rows

class Etapa280Tests(unittest.TestCase):
    def test_protocol_is_matched(self):
        self.assertEqual((SCALE,NCELLS,DEPTH),(12,16,4))
        self.assertEqual(len(ROTATIONS),5)
        self.assertEqual(len({tuple(x) for x in ROTATIONS}),5)
    def test_instrumentation_counts_calls(self):
        original=arb.certify_cell
        count=[0]
        def counted(*args,**kwargs):
            count[0]+=1
            return original(*args,**kwargs)
        arb.certify_cell=counted
        try:
            fixed.ordered_cover(0,0,SCALE,max_depth=0)
        finally:
            arb.certify_cell=original
        self.assertEqual(count[0],1)
    def test_adaptive_and_fixed_share_certifier(self):
        self.assertIs(adaptive.arbmod,arb)
        self.assertIs(fixed.etapa268,arb)

if __name__=="__main__":
    print("Etapa 280 — custo operacional sob protocolo pareado")
    run()
    unittest.main(verbosity=2)
