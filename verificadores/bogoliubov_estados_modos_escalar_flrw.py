#!/usr/bin/env python3
"""Bogoliubov-state dependence for canonical scalar modes in quadratic FLRW.

Units M_Pl=m=1, v=aQ, conformal time d tau=dt/a.
This is a finite-time, first-order-WKB reference-state experiment, not a
claim that the chosen state is the unique physical vacuum.
Requires NumPy and SciPy.
"""
import numpy as np
from scipy.integrate import solve_ivp

CHI0_VALUES = (0.5, 1.0, 2.0, 3.0)
K_MODES = (3.0, 10.0)
BETA_AMPLITUDES = (0.1, 0.5)
PHASES = (0.0, np.pi/2.0, np.pi)
ADIABATIC_CUT = 0.1
T_FINAL = 1.0
RTOL, ATOL, MAX_STEP = 1e-11, 1e-13, 0.002
WRONSKIAN_TOL = 1e-8


def initial_frequency_data(chi0, k):
    h0 = chi0 / np.sqrt(6.0)
    omega2 = k*k + 1.0 - chi0*chi0/3.0
    omega2_prime = 2.0*h0 - 2.0*np.sqrt(6.0)*chi0 - 4.0*h0**3
    if omega2 <= 0.0:
        return omega2, None, None
    omega = np.sqrt(omega2)
    omega_prime = omega2_prime/(2.0*omega)
    adiabaticity = abs(omega_prime)/(omega*omega)
    return omega2, omega_prime, adiabaticity


def wronskian_imag(v, p):
    # W = v p* - v* p = i for the adopted canonical convention.
    return float(np.imag(v*np.conjugate(p)-np.conjugate(v)*p))


def evolve_reference_mode(chi0, k):
    omega2, omega_prime, adiabaticity = initial_frequency_data(chi0, k)
    if omega2 <= 0.0 or adiabaticity is None or adiabaticity >= ADIABATIC_CUT:
        raise ValueError(f"Mode chi0={chi0}, k={k} is not initially adiabatic")
    omega = np.sqrt(omega2)
    v0 = 1.0/np.sqrt(2.0*omega)
    p0 = (-1j*omega-omega_prime/(2.0*omega))*v0
    y0 = [1.0, chi0, 0.0, v0.real, v0.imag, p0.real, p0.imag]

    def rhs(_t, y):
        a, chi, pi, vr, vi, pr, pim = y
        H = np.sqrt((pi*pi+chi*chi)/6.0)
        pi_dot = -3.0*H*pi-chi
        H_dot = -pi*pi/2.0
        derivative = 3.0*pi*pi+2.0*pi*pi_dot/H-pi*pi*H_dot/(H*H)
        mq2 = 1.0-derivative
        omega2_conf = k*k+a*a*(mq2-2.0*H*H-H_dot)
        return (a*H, pi, pi_dot, pr/a, pim/a,
                -omega2_conf*vr/a, -omega2_conf*vi/a)

    sol = solve_ivp(rhs, (0.0, T_FINAL), y0, method="DOP853",
                    rtol=RTOL, atol=ATOL, max_step=MAX_STEP)
    if not sol.success:
        raise RuntimeError(sol.message)
    v0c = complex(y0[3], y0[4])
    p0c = complex(y0[5], y0[6])
    vf = complex(sol.y[3, -1], sol.y[4, -1])
    pf = complex(sol.y[5, -1], sol.y[6, -1])
    for label, v, p in (("initial", v0c, p0c), ("final", vf, pf)):
        error = abs(wronskian_imag(v, p)-1.0)
        if error > WRONSKIAN_TOL:
            raise AssertionError(
                f"Reference Wronskian {label} drift: chi0={chi0}, k={k}, "
                f"error={error:.3e}"
            )
    return v0c, p0c, vf, pf


def main():
    print("Bogoliubov test: M_Pl=m=1, v=aQ, t=[0,1]")
    print("Reference state: first-order WKB where Omega^2>0 and adiabaticity<0.1")
    checked = 0
    for chi0 in CHI0_VALUES:
        for k in K_MODES:
            _o2, _op, ad = initial_frequency_data(chi0, k)
            if ad is None or ad >= ADIABATIC_CUT:
                print(f"\\nchi0={chi0:g}, k={k:g}: skipped (not initially adiabatic)")
                continue
            v0, p0, vf, pf = evolve_reference_mode(chi0, k)
            base_initial_power = abs(v0)**2
            base_final_power = abs(vf)**2
            print(f"\nchi0={chi0:g}, k={k:g}, adiabaticity={ad:.8f}")
            for beta_abs in BETA_AMPLITUDES:
                alpha = np.sqrt(1.0+beta_abs*beta_abs)
                for phase in PHASES:
                    beta = beta_abs*np.exp(1j*phase)
                    # v_tilde=alpha*v+beta*v*, p_tilde=alpha*p+beta*p*.
                    vt0 = alpha*v0+beta*np.conjugate(v0)
                    pt0 = alpha*p0+beta*np.conjugate(p0)
                    vtf = alpha*vf+beta*np.conjugate(vf)
                    ptf = alpha*pf+beta*np.conjugate(pf)
                    identity_error = abs(alpha*alpha-abs(beta)**2-1.0)
                    w0_error = abs(wronskian_imag(vt0, pt0)-1.0)
                    wf_error = abs(wronskian_imag(vtf, ptf)-1.0)
                    if max(identity_error, w0_error, wf_error) > WRONSKIAN_TOL:
                        raise AssertionError("Bogoliubov normalization/Wronskian failure")
                    initial_ratio = abs(vt0)**2/base_initial_power
                    final_ratio = abs(vtf)**2/base_final_power
                    print(f"  |beta|={beta_abs:.1f}, phase/pi={phase/np.pi:.1f}: "
                          f"P0 ratio={initial_ratio:.8f}, "
                          f"P(t=1) ratio={final_ratio:.8f}, "
                          f"Wronskian error={max(w0_error,wf_error):.2e}")
                    checked += 1
    print(f"\nPASS: {checked} Bogoliubov transforms preserve canonical normalization.")
    print("Power ratios are state-dependent; beta is not inferred from dynamics here.")


if __name__ == "__main__":
    main()
