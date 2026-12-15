#!/usr/bin/env python3
"""UV admissibility diagnostics for Bogoliubov excitations in FLRW.

The code tests (i) the large-k WKB frequency expansion through the terms
needed at fourth adiabatic order and (ii) the UV convergence of the
occupation contribution integral int dk k^3 |beta_k|^2 in 3+1 dimensions.

It does NOT compute a renormalized stress tensor, prove the Hadamard
property of a finite-order WKB state, or establish backreaction control.
Requires NumPy and SciPy.
"""
import numpy as np
from scipy.integrate import quad

BETA0 = 0.2
K_CUTOFF = 3.0
CUTS = (10.0, 30.0, 100.0, 300.0, 1000.0)
K_TEST = (20.0, 40.0, 80.0)
TOL = 2e-3


def wkb4_frequency(k, U, U1, U2, U3, U4):
    """Return W, W', W'' for W=k+U/(2k)-(U^2+U'')/(8k^3)."""
    if k <= 0.0:
        raise ValueError("k must be positive")
    A = U / 2.0
    B = -(U*U + U2) / 8.0
    A1 = U1 / 2.0
    B1 = -(2.0*U*U1 + U3) / 8.0
    B2 = -(2.0*U1*U1 + 2.0*U*U2 + U4) / 8.0
    W = k + A/k + B/(k**3)
    W1 = A1/k + B1/(k**3)
    W2 = U2/(2.0*k) + B2/(k**3)
    return W, W1, W2


def wkb_riccati_residual(k, U, U1, U2, U3, U4):
    """Residual of W^2= k^2+U-W''/(2W)+3(W'/W)^2/4."""
    W, W1, W2 = wkb4_frequency(k, U, U1, U2, U3, U4)
    return W*W - (k*k + U - 0.5*W2/W + 0.75*(W1/W)**2)


def beta_gaussian(k):
    return BETA0*np.exp(-((k/K_CUTOFF)**2))


def beta_power(k, power):
    return BETA0*(1.0+k/K_CUTOFF)**(-power)


def beta_constant(_k):
    return BETA0


def excitation_integral(beta, upper):
    """Dimensionless UV occupation integral up to upper momentum."""
    value, error = quad(lambda k: k**3*abs(beta(k))**2, 0.0, upper,
                        epsabs=1e-10, epsrel=1e-10, limit=500)
    if not np.isfinite(value) or not np.isfinite(error):
        raise AssertionError("Non-finite excitation integral")
    return value


def main():
    print("UV/Hadamard diagnostics in 3+1 dimensions")
    print("WKB4: W=k+U/(2k)-(U^2+U'')/(8k^3)")
    U, U1, U2, U3, U4 = 2.3, 0.7, -0.4, 0.2, 1.1
    scaled = []
    for k in K_TEST:
        residual = wkb_riccati_residual(k, U, U1, U2, U3, U4)
        W, W1, _W2 = wkb4_frequency(k, U, U1, U2, U3, U4)
        if W <= 0.0:
            raise AssertionError("WKB frequency must be positive in UV test")
        # WKB initial data have exact unit Wronskian for real positive W.
        v = 1.0/np.sqrt(2.0*W)
        vp = (-1j*W-W1/(2.0*W))*v
        wronskian = v*np.conjugate(vp)-np.conjugate(v)*vp
        if abs(wronskian-1j) > 1e-12:
            raise AssertionError("WKB initial data failed canonical normalization")
        scaled.append(residual*k**4)
        print(f"  k={k:6.1f}: residual={residual:+.6e}; "
              f"k^4 residual={residual*k**4:+.8f}; Wronskian={wronskian.imag:.12f}")
    if abs(scaled[-1]-scaled[-2])/max(1.0,abs(scaled[-1])) > TOL:
        raise AssertionError("WKB4 residual does not show expected UV scaling")

    gaussian_exact = BETA0**2*K_CUTOFF**4/8.0
    power3_exact = BETA0**2*K_CUTOFF**4/20.0
    print("\nOccupation contribution I(K)=int_0^K dk k^3 |beta_k|^2")
    print(f"  Gaussian beta: exact I(infinity)={gaussian_exact:.10f}")
    print(f"  Power beta p=3: exact I(infinity)={power3_exact:.10f}")
    previous_g = previous_p = None
    for upper in CUTS:
        g = excitation_integral(beta_gaussian, upper)
        p = excitation_integral(lambda k: beta_power(k, 3.0), upper)
        c = excitation_integral(beta_constant, upper)
        if previous_g is not None and g + 1e-8 < previous_g:
            raise AssertionError("Gaussian integral must be monotone in cutoff")
        if previous_p is not None and p + 1e-10 < previous_p:
            raise AssertionError("Power-law integral must be monotone in cutoff")
        previous_g, previous_p = g, p
        print(f"  K={upper:7.1f}: Gaussian={g:.10f}; "
              f"power p=3={p:.10f}; constant beta={c:.6e}")

    if abs(previous_g-gaussian_exact) > 1e-7:
        raise AssertionError("Gaussian UV integral failed analytic check")
    if abs(previous_p-power3_exact) > 2e-5:
        raise AssertionError("Power-law UV integral failed analytic check")
    constant_growth = excitation_integral(beta_constant, CUTS[-1])
    if abs(constant_growth-BETA0**2*CUTS[-1]**4/4.0) > 1e-5:
        raise AssertionError("Constant-beta quartic divergence check failed")

    print("\nPASS: WKB4 UV residual, canonical normalization, and UV integrals verified.")
    print("Interpretation: beta~k^-p gives finite occupation energy only for p>2;")
    print("rapid decay is required for Hadamard regularity relative to a Hadamard reference.")
    print("No renormalized stress tensor or Hadamard proof is claimed.")


if __name__ == "__main__":
    main()
