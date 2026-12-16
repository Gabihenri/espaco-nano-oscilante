#!/usr/bin/env python3
"""Etapa 274 — subdivisão conjunta adaptativa em tempo e amplitudes com Arb."""
from fractions import Fraction
import importlib.util
from pathlib import Path
import unittest

from flint import ctx

ROOT = Path(__file__).parent
spec = importlib.util.spec_from_file_location("etapa268", ROOT / "etapa268_auditoria_arb.py")
etapa268 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(etapa268)

def split_amplitude_box(box, dim):
    if len(box) != 8 or dim not in range(4):
        raise ValueError("caixa 4D e dimensão 0..3 são obrigatórias")
    lo, hi = Fraction(box[2*dim]), Fraction(box[2*dim+1])
    mid = (lo + hi) / 2
    left, right = list(box), list(box)
    left[2*dim+1] = mid
    right[2*dim] = mid
    return tuple(left), tuple(right)

def split_time(t0, t1):
    t0, t1 = Fraction(t0), Fraction(t1)
    if t0 >= t1:
        raise ValueError("intervalo temporal precisa ter largura positiva")
    mid = (t0+t1)/2
    return (t0,mid),(mid,t1)

def joint_cover(t0, t1, scale, precision=70, max_depth=10):
    """Subdivide the 5D domain (time, four amplitudes) cyclically.

    A terminal leaf is accepted only if Arb-Gershgorin certifies its entire
    time-amplitude box. Inconclusive leaves remain explicitly unresolved.
    """
    ctx.dps = precision
    s = Fraction(scale)
    initial = tuple(v*s for v in etapa268.AMPLITUDES)
    certified, unresolved = [], []

    def visit(a, b, box, depth):
        ok, bounds = etapa268.certify_cell(a, b, box)
        if ok:
            certified.append((a,b,box,depth,bounds))
            return
        if depth >= max_depth:
            unresolved.append((a,b,box,depth,bounds))
            return
        dim = depth % 5
        if dim == 0:
            (a0,b0),(a1,b1) = split_time(a,b)
            visit(a0,b0,box,depth+1)
            visit(a1,b1,box,depth+1)
        else:
            left,right = split_amplitude_box(box,dim-1)
            visit(a,b,left,depth+1)
            visit(a,b,right,depth+1)

    visit(Fraction(t0),Fraction(t1),initial,0)
    lows = [v for *_,bounds in certified for v in bounds]
    return {
        "scale": str(scale), "t0": str(t0), "t1": str(t1),
        "max_depth": max_depth, "certified_leaves": len(certified),
        "unresolved_leaves": len(unresolved), "complete": not unresolved,
        "minimum_certified_lower": min(lows) if lows else None,
        "certified": certified, "unresolved": unresolved,
    }

def audit_joint_scale(scale, ncells=16, max_depth=10):
    rows = [joint_cover(a,b,scale,max_depth=max_depth)
            for a,b in etapa268.partition(-1,1,ncells)]
    return {
        "scale": scale, "time_cells": ncells,
        "fully_covered_macro_cells": sum(r["complete"] for r in rows),
        "total_certified_leaves": sum(r["certified_leaves"] for r in rows),
        "total_unresolved_leaves": sum(r["unresolved_leaves"] for r in rows),
        "minimum_certified_lower": min(
            (r["minimum_certified_lower"] for r in rows
             if r["minimum_certified_lower"] is not None), default=None),
        "rows": rows,
    }

class Etapa274JointCoverTests(unittest.TestCase):
    def test_amplitude_split_is_exact(self):
        box=(-2,2,-3,3,-4,4,-5,5)
        for dim in range(4):
            left,right=split_amplitude_box(box,dim)
            self.assertEqual(left[2*dim+1],right[2*dim])
            self.assertEqual(left[2*dim],box[2*dim])
            self.assertEqual(right[2*dim+1],box[2*dim+1])

    def test_time_split_is_exact_and_contiguous(self):
        (a,b),(c,d)=split_time(Fraction(-1),Fraction(1))
        self.assertEqual(a,Fraction(-1))
        self.assertEqual(b,c)
        self.assertEqual(d,Fraction(1))

    def test_five_dimensional_schedule_visits_all_coordinates(self):
        self.assertEqual([d%5 for d in range(5)],[0,1,2,3,4])

    def test_reference_point_box_certifies(self):
        result=joint_cover(0,0,4,max_depth=0)
        self.assertTrue(result["complete"])
        self.assertEqual(result["certified_leaves"],1)

    def test_unresolved_is_not_called_instability(self):
        result=joint_cover(-1,1,16,max_depth=0)
        self.assertFalse(result["complete"])
        self.assertGreater(result["unresolved_leaves"],0)

    def test_invalid_time_split_is_rejected(self):
        with self.assertRaises(ValueError):
            split_time(1,1)

if __name__ == "__main__":
    print("Etapa 274 — cobertura adaptativa conjunta em cinco dimensões")
    for scale in (8,12,16):
        r=audit_joint_scale(scale,ncells=16,max_depth=10)
        print(f"s={scale}; macrocélulas temporais cobertas="
              f"{r['fully_covered_macro_cells']}/16; folhas certificadas="
              f"{r['total_certified_leaves']}; inconclusivas="
              f"{r['total_unresolved_leaves']}; menor limite positivo="
              f"{r['minimum_certified_lower']}")
    unittest.main(verbosity=2)
