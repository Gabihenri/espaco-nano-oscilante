#!/usr/bin/env python3
"""Canonical quantization checks for scalar modes in a quadratic FLRW model.

Units: M_Pl=m=1. Uses v=a Q and conformal time d tau=dt/a.
Only modes satisfying the declared initial adiabaticity cut are initialized
with a first-order WKB state at t=0. This is not automatically a
Bunch-Davies prescription.
Requires NumPy and SciPy.
"""
import numpy as np
from scipy.integrate import solve_ivp

CHI0_VALUES = (0.5, 1.0, 2.0, 3.0)
K_MODES = (0.0, 1.0, 3.0, 10.0)
ADIABATIC_CUT = 0.1
T_FINAL = 1.0
RTOL = 1e-11
ATOL = 1e-13
MAX_STEP = 0.002
WRONSKIAN_TOL = 1e-8


def initial_frequency_data(chi0, k):
    """Return Omega^2, Omega-prime, and adiabaticity at t=0."""
    h0 = chi0 / np.sqrt(6.0)
    omega2 = k*k + 1.0 - chi0*chi0/3.0
    # At a=1, pi=0: d(Omega^2)/d tau = d(Omega^2)/dt.
    omega2_dot = 2.0*h0 - 2.0*np.sqrt(6.0)*chi0 - 4.0*h0**3
    if omega2 <= 0.0:
        return omega2, None, None
    omega = np.sqrt(omega2)
    omega_prime = omega2_dot/(2.0*omega)
    adiabaticity = abs(omega_prime)/(omega*omega)
    return omega2, omega_prime, adiabaticity


def integrate_eligible_modes(chi0, modes):
    """Integrate background and canonical complex modes to t=1."""
    initial = []
    for k in modes:
        omega2, omega_prime, adiabaticity = initial_frequency_data(chi0, k)
        if omega2 <= 0.0 or adiabaticity is None or adiabaticity >= ADIABATIC_CUT:
            raise ValueError("Mode does not satisfy the initial adiabatic cut")
        omega = np.sqrt(omega2)
        v0 = 1.0/np.sqrt(2.0*omega)
        p0 = (-1j*omega - omega_prime/(2.0*omega))*v0
        initial.extend((v0, p0))

    # State layout: a, chi, pi, then Re(v), Im(v), Re(p), Im(p) per mode.
    y0 = [1.0, chi0, 0.0]
    for v0, p0 in zip(initial[::2], initial[1::2]):
        y0.extend((v0.real, v0.imag, p0.real, p0.imag))

    def rhs(_t, y):
        a, chi, pi = y[:3]
        H = np.sqrt((pi*pi + chi*chi)/6.0)
        pi_dot = -3.0*H*pi-chi
        H_dot = -pi*pi/2.0
        derivative = 3.0*pi*pi + 2.0*pi*pi_dot/H - pi*pi*H_dot/(H*H)
        mq2 = 1.0-derivative
        omega2_base = a*a*(mq2-2.0*H*H-H_dot)
        out = [a*H, pi, pi_dot]
        for j, k in enumerate(modes):
            ix = 3+4*j
            vr, vi, pr, pim = y[ix:ix+4]
            omega2 = k*k+omega2_base
            # p=v' and prime=d/dtau; d/dt=(1/a)d/dtau.
            out.extend((pr/a, pim/a, -omega2*vr/a, -omega2*vi/a))
        return out

    solution = solve_ivp(
        rhs, (0.0, T_FINAL), y0, method="DOP853",
        rtol=RTOL, atol=ATOL, max_step=MAX_STEP
    )
    if not solution.success:
        raise RuntimeError(solution.message)

    results = []
    for j, k in enumerate(modes):
        ix = 3+4*j
        vr, vi, pr, pim = solution.y[ix:ix+4, -1]
        # W = v p* - v* p = 2 i (Im(v) Re(p) - Re(v) Im(p)).
        wronskian_imag = 2.0*(vi*pr-vr*pim)
        error = abs(wronskian_imag-1.0)
        if error > WRONSKIAN_TOL:
            raise AssertionError(
                f"Wronskian drift for chi0={chi0}, k={k}: {error:.3e}"
            )
        results.append((k, wronskian_imag, error))
    return results


def main():
    print("Canonical scalar modes: M_Pl=m=1; v=aQ; t in [0,1]")
    print(f"First-order WKB initial data only if Omega^2>0 and "
          f"|Omega'|/Omega^2<{ADIABATIC_CUT:g}")
    eligible = {}
    for chi0 in CHI0_VALUES:
        accepted = []
        print(f"\nchi0={chi0:g}")
        for k in K_MODES:
            omega2, _omega_prime, adiabaticity = initial_frequency_data(chi0, k)
            label = "not admissible at t=0"
            if omega2 > 0.0:
                label = f"adiabaticity={adiabaticity:.8f}"
                if adiabaticity < ADIABATIC_CUT:
                    accepted.append(k)
                    label += " [WKB initialized]"
            print(f"  k={k:g}: Omega0^2={omega2:.8f}; {label}")
        eligible[chi0] = accepted

    total = 0
    for chi0, modes in eligible.items():
        if not modes:
            continue
        for k, w_imag, error in integrate_eligible_modes(chi0, modes):
            total += 1
            print(f"  Wronskian chi0={chi0:g}, k={k:g}: "
                  f"Im(W)={w_imag:.12f}; |Im(W)-1|={error:.3e}")

    print(f"\nPASS: canonical normalization preserved for {total} "
          "adiabatically initialized modes over the finite check interval.")
    print("A finite-time WKB state is not by itself a preferred vacuum or "
          "a Bunch-Davies prescription.")


if __name__ == "__main__":
    main()
