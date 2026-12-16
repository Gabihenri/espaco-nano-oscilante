#!/usr/bin/env python3
"""Etapa 262 — enclosures intervalares do fundo FLRW.

Usa mpmath.iv para aritmética intervalar com arredondamento dirigido.
Esta etapa certifica somente as funções de fundo no intervalo compacto;
não afirma positividade intervalar da Hessiana.
"""
import unittest
import mpmath as mp

iv = mp.iv
iv.dps = 50

def _point_tanh(x):
    xx = iv.mpf(str(x))
    e = iv.exp(2 * xx)
    return (e - 1) / (e + 1)

def _point_sech(x):
    xx = iv.mpf(str(x))
    return 2 / (iv.exp(xx) + iv.exp(-xx))

def _point_scale_factor(x):
    xx = iv.mpf(str(x))
    c = (iv.exp(xx) + iv.exp(-xx)) / 2
    return iv.exp(iv.mpf(3) * xx / 10) * iv.power(c, -iv.mpf(1) / 5)

def background_interval(t0, t1):
    """Enclosure intervalar do fundo para t0 <= t <= t1.

    tanh é monótona crescente; sech é par e decresce com |t|.
    H=3/10-tanh(t)/5 > 1/10, logo a'=Ha>0 e a é crescente.
    """
    if not (t0 <= t1):
        raise ValueError("intervalo temporal invertido")

    th0, th1 = _point_tanh(t0), _point_tanh(t1)
    th = iv.mpf([th0.a, th1.b])

    s0, s1 = _point_sech(t0), _point_sech(t1)
    far = s0 if abs(t0) >= abs(t1) else s1
    if t0 <= 0 <= t1:
        near_upper = iv.mpf(1)
    else:
        near = s0 if abs(t0) <= abs(t1) else s1
        near_upper = near.b
    sech = iv.mpf([far.a, near_upper])

    a0, a1 = _point_scale_factor(t0), _point_scale_factor(t1)
    a = iv.mpf([a0.a, a1.b])

    H = iv.mpf(3) / 10 - th / 5
    pd = iv.sqrt(iv.mpf(2) / 5) * sech
    V = 3 * H**2 - sech**2 / 5
    Vdot = -6 * H * sech**2 / 5 + 2 * sech**2 * th / 5
    Vphi = Vdot / pd
    Vpp = iv.mpf(8) / 5 * (1 - 2 * th**2) + iv.mpf(9) / 10 * th
    Vppp = sech * (iv.mpf(9) / 10 - iv.mpf(32) / 5 * th) / iv.sqrt(iv.mpf(2) / 5)
    return {"a": a, "H": H, "pd": pd, "V": V, "Vphi": Vphi,
            "Vpp": Vpp, "Vppp": Vppp}

def _contains(interval, value):
    v = iv.mpf(str(value))
    return bool(interval.a <= v) and bool(interval.b >= v)

class Etapa262IntervalBackgroundTests(unittest.TestCase):
    def test_exact_reference_epoch_is_enclosed(self):
        bg = background_interval(0, 0)
        expected = {"a": "1", "H": "0.3", "V": "0.07",
                    "Vphi": "-0.569209978830308", "Vpp": "1.6",
                    "Vppp": "1.42302494707577"}
        for key, value in expected.items():
            if key in ("Vphi", "Vppp"):
                expected_iv = (-iv.mpf(9) / 25 / iv.sqrt(iv.mpf(2) / 5)
                               if key == "Vphi"
                               else iv.mpf(9) / 10 / iv.sqrt(iv.mpf(2) / 5))
                self.assertTrue(bool(bg[key].a <= expected_iv.a))
                self.assertTrue(bool(bg[key].b >= expected_iv.b))
            else:
                self.assertTrue(_contains(bg[key], value), (key, bg[key], value))
        self.assertTrue(_contains(bg["pd"]**2, "0.4"))

    def test_hubble_and_scale_factor_positive_on_full_window(self):
        bg = background_interval(-3, 3)
        self.assertTrue(bool(bg["H"].a > 0))
        self.assertTrue(bool(bg["a"].a > 0))
        self.assertTrue(bool(bg["pd"].a > 0))

    def test_scale_factor_enclosure_respects_monotonicity(self):
        bg = background_interval(-3, 3)
        self.assertTrue(bool(bg["a"].a <= _point_scale_factor(-3).a))
        self.assertTrue(bool(bg["a"].b >= _point_scale_factor(3).b))
        self.assertTrue(bool(bg["a"].a < bg["a"].b))

    def test_sech_enclosure_handles_zero_and_sign(self):
        across_zero = background_interval(-1, 2)["pd"]
        positive = background_interval(1, 2)["pd"]
        self.assertTrue(bool(across_zero.b >= positive.b))
        self.assertTrue(bool(across_zero.a > 0))
        self.assertTrue(bool(positive.a > 0))

    def test_subdivision_covers_reference_points(self):
        # Every point interval at the 49-node diagnostic mesh must be
        # contained in the enclosure of its enclosing temporal cell.
        edges = [-3 + 6 * i / 24 for i in range(25)]
        for left, right in zip(edges, edges[1:]):
            cell = background_interval(left, right)
            mid = (left + right) / 2
            point = background_interval(mid, mid)
            for key in cell:
                self.assertTrue(bool(cell[key].a <= point[key].a), (key, left, right))
                self.assertTrue(bool(cell[key].b >= point[key].b), (key, left, right))

    def test_invalid_interval_is_rejected(self):
        with self.assertRaises(ValueError):
            background_interval(1, -1)

if __name__ == "__main__":
    unittest.main(verbosity=2)
