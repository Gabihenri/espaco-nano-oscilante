#!/usr/bin/env python3
"""Etapa 233: realidade de Fourier e pullback em coordenadas reais."""
import sympy as sp
import unittest

t = sp.symbols("t", real=True)

def bg(name):
    return sp.Function(name, real=True)(t)

c, A, K, p, W = [bg(n) for n in ("c", "A", "K", "p", "W")]

# Real coordinates, velocities and accelerations for one representative.
names = ("xr", "yr", "xs", "ys", "xh", "yh")
q = sp.symbols(" ".join(names), real=True)
xr, yr, xs, ys, xh, yh = q
v = sp.symbols("vxr vyr vxs vys vxh vyh", real=True)
vxr, vyr, vxs, vys, vxh, vyh = v
acc = sp.symbols("axr ayr axs ays axh ayh", real=True)

def total_D(expr):
    out = sp.diff(expr, t)
    out += sum(sp.diff(expr, qi)*vi for qi, vi in zip(q, v))
    out += sum(sp.diff(expr, vi)*ai for vi, ai in zip(v, acc))
    return sp.expand(out)

def EL(expr, variable, velocity=None):
    if velocity is None:
        return sp.diff(expr, variable)
    return sp.diff(expr, variable) - total_D(sp.diff(expr, velocity))

I = sp.I
Qr, Qr_bar = xr + I*yr, xr - I*yr
Qs, Qs_bar = xs + I*ys, xs - I*ys
Qsd, Qsd_bar = vxs + I*vys, vxs - I*vys
hd, hd_bar = vxh + I*vyh, vxh - I*vyh

L_plus = -c * Qr * (p*Qsd + W*Qs) * hd
L_minus = -c * Qr_bar * (p*Qsd_bar + W*Qs_bar) * hd_bar
L_pair = sp.expand(L_plus + L_minus)

# Independent real lapse/shift coordinates.
xa, ya, xc, yc = sp.symbols("x_alpha y_alpha x_chi y_chi", real=True)
alpha, alpha_bar = xa + I*ya, xa - I*ya
chi, chi_bar = xc + I*yc, xc - I*yc
L_ind = -c*alpha*chi*hd - c*alpha_bar*chi_bar*hd_bar

sub = {
    xa: A*xr, ya: A*yr,
    xc: K*(p*vxs + W*xs), yc: K*(p*vys + W*ys),
}
L_reduced = sp.expand(L_ind.subs(sub))

# Independent variations in lapse/shift coordinates, then pull back.
E_xa = EL(L_ind, xa).subs(sub)
E_ya = EL(L_ind, ya).subs(sub)
E_xc = EL(L_ind, xc).subs(sub)
E_yc = EL(L_ind, yc).subs(sub)

class Stage233Tests(unittest.TestCase):
    def test_pair_action_is_real(self):
        self.assertEqual(sp.simplify(sp.im(L_pair)), 0)

    def test_negative_mode_is_complex_conjugate(self):
        self.assertEqual(sp.simplify(Qr_bar-sp.conjugate(Qr)), 0)
        self.assertEqual(sp.simplify(Qs_bar-sp.conjugate(Qs)), 0)
        self.assertEqual(sp.simplify(hd_bar-sp.conjugate(hd)), 0)
        self.assertEqual(sp.simplify(L_minus-sp.conjugate(L_plus)), 0)

    def test_full_pair_equals_twice_real_part(self):
        self.assertEqual(sp.simplify(L_pair-2*sp.re(L_plus)), 0)

    def test_lapse_pullback_real_coordinate_x(self):
        self.assertEqual(sp.simplify(EL(L_reduced, xr)-A*E_xa), 0)

    def test_lapse_pullback_real_coordinate_y(self):
        self.assertEqual(sp.simplify(EL(L_reduced, yr)-A*E_ya), 0)

    def test_shift_pullback_x_includes_adjoint_derivative(self):
        direct = EL(L_reduced, xs, vxs)
        pullback = K*W*E_xc-total_D(K*p*E_xc)
        self.assertEqual(sp.simplify(direct-pullback), 0)

    def test_shift_pullback_y_includes_adjoint_derivative(self):
        direct = EL(L_reduced, ys, vys)
        pullback = K*W*E_yc-total_D(K*p*E_yc)
        self.assertEqual(sp.simplify(direct-pullback), 0)

    def test_omitting_shift_adjoint_fails(self):
        self.assertNotEqual(sp.simplify(EL(L_reduced,xs,vxs)-K*W*E_xc), 0)
        self.assertNotEqual(sp.simplify(EL(L_reduced,ys,vys)-K*W*E_yc), 0)

    def test_no_extra_half_from_conjugate_pair(self):
        self.assertNotEqual(sp.simplify(L_pair/2-L_pair), 0)

if __name__ == "__main__":
    print("L_plus =", sp.sstr(L_plus))
    print("L_pair =", sp.sstr(L_pair))
    print("L_pair - 2 Re(L_plus) =", sp.sstr(sp.simplify(L_pair-2*sp.re(L_plus))))
    unittest.main(verbosity=2)
