#!/usr/bin/env python3
"""Etapa 268 — auditoria independente com Arb (python-flint), sem mpmath.

Backend NumPy é requerido somente pelo módulo-base legado da Etapa 254.
"""
from fractions import Fraction
import importlib.util
from pathlib import Path
import unittest

from flint import arb, ctx
import sympy as sp

ctx.dps = 70  # precisão reforçada na auditoria independente
ROOT = Path(__file__).parent
spec = importlib.util.spec_from_file_location(
    "nano_model", ROOT / "avaliacao-hessiana-truncada-QQQ-hQQ-etapa254.py"
)
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)

def q(value):
    value = Fraction(value)
    return arb(f"{value.numerator}/{value.denominator}")

def interval(lo, hi):
    """Arb ball covering the exact rational interval [lo, hi]."""
    lo, hi = Fraction(lo), Fraction(hi)
    if lo > hi:
        raise ValueError("intervalo invertido")
    return q(lo).union(q(hi))

def endpoint_tanh(x):
    return q(x).tanh()

def endpoint_sech(x):
    return 1 / q(x).cosh()

def endpoint_scale_factor(x):
    xx = q(x)
    return (xx * 3 / 10).exp() / xx.cosh() ** (Fraction(1, 5))

def background_arb(t0, t1):
    t0, t1 = Fraction(t0), Fraction(t1)
    if t0 > t1:
        raise ValueError("intervalo temporal invertido")
    th0, th1 = endpoint_tanh(t0), endpoint_tanh(t1)
    th = th0.lower().union(th1.upper())

    s0, s1 = endpoint_sech(t0), endpoint_sech(t1)
    far = s0 if abs(t0) >= abs(t1) else s1
    if t0 <= 0 <= t1:
        sech_hi = arb(1)
    else:
        near = s0 if abs(t0) <= abs(t1) else s1
        sech_hi = near.upper()
    sech = far.lower().union(sech_hi)

    a0, a1 = endpoint_scale_factor(t0), endpoint_scale_factor(t1)
    a = a0.lower().union(a1.upper())
    H = arb(3) / 10 - th / 5
    pd = (arb(2) / 5).sqrt() * sech
    V = 3 * H**2 - sech**2 / 5
    Vdot = -6 * H * sech**2 / 5 + 2 * sech**2 * th / 5
    Vphi = Vdot / pd
    Vpp = arb(8) / 5 * (1 - 2 * th**2) + arb(9) / 10 * th
    Vppp = sech * (arb(9) / 10 - arb(32) / 5 * th) / (arb(2) / 5).sqrt()
    return {"a": a, "H": H, "pd": pd, "V": V, "Vphi": Vphi,
            "Vpp": Vpp, "Vppp": Vppp}

def arb_sqrt(value):
    return (value if isinstance(value, arb) else arb(value)).sqrt()

def eval_expr(expr, values):
    symbols = tuple(sorted(expr.free_symbols, key=str))
    if not symbols:
        return arb(str(expr))
    fn = sp.lambdify(
        symbols, expr,
        modules=[{"sqrt": arb_sqrt, "Abs": abs}, "math"],
    )
    return fn(*(values[s] for s in symbols))

def geometry(data, bg):
    values = {model.a: bg["a"], model.pd: bg["pd"],
              model.H: bg["H"], model.kappa: arb(1)}
    return {key: eval_expr(data[key], values) for key in ("m", "g1", "g2", "b")}

def hessian_arb(t0, t1, box):
    if len(box) != 8:
        raise ValueError("a caixa exige oito extremos")
    bg = background_arb(t0, t1)
    x, y, z, h = [interval(box[2*i], box[2*i+1]) for i in range(4)]
    A = bg["pd"] / (2 * bg["H"])
    Wpot = bg["Vphi"] + bg["V"] * bg["pd"] / bg["H"]
    Qp, Qq, Qr = x / 50, -3*y / 200, z / 100
    amps = {
        model.a: bg["a"], model.H: bg["H"], model.kappa: arb(1),
        model.pd: bg["pd"], model.Vphi: bg["Vphi"], model.V: bg["V"],
        model.Vpp: bg["Vpp"], model.Vppp: bg["Vppp"],
        model.Acoef[0]: A, model.Acoef[1]: A, model.Acoef[2]: A,
        model.Qp: Qp, model.Qq: Qq, model.Qr: Qr,
    }
    Ws = [[eval_expr(model.Wscalar[i,j], amps) for j in range(3)]
          for i in range(3)]
    gp, gq = geometry(model.geo_pq, bg), geometry(model.geo_qp, bg)
    Kp, Kq = bg["a"]**2 / (8*bg["H"]), bg["a"]**2 / (2*bg["H"])
    Wsub = {
        model.Ap: A, model.Aq: A, model.Kp: Kp, model.Kq: Kq,
        model.Wp: Wpot, model.Wq: Wpot,
        model.m1: gp["m"], model.m2: gq["m"],
        model.g11: gp["g1"], model.g12: gq["g1"],
        model.g21: gp["g2"], model.g22: gq["g2"],
        model.b1: gp["b"], model.b2: gq["b"],
        model.pd: bg["pd"], model.hr: h/125,
        model.Qp: Qp, model.Qq: Qq,
    }
    Wh = [[eval_expr(model.Whqq[i,j], Wsub) for j in range(4)]
          for i in range(4)]
    out = []
    sqrt2 = arb(2).sqrt()
    for i in range(4):
        row = []
        for j in range(4):
            free = bg["a"]**3 if i == j and i < 3 else (
                bg["a"]**3/16 if i == j == 3 else arb(0))
            scalar = Ws[i][j] if i < 3 and j < 3 else arb(0)
            scale = (4 if i == 3 else 1) * (4 if j == 3 else 1)
            row.append(scale * (free + (scalar + Wh[i][j])/sqrt2))
        out.append(row)
    return out

def gershgorin_lower_bounds(matrix):
    result = []
    for i in range(4):
        # abs_upper() is a rigorously outward-rounded nonnegative upper bound.
        radius = arb(0)
        for j in range(4):
            if i != j:
                radius += matrix[i][j].abs_upper()
        result.append((matrix[i][i].lower() - radius).lower())
    return result

def certify_cell(t0, t1, box):
    matrix = hessian_arb(t0, t1, box)
    bounds = gershgorin_lower_bounds(matrix)
    return all(bool(v > 0) for v in bounds), bounds

def partition(t0, t1, n):
    t0, t1 = Fraction(t0), Fraction(t1)
    return [(t0 + (t1-t0)*i/n, t0 + (t1-t0)*(i+1)/n)
            for i in range(n)]

AMPLITUDES = (-1, 1, -1, 1, -1, 1, -1, 1)

class Etapa268ArbIndependentTests(unittest.TestCase):
    def test_symbolic_hessian_blocks_are_exactly_symmetric(self):
        self.assertEqual(model.Wscalar - model.Wscalar.T, sp.zeros(3))
        self.assertEqual(model.Whqq - model.Whqq.T, sp.zeros(4))

    def test_arb_reference_epoch_contains_identity(self):
        matrix = hessian_arb(Fraction(0), Fraction(0), (0,)*8)
        for i in range(4):
            for j in range(4):
                target = arb(1 if i == j else 0)
                self.assertTrue(matrix[i][j].overlaps(target), (i,j,matrix[i][j]))
        self.assertTrue(all(v > 0 for v in gershgorin_lower_bounds(matrix)))

    def test_independent_arb_certifies_all_16_temporal_cells(self):
        cells = partition(-1, 1, 16)
        self.assertEqual(cells[0][0], Fraction(-1))
        self.assertEqual(cells[-1][1], Fraction(1))
        for (a,b),(c,d) in zip(cells,cells[1:]):
            self.assertEqual(b,c)
        failures = []
        for left, right in cells:
            ok, bounds = certify_cell(left, right, AMPLITUDES)
            if not ok:
                failures.append((str(left), str(right), [v.str(18) for v in bounds]))
        self.assertFalse(failures, failures)

    def test_four_cell_refinement_is_fully_certified(self):
        results = [certify_cell(a, b, AMPLITUDES) for a, b in partition(-1, 1, 4)]
        self.assertTrue(all(ok for ok, _ in results),
                        [[v.str(18) for v in bounds] for ok, bounds in results if not ok])

    def test_two_cell_refinement_remains_inconclusive(self):
        results = [certify_cell(a, b, AMPLITUDES) for a, b in partition(-1, 1, 2)]
        self.assertFalse(all(ok for ok, _ in results))

    def test_single_unsplit_cell_is_not_claimed_certified(self):
        ok, bounds = certify_cell(-1, 1, AMPLITUDES)
        self.assertFalse(ok, [v.str(18) for v in bounds])

    def test_arb_ball_bounds_are_outward_and_positive_for_local_box(self):
        ok, bounds = certify_cell(Fraction(-1,100), Fraction(1,100),
                                  (Fraction(-1,10), Fraction(1,10))*4)
        self.assertTrue(ok, [v.str(18) for v in bounds])

    def test_invalid_temporal_interval_is_rejected(self):
        with self.assertRaises(ValueError):
            background_arb(1, -1)

if __name__ == "__main__":
    print("Etapa 268 — auditoria independente Arb/python-flint")
    for n in (1, 2, 4, 8, 16):
        vals = []
        failed = 0
        for left, right in partition(-1, 1, n):
            ok, bounds = certify_cell(left, right, AMPLITUDES)
            failed += not ok
            vals.extend(bounds)
        smallest = min(v.lower() for v in vals)
        print(f"células={n}; inconclusivas={failed}; menor limite={smallest.str(18, radius=False)}")
    unittest.main(verbosity=2)
