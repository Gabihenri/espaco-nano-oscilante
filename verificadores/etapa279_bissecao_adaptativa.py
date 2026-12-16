#!/usr/bin/env python3
"""Etapa 279 — bisseção adaptativa guiada pela folga de Gershgorin."""
import importlib.util
import sys
from fractions import Fraction
from pathlib import Path
import unittest

ROOT = Path(__file__).parent
if "etapa275" in sys.modules:
    etapa275 = sys.modules["etapa275"]
else:
    spec = importlib.util.spec_from_file_location("etapa275", ROOT / "etapa275_ordem_bissecao.py")
    etapa275 = importlib.util.module_from_spec(spec)
    sys.modules["etapa275"] = etapa275
    spec.loader.exec_module(etapa275)
arbmod = etapa275.etapa268

SCALE = 12
NCELLS = 16
MAX_DEPTH = 4
PRECISION = 70

def split_candidate(a, b, box, coordinate):
    if coordinate == 0:
        return [(x,y,box) for x,y in etapa275.split_time(a,b)]
    left,right=etapa275.split_box(box,coordinate)
    return [(a,b,left),(a,b,right)]

def score_split(children):
    """Retorna o pior limite inferior de Gershgorin entre os dois filhos."""
    scores=[]
    for a,b,box in children:
        _,bounds=arbmod.certify_cell(a,b,box)
        scores.append(min(v.lower() for v in bounds))
    return min(scores)

def adaptive_cover(t0,t1,scale,max_depth=MAX_DEPTH):
    from flint import ctx
    ctx.dps=PRECISION
    s=Fraction(scale)
    initial=tuple(v*s for v in arbmod.AMPLITUDES)
    certified=[]
    unresolved=[]

    def visit(a,b,box,depth):
        ok,bounds=arbmod.certify_cell(a,b,box)
        if ok:
            certified.append(bounds)
            return
        if depth>=max_depth:
            unresolved.append((a,b,box))
            return
        candidates=[]
        for coordinate in range(5):
            children=split_candidate(a,b,box,coordinate)
            candidates.append((score_split(children),coordinate,children))
        # Maior pior limite inferior; empate resolvido pela ordem tempo,x,y,z,h.
        _,_,chosen=max(candidates,key=lambda item:(item[0],-item[1]))
        for child in chosen:
            visit(*child,depth+1)

    visit(Fraction(t0),Fraction(t1),initial,0)
    lowers=[v.lower() for bounds in certified for v in bounds]
    return {"complete":not unresolved,"certified":len(certified),
            "unresolved":len(unresolved),"minimum":min(lowers) if lowers else None}

def audit_adaptive():
    rows=[adaptive_cover(a,b,SCALE,MAX_DEPTH)
          for a,b in arbmod.partition(-1,1,NCELLS)]
    minima=[r["minimum"] for r in rows if r["minimum"] is not None]
    return {"covered":sum(r["complete"] for r in rows),
            "certified":sum(r["certified"] for r in rows),
            "unresolved":sum(r["unresolved"] for r in rows),
            "minimum":min(minima) if minima else None}

class Etapa279AdaptiveTests(unittest.TestCase):
    def test_all_five_split_coordinates_partition_exactly(self):
        box=tuple(Fraction(v) for v in (-12,12)*4)
        for coordinate in range(5):
            children=split_candidate(Fraction(-1),Fraction(1),box,coordinate)
            self.assertEqual(len(children),2)
            (a0,b0,box0),(a1,b1,box1)=children
            if coordinate == 0:
                self.assertEqual((a0,b0,a1,b1),
                                 (Fraction(-1),Fraction(0),Fraction(0),Fraction(1)))
                self.assertEqual(box0,box)
                self.assertEqual(box1,box)
            else:
                self.assertEqual((a0,b0),(Fraction(-1),Fraction(1)))
                self.assertEqual((a1,b1),(Fraction(-1),Fraction(1)))
                dim=2*(coordinate-1)
                self.assertEqual(box0[:dim],box[:dim])
                self.assertEqual(box0[dim],box[dim])
                self.assertEqual(box0[dim+1],box1[dim])
                self.assertEqual(box1[dim+1],box[dim+1])
                self.assertEqual(box0[dim+2:],box[dim+2:])
                self.assertEqual(box1[:dim],box[:dim])
                self.assertEqual(box1[dim+2:],box[dim+2:])

    def test_time_split_preserves_amplitudes(self):
        box=tuple(Fraction(v) for v in (-12,12)*4)
        children=split_candidate(Fraction(-1),Fraction(1),box,0)
        self.assertEqual(children[0][2],box)
        self.assertEqual(children[1][2],box)
        self.assertEqual(children[0][1],children[1][0])

    def test_amplitude_split_preserves_time(self):
        box=tuple(Fraction(v) for v in (-12,12)*4)
        children=split_candidate(Fraction(-1),Fraction(1),box,1)
        self.assertEqual(children[0][0:2],(Fraction(-1),Fraction(1)))
        self.assertEqual(children[1][0:2],(Fraction(-1),Fraction(1)))

    def test_reference_cell_certifies(self):
        result=adaptive_cover(0,0,SCALE,max_depth=0)
        self.assertTrue(result["complete"])
        self.assertEqual(result["certified"],1)

    def test_protocol_parameters(self):
        self.assertEqual((SCALE,NCELLS,MAX_DEPTH,PRECISION),(12,16,4,70))

if __name__=="__main__":
    print("Etapa 279 — bisseção adaptativa por folga de Gershgorin")
    result=audit_adaptive()
    print(f"estratégia=adaptativa; escala={SCALE}; profundidade={MAX_DEPTH}; "
          f"macrocélulas={result['covered']}/{NCELLS}; "
          f"folhas certificadas={result['certified']}; "
          f"inconclusivas={result['unresolved']}; "
          f"menor limite={result['minimum']}")
    unittest.main(verbosity=2)
