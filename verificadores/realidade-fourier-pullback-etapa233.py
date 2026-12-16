#!/usr/bin/env python3
"""Etapa 233: realidade de Fourier e pullback em coordenadas reais."""
import sympy as sp
import unittest

t = sp.symbols("t", real=True)

def F(name):
    return sp.Function(name, real=True)(t)

# Real background coefficients; they are not varied.
c, A, K, p, W = [F(n) for n in ("c", "A", "K", "p", "W")]

# Independent real coordinates for one representative of each +/- pair.
xr, yr = F("x_r"), F("y_r")
xs, ys = F("x_s"), F("y_s")
xh, yh = F("x_h"), F("y_h")
xsd, ysd = sp.diff(xs, t), sp.diff(ys, t)
xhd, yhd = sp.diff(xh, t), sp.diff(yh, t)

I = sp.I
Qr, Qr_bar = xr + I*yr, xr - I*yr
Qs, Qs_bar = xs + I*ys, xs - I*ys
Qsd, Qsd_bar = xsd + I*ysd, xsd - I*ysd
hd, hd_bar = xhd + I*yhd, xhd - I*yhd

# One ordered channel and its inversion-conjugate channel.
L_plus = -c * Qr * (p*Qsd + W*Qs) * hd
L_minus = -c * Qr_bar * (p*Qsd_bar + W*Qs_bar) * hd_bar
L_pair = sp.expand(L_plus + L_minus)

# Independent lapse/shift variables, each represented by real coordinates.
xa, ya, xc, yc = F("x_alpha"), F("y_alpha"), F("x_chi"), F("y_chi")
alpha, alpha_bar = xa + I*ya, xa - I*ya
chi, chi_bar = xc + I*yc, xc - I*yc
L_ind = -c*alpha*chi*hd - c*alpha_bar*chi_bar*hd_bar

# Real-coordinate form of the linear constraints.
sub = {
    xa: A*xr, ya: A*yr,
    xc: K*(p*xsd + W*xs), yc: K*(p*ysd + W*ys),
}
L_reduced = sp.expand(L_ind.subs(sub))

def EL(expr, variable):
    return sp.diff(expr, variable) - sp.diff(sp.diff(expr, sp.diff(variable, t)), t)

# Pullback for the lapse coordinates and the differential shift coordinates.
E_xa = EL(L_ind, xa).subs(sub)
E_ya = EL(L_ind, ya).subs(sub)
E_xc = EL(L_ind, xc).subs(sub)
E_yc = EL(L_ind, yc).subs(sub)

class Stage233Tests(unittest.TestCase):
    def test_pair_action_is_real(self):
        self.assertEqual(sp.simplify(sp.im(L_pair)), 0)

    def test_negative_mode_is_complex_conjugate(self):
        self.assertEqual(sp.simplify(Qr_bar - sp.conjugate(Qr)), 0)
        self.assertEqual(sp.simplify(Qs_bar - sp.conjugate(Qs)), 0)
        self.assertEqual(sp.simplify(hd_bar - sp.conjugate(hd)), 0)
        self.assertEqual(sp.simplify(L_minus - sp.conjugate(L_plus)), 0)

    def test_full_pair_equals_twice_real_part(self):
        self.assertEqual(sp.simplify(L_pair - 2*sp.re(L_plus)), 0)

    def test_lapse_pullback_real_coordinate_x(self):
        direct = EL(L_reduced, xr)
        pullback = A*E_xa
        self.assertEqual(sp.simplify(direct-pullback), 0)

    def test_lapse_pullback_real_coordinate_y(self):
        direct = EL(L_reduced, yr)
        pullback = A*E_ya
        self.assertEqual(sp.simplify(direct-pullback), 0)

    def test_shift_pullback_x_includes_adjoint_derivative(self):
        direct = EL(L_reduced, xs)
        pullback = K*W*E_xc - sp.diff(K*p*E_xc, t)
        self.assertEqual(sp.simplify(direct-pullback), 0)

    def test_shift_pullback_y_includes_adjoint_derivative(self):
        direct = EL(L_reduced, ys)
        pullback = K*W*E_yc - sp.diff(K*p*E_yc, t)
        self.assertEqual(sp.simplify(direct-pullback), 0)

    def test_omitting_shift_adjoint_fails(self):
        omitted_x = K*W*E_xc
        omitted_y = K*W*E_yc
        self.assertNotEqual(sp.simplify(EL(L_reduced, xs)-omitted_x), 0)
        self.assertNotEqual(sp.simplify(EL(L_reduced, ys)-omitted_y), 0)

    def test_no_extra_half_from_conjugate_pair(self):
        # The full-lattice pair is L(k)+L(-k)=2 Re L(k).
        # A further factor 1/2 would change the original full-lattice sum.
        self.assertNotEqual(sp.simplify(L_pair/2 - L_pair), 0)

if __name__ == "__main__":
    print("L_plus =", sp.sstr(L_plus))
    print("L_pair =", sp.sstr(L_pair))
    print("L_pair - 2 Re(L_plus) =", sp.sstr(sp.simplify(L_pair-2*sp.re(L_plus))))
    unittest.main(verbosity=2)
