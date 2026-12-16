#!/usr/bin/env python3
"""Etapa 273 — cobertura adaptativa no espaço de amplitudes com Arb."""
from fractions import Fraction
import importlib.util
from pathlib import Path
import unittest

from flint import ctx

ROOT = Path(__file__).parent
spec = importlib.util.spec_from_file_location("etapa268", ROOT / "etapa268_auditoria_arb.py")
etapa268 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(etapa268)

def split_box(box, dim):
    """Bisect one of four closed rational amplitude intervals exactly."""
    if len(box) != 8 or dim not in range(4):
        raise ValueError("caixa 4D e dimensão 0..3 são obrigatórias")
    lo, hi = Fraction(box[2*dim]), Fraction(box[2*dim+1])
    mid = (lo + hi) / 2
    left, right = list(box), list(box)
    left[2*dim+1] = mid
    right[2*dim] = mid
    return tuple(left), tuple(right)

def adaptive_amplitude_cover(t0, t1, scale, precision=70, max_depth=8):
    """Cover the joint four-amplitude box; every terminal leaf must certify."""
    ctx.dps = precision
    s = Fraction(scale)
    initial = tuple(v*s for v in etapa268.AMPLITUDES)
    certified, unresolved = [], []

    def visit(box, depth):
        ok, bounds = etapa268.certify_cell(t0, t1, box)
        if ok:
            certified.append((box, depth, bounds))
            return
        if depth >= max_depth:
            unresolved.append((box, depth, bounds))
            return
        dim = depth % 4
        left, right = split_box(box, dim)
        visit(left, depth+1)
        visit(right, depth+1)

    visit(initial, 0)
    lower_values = [v for _,_,bounds in certified for v in bounds]
    return {
        "scale": str(scale), "t0": str(t0), "t1": str(t1),
        "max_depth": max_depth, "certified_leaves": len(certified),
        "unresolved_leaves": len(unresolved),
        "complete": not unresolved,
        "minimum_certified_lower": min(lower_values) if lower_values else None,
        "certified": certified, "unresolved": unresolved,
    }

def audit_scale(scale, ncells=16, max_depth=8):
    rows = []
    for t0, t1 in etapa268.partition(-1, 1, ncells):
        rows.append(adaptive_amplitude_cover(t0, t1, scale, max_depth=max_depth))
    return {
        "scale": scale, "time_cells": ncells,
        "fully_covered_time_cells": sum(r["complete"] for r in rows),
        "total_certified_leaves": sum(r["certified_leaves"] for r in rows),
        "total_unresolved_leaves": sum(r["unresolved_leaves"] for r in rows),
        "minimum_certified_lower": min(
            (r["minimum_certified_lower"] for r in rows
             if r["minimum_certified_lower"] is not None), default=None),
        "rows": rows,
    }

class Etapa273AmplitudeCoverTests(unittest.TestCase):
    def test_split_children_cover_parent_exactly(self):
        box = (-2,2,-3,3,-4,4,-5,5)
        for dim in range(4):
            left, right = split_box(box, dim)
            self.assertEqual(left[2*dim], box[2*dim])
            self.assertEqual(right[2*dim+1], box[2*dim+1])
            self.assertEqual(left[2*dim+1], right[2*dim])
            for j in range(8):
                if j not in (2*dim,2*dim+1):
                    self.assertEqual(left[j], box[j])
                    self.assertEqual(right[j], box[j])

    def test_partition_covers_time_interval(self):
        for n in (16,32):
            cells = etapa268.partition(-1,1,n)
            self.assertEqual(cells[0][0], Fraction(-1))
            self.assertEqual(cells[-1][1], Fraction(1))
            self.assertTrue(all(a[1] == b[0] for a,b in zip(cells,cells[1:])))

    def test_reference_box_is_certified_without_amplitude_splitting(self):
        result = adaptive_amplitude_cover(Fraction(0),Fraction(0),4,max_depth=0)
        self.assertTrue(result["complete"])
        self.assertEqual(result["certified_leaves"],1)

    def test_unresolved_leaf_is_not_mislabeled_as_failure_of_spd(self):
        result = adaptive_amplitude_cover(Fraction(-1),Fraction(1),16,max_depth=0)
        self.assertFalse(result["complete"])
        self.assertGreater(result["unresolved_leaves"],0)

    def test_depth_round_robin_splits_all_four_coordinates(self):
        box = (-1,1,-1,1,-1,1,-1,1)
        for depth in range(4):
            box, _ = split_box(box, depth % 4)
        widths = [box[2*i+1]-box[2*i] for i in range(4)]
        self.assertEqual(widths,[Fraction(1)]*4)

if __name__ == "__main__":
    print("Etapa 273 — cobertura adaptativa em quatro amplitudes")
    for scale in (8,12,16):
        r = audit_scale(scale, ncells=16, max_depth=8)
        print(f"s={scale}; células temporais totalmente cobertas="
              f"{r['fully_covered_time_cells']}/16; folhas certificadas="
              f"{r['total_certified_leaves']}; inconclusivas="
              f"{r['total_unresolved_leaves']}; menor limite positivo="
              f"{r['minimum_certified_lower']}")
    unittest.main(verbosity=2)
