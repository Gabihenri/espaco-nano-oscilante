#!/usr/bin/env python3
"""Etapa 269 — robustez do certificado Arb a precisão, malha e amplitudes."""
from fractions import Fraction
import importlib.util
from pathlib import Path
import unittest

from flint import ctx

ROOT = Path(__file__).parent
spec = importlib.util.spec_from_file_location("etapa268", ROOT / "etapa268_auditoria_arb.py")
etapa268 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(etapa268)

BASE_BOX = etapa268.AMPLITUDES

def amplitude_box(scale):
    s = Fraction(scale)
    return tuple(v*s for v in BASE_BOX)

def audit_grid(ncells, precision, scale=1):
    ctx.dps = precision
    box = amplitude_box(scale)
    results = []
    for left, right in etapa268.partition(-1, 1, ncells):
        ok, bounds = etapa268.certify_cell(left, right, box)
        results.append((ok, bounds))
    failures = sum(not ok for ok, _ in results)
    positive_lowers = [
        float(v.lower()) for _, bounds in results for v in bounds
        if bool(v > 0)
    ]
    min_lower = min(positive_lowers) if positive_lowers else None
    return {
        "cells": ncells, "precision": precision, "amplitude_scale": str(scale),
        "inconclusive_cells": failures, "minimum_positive_lower": min_lower,
        "all_certified": failures == 0,
        "bounds": results,
    }

class Etapa269RobustnessTests(unittest.TestCase):
    def test_precision_sweep_preserves_16_cell_certificate(self):
        for precision in (40, 60, 70, 100):
            result = audit_grid(16, precision, 1)
            self.assertTrue(result["all_certified"],
                            (precision, result["inconclusive_cells"]))

    def test_temporal_refinement_16_32_64_cells(self):
        for ncells in (16, 32, 64):
            result = audit_grid(ncells, 70, 1)
            self.assertTrue(result["all_certified"], ncells)

    def test_amplitude_sensitivity_scales(self):
        # The full box is the theorem target; smaller boxes test margin.
        for scale in (Fraction(1,4), Fraction(1,2), Fraction(3,4), Fraction(1)):
            result = audit_grid(16, 70, scale)
            self.assertTrue(result["all_certified"],
                            (str(scale), result["inconclusive_cells"]))

    def test_moderate_amplitude_enlargement_retains_smaller_margin(self):
        baseline = audit_grid(16, 70, 1)
        enlarged = audit_grid(16, 70, Fraction(5,4))
        self.assertTrue(enlarged["all_certified"])
        self.assertLess(enlarged["minimum_positive_lower"],
                        baseline["minimum_positive_lower"])

    def test_amplitude_scale_two_retains_positive_certificate(self):
        baseline = audit_grid(16, 70, 1)
        enlarged = audit_grid(16, 70, 2)
        self.assertTrue(enlarged["all_certified"])
        self.assertLess(enlarged["minimum_positive_lower"],
                        baseline["minimum_positive_lower"])

    def test_amplitude_scale_four_retains_positive_certificate(self):
        baseline = audit_grid(16, 70, 1)
        enlarged = audit_grid(16, 70, 4)
        self.assertTrue(enlarged["all_certified"])
        self.assertLess(enlarged["minimum_positive_lower"],
                        baseline["minimum_positive_lower"])

    def test_precision_setting_is_applied(self):
        for precision in (40, 60, 70, 100):
            ctx.dps = precision
            self.assertEqual(ctx.dps, precision)

if __name__ == "__main__":
    print("Etapa 269 — robustez Arb")
    for precision in (40, 60, 70, 100):
        result = audit_grid(16, precision, 1)
        print(f"precisão={precision}; células=16; inconclusivas={result['inconclusive_cells']}; "
              f"menor limite positivo={result['minimum_positive_lower']}")
    for ncells in (16, 32, 64):
        result = audit_grid(ncells, 70, 1)
        print(f"precisão=70; células={ncells}; inconclusivas={result['inconclusive_cells']}; "
              f"menor limite positivo={result['minimum_positive_lower']}")
    for scale in (Fraction(1,4), Fraction(1,2), Fraction(3,4), Fraction(1), Fraction(5,4), Fraction(2), Fraction(4)):
        result = audit_grid(16, 70, scale)
        print(f"amplitude=±{scale}; células=16; inconclusivas={result['inconclusive_cells']}; "
              f"menor limite positivo={result['minimum_positive_lower']}")
    unittest.main(verbosity=2)
