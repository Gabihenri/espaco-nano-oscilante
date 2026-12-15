#!/usr/bin/env python3
"""Etapa 195: derivada cúbica do potencial e diagnóstico local de interação."""
import math
import unittest

HC, H0, T, KAPPA, A0 = 0.3, 0.2, 1.0, 1.0, 1.0
C = math.sqrt(2.0*H0*T/KAPPA)
Q_REF = 0.01*C
SAMPLE_TIMES = (-2.0, -1.0, 0.0, 1.0, 2.0, 5.0)


def background(t):
    z=math.tanh(t/T)
    sech=1.0/math.cosh(t/T)
    h=HC-H0*z
    a=A0*math.exp(HC*t-H0*T*math.log(math.cosh(t/T)))
    return z,sech,h,a


def potential(phi):
    u=phi/C
    return (3.0*(HC-H0*math.sin(u))**2
            -(H0/T)*math.cos(u)**2)/KAPPA


def v_second_from_time(t):
    z,_,_,_=background(t)
    return (-6*H0*T*z*z+3*H0*T+3*HC*T*z-2*z*z+1)/(KAPPA*C*C*T*T)


def v_third(t):
    z,sech,_,_=background(t)
    return sech/(KAPPA*C*T*T)*(3*HC*T-(12*H0*T+4)*z)


def mass_squared(t):
    z,_,h,_=background(t)
    phidot2=2*H0/(KAPPA*T)*(1-z*z)
    d_ratio=(1-z*z)/T*(2*H0/(KAPPA*T))*(
        (-2*z*h+H0*(1-z*z))/(h*h))
    return v_second_from_time(t)-KAPPA*(3*phidot2+d_ratio)


def epsilon3(t,qref=Q_REF):
    _,_,h,_=background(t)
    denominator=max(abs(mass_squared(t)),h*h)
    return abs(v_third(t)*qref)/denominator


class CubicPotentialTests(unittest.TestCase):
    def test_cubic_derivative_matches_finite_difference(self):
        for t in SAMPLE_TIMES:
            z,_,_,_=background(t)
            phi=C*math.asin(z)
            step=1e-5*C
            numerical=(v_second_from_time(t+0.0) if False else
                       (potential(phi+2*step)-2*potential(phi+step)
                        +2*potential(phi-step)-potential(phi-2*step))
                       /(2*step**3))
            self.assertAlmostEqual(v_third(t),numerical,delta=2e-6)

    def test_reference_values(self):
        expected={
            -2.0:(-2.43853332,2.97121657,0.00770612),
            -1.0:(-2.08016099,5.91661624,0.01798898),
            0.0:(-0.48888889,1.42302495,0.01840909),
            1.0:(1.01106329,-4.07222144,0.02547317),
            2.0:(-0.11752067,-2.21473016,0.11918910),
            5.0:(-0.69826654,-0.11717222,0.00106129),
        }
        for t,(m2,dimensionless_v3,e3) in expected.items():
            self.assertAlmostEqual(mass_squared(t),m2,delta=2e-7)
            self.assertAlmostEqual(v_third(t)*C,dimensionless_v3,delta=2e-7)
            self.assertAlmostEqual(epsilon3(t),e3,delta=2e-7)

    def test_cubic_coupling_vanishes_asymptotically(self):
        self.assertLess(abs(v_third(-30.0)),1e-10)
        self.assertLess(abs(v_third(30.0)),1e-10)

    def test_diagnostic_scales_linearly_with_reference_amplitude(self):
        for t in SAMPLE_TIMES:
            self.assertAlmostEqual(epsilon3(t,2*Q_REF),
                                   2*epsilon3(t,Q_REF),places=13)

    def test_scale_factor_and_hubble_positive(self):
        for t in SAMPLE_TIMES:
            _,_,h,a=background(t)
            self.assertGreater(h,0)
            self.assertGreater(a,0)


if __name__ == "__main__":
    print("t/T | M_Q^2 | C V''' | epsilon_3")
    for t in SAMPLE_TIMES:
        print(f"{t:5.1f} | {mass_squared(t):+.8f} | "
              f"{C*v_third(t):+.8f} | {epsilon3(t):.8f}")
    unittest.main(verbosity=2)
