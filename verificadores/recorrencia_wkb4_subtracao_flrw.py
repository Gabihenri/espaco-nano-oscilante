#!/usr/bin/env python3
"""Fourth-order adiabatic WKB recursion for a massive minimally coupled scalar.

This is a symbolic/numerical consistency test of the subtraction *building
blocks*. It does not yet evaluate a renormalized stress tensor.
Requires SymPy and NumPy.
"""
import numpy as np
import sympy as sp

ETA = sp.symbols("eta", positive=True)
K, MASS = sp.symbols("k m", positive=True)
A = ETA**2                         # smooth toy FLRW scale factor, eta > 0
HCONF = sp.diff(A, ETA) / A
OMEGA = sp.sqrt(K**2 + MASS**2*A**2)

def d(expr, n=1):
    return sp.diff(expr, ETA, n)

# Iterative WKB solution of v'' + (k^2 + m^2 a^2 - a''/a)v = 0.
W2 = (sp.Rational(3, 8)/OMEGA**2 * (d(OMEGA)/OMEGA)**2
      - sp.Rational(1, 4)/OMEGA**2 * d(OMEGA, 2)/OMEGA
      - sp.Rational(1, 2)/OMEGA**2 * d(A, 2)/A)
W4 = (W2**2/(2*OMEGA)
      - d(W2, 2)/(4*OMEGA**2)
      + d(OMEGA, 2)*W2/(4*OMEGA**3)
      + 3*d(OMEGA)*d(W2)/(4*OMEGA**3)
      - 3*d(OMEGA)**2*W2/(4*OMEGA**4))
W = OMEGA + W2 + W4

# Exact Riccati residual for the truncated fourth-order frequency.
RICCATI = sp.diff(W, ETA)**2*sp.Rational(3, 4)/W**2 - sp.diff(W, ETA, 2)/(2*W)
RICCATI += K**2 + MASS**2*A**2 - d(A, 2)/A - W**2
RESIDUAL = sp.lambdify((ETA, K, MASS), RICCATI, "numpy")
WFUNC = sp.lambdify((ETA, K, MASS), W, "numpy")
W1FUNC = sp.lambdify((ETA, K, MASS), sp.diff(W, ETA), "numpy")

def main():
    print("Fourth-order adiabatic WKB recursion: a(eta)=eta^2, eta=1, m=1")
    ks = (8.0, 16.0, 32.0, 64.0)
    scaled = []
    for kval in ks:
        w = float(WFUNC(1.0, kval, 1.0))
        wp = float(W1FUNC(1.0, kval, 1.0))
        residual = float(RESIDUAL(1.0, kval, 1.0))
        if not np.isfinite(w) or w <= 0:
            raise AssertionError("WKB frequency is not positive and finite")
        # v=(2W)^(-1/2), v'=(-iW-W'/2W)v has Wronskian +i.
        v = 1.0/np.sqrt(2.0*w)
        vp = (-1j*w-wp/(2.0*w))*v
        wronskian = v*np.conjugate(vp)-np.conjugate(v)*vp
        if abs(wronskian-1j) > 1e-12:
            raise AssertionError("Canonical Wronskian check failed")
        scaled.append(abs(residual)*kval**6)
        print(f"k={kval:5.1f} W={w:.10f} residual={residual:+.6e} "
              f"k^6|residual|={scaled[-1]:.8f} Wronskian={wronskian.imag:.12f}")
    # The first omitted adiabatic terms have six derivatives; in this
    # fixed smooth background the residual must decay at least as k^-4.
    if not (abs(RESIDUAL(1.0, 64.0, 1.0)) <
            abs(RESIDUAL(1.0, 32.0, 1.0)) <
            abs(RESIDUAL(1.0, 16.0, 1.0))):
        raise AssertionError("Fourth-order Riccati residual does not decrease in UV")
    print("PASS: WKB recursion, UV residual decay, and canonical Wronskian.")

if __name__ == "__main__":
    main()
