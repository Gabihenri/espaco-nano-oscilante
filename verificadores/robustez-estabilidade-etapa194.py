#!/usr/bin/env python3
"""Etapa 194: varredura bidimensional e sensibilidade a estados gaussianos iniciais."""
import cmath
import math
import unittest

H0_VALUES = (0.1, 0.2)
DELTA_VALUES = (0.30, 1.0/3.0, 0.35, 0.40)
MODES = (0.1, 0.3, 1.0)
DT = 5e-4
TI, TF = -8.0, 8.0


def hubble(x, h0, hc):
    return hc-h0*math.tanh(x)


def scale_factor(x, h0, hc):
    return math.exp(hc*x-h0*math.log(math.cosh(x)))


def mass_sq(x, h0, hc):
    z=math.tanh(x)
    h=hubble(x,h0,hc)
    phidot2=2*h0*(1-z*z)
    derivative_ratio=(1-z*z)*2*h0*((-2*z*h+h0*(1-z*z))/(h*h))
    vpp=-6*h0*z*z+3*h0+3*hc*z-2*z*z+1
    return vpp-(3*phidot2+derivative_ratio)


def future_mass_sq(delta):
    return 3*delta-1


def past_mass_sq(h0,hc):
    return -3*(hc+h0)-1


def integrate(q,h0,hc,dt=DT,r=0.0,theta=0.0):
    n=round((TF-TI)/dt)
    dx=(TF-TI)/n
    ai=scale_factor(TI,h0,hc)
    hi=hubble(TI,h0,hc)
    omega=q/ai
    alpha=math.cosh(r)
    beta=cmath.exp(1j*theta)*math.sinh(r)
    y=(alpha+beta,
       -(hi+1j*omega)*alpha-(hi-1j*omega)*beta)
    initial=abs(y[0])
    peak=initial

    def rhs(x,state):
        omega2=(q/scale_factor(x,h0,hc))**2+mass_sq(x,h0,hc)
        return state[1],-3*hubble(x,h0,hc)*state[1]-omega2*state[0]

    def add(state,k,factor):
        return state[0]+factor*k[0],state[1]+factor*k[1]

    for i in range(n):
        x=TI+i*dx
        k1=rhs(x,y)
        k2=rhs(x+dx/2,add(y,k1,dx/2))
        k3=rhs(x+dx/2,add(y,k2,dx/2))
        k4=rhs(x+dx,add(y,k3,dx))
        y=(y[0]+dx*(k1[0]+2*k2[0]+2*k3[0]+k4[0])/6,
           y[1]+dx*(k1[1]+2*k2[1]+2*k3[1]+k4[1])/6)
        peak=max(peak,abs(y[0]))
    return abs(y[0])/initial,peak/initial


class Etapa194Tests(unittest.TestCase):
    def test_two_dimensional_boundary(self):
        for h0 in H0_VALUES:
            self.assertLess(future_mass_sq(0.30),0)
            self.assertAlmostEqual(future_mass_sq(1/3),0.0,places=14)
            self.assertGreater(future_mass_sq(0.35),0)
            self.assertGreater(future_mass_sq(0.40),0)

    def test_past_endpoint_always_unstable(self):
        for h0 in H0_VALUES:
            for delta in DELTA_VALUES:
                hc=h0+delta
                self.assertLess(past_mass_sq(h0,hc),0)

    def test_parameter_map_reference_values(self):
        expected={
            (0.1,0.30):(0.3591831,26.57088),
            (0.1,1/3):(0.1048234,16.15158),
            (0.1,0.35):(0.05413882,12.26302),
            (0.1,0.40):(0.006873832,6.041522),
            (0.2,0.30):(0.02475669,2.534469),
            (0.2,1/3):(0.007563915,1.654821),
            (0.2,0.35):(0.004074715,1.347377),
            (0.2,0.40):(0.0004195082,1.0),
        }
        for (h0,delta),(f,p) in expected.items():
            got=integrate(0.1,h0,h0+delta)
            self.assertAlmostEqual(got[0],f,delta=max(2e-7,abs(f)*2e-5))
            self.assertAlmostEqual(got[1],p,delta=max(2e-5,abs(p)*2e-5))

    def test_squeezed_initial_state_sensitivity(self):
        # h0=0.2, delta=0.35, q=0.1: phase changes the transient peak.
        wkb=integrate(0.1,0.2,0.55)
        squeezed0=integrate(0.1,0.2,0.55,r=0.5,theta=0.0)
        squeezed90=integrate(0.1,0.2,0.55,r=0.5,theta=math.pi/2)
        self.assertAlmostEqual(wkb[1],1.347377,delta=2e-5)
        self.assertAlmostEqual(squeezed0[1],1.05166,delta=2e-4)
        self.assertAlmostEqual(squeezed90[1],1.78652,delta=2e-4)
        self.assertGreater(squeezed90[1],squeezed0[1])

    def test_squeezed_state_canonical_normalization(self):
        for theta in (0.0,math.pi/2):
            alpha=math.cosh(0.5)
            beta=cmath.exp(1j*theta)*math.sinh(0.5)
            self.assertAlmostEqual(abs(alpha)**2-abs(beta)**2,1.0,places=14)

    def test_step_halving(self):
        cases=((0.2,0.6,0.1,0.0,0.0),
               (0.2,0.55,0.1,0.5,math.pi/2),
               (0.1,0.5,0.1,0.0,0.0))
        for h0,hc,q,r,theta in cases:
            coarse=integrate(q,h0,hc,5e-4,r,theta)
            fine=integrate(q,h0,hc,2.5e-4,r,theta)
            for a,b in zip(coarse,fine):
                self.assertLess(abs(a-b)/max(abs(b),1e-12),1e-6)


if __name__ == "__main__":
    print("h0 | delta | future M2 | final ratio | peak ratio")
    for h0 in H0_VALUES:
        for delta in DELTA_VALUES:
            final,peak=integrate(0.1,h0,h0+delta)
            print(f"{h0:.3f} | {delta:.6f} | {future_mass_sq(delta):+.6f} | "
                  f"{final:.8g} | {peak:.8g}")
    print("Initial-state sensitivity at h0=0.2, delta=0.35:")
    for q in MODES:
        values=[integrate(q,0.2,0.55,r=r,theta=theta)
                for r,theta in ((0.0,0.0),(0.5,0.0),(0.5,math.pi/2))]
        print(f"q={q:g}: "+", ".join(f"final={v[0]:.7g}, peak={v[1]:.7g}"
                                    for v in values))
    unittest.main(verbosity=2)
