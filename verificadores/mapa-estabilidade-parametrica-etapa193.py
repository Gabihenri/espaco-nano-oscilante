#!/usr/bin/env python3
"""Etapa 193: seção do mapa paramétrico e condição assintótica futura."""
import math
import unittest

H0, T, KAPPA, A0 = 0.2, 1.0, 1.0, 1.0
TI, TF = -8.0, 8.0
MODES = (0.1, 0.3, 1.0)
HC_VALUES = (0.3, 0.4, 0.5, 1.0/3.0+0.2, 0.55, 0.6, 0.7)
DT = 2e-4


def z_of(t):
    return math.tanh(t/T)


def hubble(t, hc):
    return hc-H0*z_of(t)


def scale_factor(t, hc):
    return A0*math.exp(hc*t-H0*T*math.log(math.cosh(t/T)))


def phi_dot_sq(t):
    z=z_of(t)
    return 2*H0/(KAPPA*T)*(1-z*z)


def v_phiphi(t, hc):
    z=z_of(t)
    return (-6*H0*T*z*z+3*H0*T+3*hc*T*z-2*z*z+1)/(T*T)


def mass_sq(t, hc):
    z=z_of(t)
    h=hubble(t,hc)
    p2=phi_dot_sq(t)
    d_ratio=(1-z*z)/T*(2*H0/(KAPPA*T))*(
        (-2*z*h+H0*(1-z*z))/(h*h))
    return v_phiphi(t,hc)-KAPPA*(3*p2+d_ratio)


def future_mass_sq(hc):
    return 3*(hc-H0)/T-1/(T*T)


def future_roots(hc):
    hp=hc-H0
    m2=future_mass_sq(hc)
    disc=9*hp*hp-4*m2
    root=math.sqrt(disc) if disc >= 0 else 0.0
    return ((-3*hp+root)/2,(-3*hp-root)/2)


def integrate_mode(k,hc,dt=DT):
    n=round((TF-TI)/dt)
    h=(TF-TI)/n
    ai=scale_factor(TI,hc)
    y=(1.0+0.0j,complex(-hubble(TI,hc),-k/ai))
    peak=abs(y[0])

    def rhs(t,state):
        omega2=(k/scale_factor(t,hc))**2+mass_sq(t,hc)
        return state[1],-3*hubble(t,hc)*state[1]-omega2*state[0]

    def add(state,deriv,factor):
        return state[0]+factor*deriv[0],state[1]+factor*deriv[1]

    for i in range(n):
        t=TI+i*h
        k1=rhs(t,y)
        k2=rhs(t+h/2,add(y,k1,h/2))
        k3=rhs(t+h/2,add(y,k2,h/2))
        k4=rhs(t+h,add(y,k3,h))
        y=(y[0]+h*(k1[0]+2*k2[0]+2*k3[0]+k4[0])/6,
           y[1]+h*(k1[1]+2*k2[1]+2*k3[1]+k4[1])/6)
        peak=max(peak,abs(y[0]))
    return abs(y[0]),peak


class ParameterStabilityTests(unittest.TestCase):
    def test_analytic_future_boundary(self):
        self.assertLess(future_mass_sq(0.5),0)
        self.assertAlmostEqual(future_mass_sq(1/3+0.2),0.0,places=12)
        self.assertGreater(future_mass_sq(0.6),0)
        self.assertGreater(future_mass_sq(0.7),0)

    def test_future_roots_classification(self):
        unstable=future_roots(0.5)
        marginal=future_roots(1/3+0.2)
        stable=future_roots(0.6)
        self.assertGreater(unstable[0],0)
        self.assertAlmostEqual(marginal[0],0.0,places=10)
        self.assertLess(marginal[1],0)
        self.assertLess(stable[0],0)
        self.assertLess(stable[1],0)

    def test_past_endpoint_always_tachyonic(self):
        for hc in HC_VALUES:
            mminus=-3*(hc+H0)/T-1/(T*T)
            self.assertLess(mminus,0)
            self.assertAlmostEqual(mass_sq(-40,hc),mminus,delta=1e-10)

    def test_parameter_slice_reference_transfers(self):
        expected={
            0.3:{0.1:31.74346,0.3:9.430778,1.0:0.6570886},
            0.4:{0.1:0.8093099,0.3:0.3635008,1.0:0.06511158},
            0.5:{0.1:0.02475669,0.3:0.01583394,1.0:0.004949325},
            0.55:{0.1:0.004074715,0.3:0.003429454,1.0:0.00132832},
            0.6:{0.1:0.0004195082,0.3:0.0007492196,1.0:0.0003574932},
            0.7:{0.1:0.0001601712,0.3:0.00002794046,1.0:0.00002718629},
        }
        for hc,modes in expected.items():
            for k,target in modes.items():
                final,_=integrate_mode(k,hc)
                self.assertAlmostEqual(final,target,delta=max(2e-5,abs(target)*3e-4))

    def test_stable_future_sample_damped_for_selected_modes(self):
        for hc in (0.6,0.7):
            for k in MODES:
                final,peak=integrate_mode(k,hc)
                self.assertLess(final,1.0)
                self.assertLessEqual(peak,1.0001)

    def test_step_halving_convergence(self):
        for hc,k in ((0.3,0.1),(0.55,0.1),(0.6,0.3)):
            coarse=integrate_mode(k,hc,2e-4)[0]
            fine=integrate_mode(k,hc,1e-4)[0]
            self.assertLess(abs(coarse-fine)/max(abs(fine),1e-12),2e-6)


if __name__ == "__main__":
    print("Hc | future M_Q^2 | k: final / peak")
    for hc in HC_VALUES:
        print(f"{hc:.9f} | {future_mass_sq(hc):+.6f}",end=" | ")
        print("; ".join(f"{k:g}: {integrate_mode(k,hc)[0]:.7g}/{integrate_mode(k,hc)[1]:.7g}"
                        for k in MODES))
    unittest.main(verbosity=2)
