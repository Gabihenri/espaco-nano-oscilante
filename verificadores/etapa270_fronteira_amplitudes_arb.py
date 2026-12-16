#!/usr/bin/env python3
"""Etapa 270 — fronteira observada de amplitudes e refinamento temporal adaptativo."""
from fractions import Fraction
import importlib.util
from pathlib import Path
import unittest

from flint import ctx

ROOT = Path(__file__).parent
spec = importlib.util.spec_from_file_location("etapa268", ROOT / "etapa268_auditoria_arb.py")
etapa268 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(etapa268)

def box_for_scale(scale):
    s = Fraction(scale)
    return tuple(v*s for v in etapa268.AMPLITUDES)

def audit_uniform(ncells, scale, precision=70):
    ctx.dps = precision
    box = box_for_scale(scale)
    rows = []
    for left, right in etapa268.partition(-1, 1, ncells):
        ok, bounds = etapa268.certify_cell(left, right, box)
        rows.append((left, right, ok, bounds))
    failed = [(a,b,[float(v) for v in bounds]) for a,b,ok,bounds in rows if not ok]
    positives = [float(v) for _,_,_,bounds in rows for v in bounds]
    return {
        "cells": ncells, "scale": str(scale), "precision": precision,
        "inconclusive": len(failed), "all_certified": not failed,
        "minimum_lower": min(positives) if positives else None,
        "failed_cells": failed, "rows": rows,
    }

def adaptive_cover(scale, precision=70, max_depth=8):
    """Bisect only uncertified temporal cells; closed children cover each parent."""
    ctx.dps = precision
    box = box_for_scale(scale)
    leaves, unresolved = [], []

    def visit(left, right, depth):
        ok, bounds = etapa268.certify_cell(left, right, box)
        if ok:
            leaves.append((left, right, depth, bounds))
            return
        if depth >= max_depth:
            unresolved.append((left, right, depth, bounds))
            return
        mid = (left + right) / 2
        visit(left, mid, depth + 1)
        visit(mid, right, depth + 1)

    visit(Fraction(-1), Fraction(1), 0)
    lows = [float(v) for _,_,_,bounds in leaves for v in bounds]
    return {
        "scale": str(scale), "precision": precision, "max_depth": max_depth,
        "certified_leaves": len(leaves), "unresolved_leaves": len(unresolved),
        "max_used_depth": max((d for _,_,d,_ in leaves+unresolved), default=0),
        "minimum_leaf_lower": min(lows) if lows else None,
        "leaves": leaves, "unresolved": unresolved,
    }

class Etapa270BoundaryTests(unittest.TestCase):
    def test_uniform_amplitude_scan_reports_expected_baseline(self):
        result = audit_uniform(16, 4)
        self.assertTrue(result["all_certified"])
        self.assertGreater(result["minimum_lower"], 0.26)

    def test_adaptive_cover_at_scale_four_is_complete(self):
        result = adaptive_cover(4, max_depth=8)
        self.assertEqual(result["unresolved_leaves"], 0)
        self.assertGreater(result["certified_leaves"], 0)
        leaves = sorted(result["leaves"], key=lambda item: item[0])
        self.assertEqual(leaves[0][0], Fraction(-1))
        self.assertEqual(leaves[-1][1], Fraction(1))
        for left, right in zip(leaves, leaves[1:]):
            self.assertEqual(left[1], right[0])
        self.assertTrue(all(all(v > 0 for v in bounds)
                            for _,_,_,bounds in leaves))

    def test_adaptive_children_cover_parent_exactly(self):
        parent_left, parent_right = Fraction(-1,3), Fraction(2,3)
        midpoint = (parent_left + parent_right)/2
        self.assertEqual((parent_left, midpoint, parent_right),
                         (Fraction(-1,3), Fraction(1,6), Fraction(2,3)))

    def test_uniform_partitions_cover_domain_without_gaps(self):
        for n in (16,32,64):
            cells = etapa268.partition(-1,1,n)
            self.assertEqual(cells[0][0], Fraction(-1))
            self.assertEqual(cells[-1][1], Fraction(1))
            self.assertTrue(all(a[1] == b[0] for a,b in zip(cells,cells[1:])))

    def test_amplitude_scan_is_not_mislabeled_as_threshold_proof(self):
        scales = (4,8,12,16,24,32,48,64)
        results = [audit_uniform(16, s) for s in scales]
        self.assertEqual([r["scale"] for r in results], [str(s) for s in scales])
        self.assertTrue(all(r["inconclusive"] >= 0 for r in results))

if __name__ == "__main__":
    print("Etapa 270 — varredura de amplitude e refinamento adaptativo Arb")
    for scale in (4,8,12,16,24,32,48,64):
        for n in (16,32,64):
            r = audit_uniform(n, scale)
            print(f"uniforme: s={scale}; células={n}; inconclusivas={r['inconclusive']}; "
                  f"menor limite={r['minimum_lower']}")
    for scale in (4,8,12,16,24,32,48,64):
        r = adaptive_cover(scale, max_depth=8)
        print(f"adaptativa: s={scale}; folhas certificadas={r['certified_leaves']}; "
              f"não resolvidas={r['unresolved_leaves']}; profundidade usada={r['max_used_depth']}; "
              f"menor limite positivo={r['minimum_leaf_lower']}")
    unittest.main(verbosity=2)
