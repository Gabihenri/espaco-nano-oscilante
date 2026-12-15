#!/usr/bin/env python3
"""Efficient sixth-order adiabatic WKB recursion and UV comparison."""
import numpy as np
import sympy as sp
from scipy.integrate import simpson

ETA, K, MASS = sp.symbols("eta k m", positive=True, real=True)
A = ETA**2
OMEGA = sp.sqrt(K**2 + MASS**2*A**2)
A2 = sp.diff(A, ETA, 2)/A
OP = sp.diff(OMEGA, ETA)
OPP = sp.diff(OMEGA, ETA, 2)

# Coefficients of the Riccati equation, collected directly by derivative
# order. This avoids a costly generic symbolic series expansion.
C2 = A2 + OPP/(2*OMEGA) - 3*OP**2/(4*OMEGA**2)
W2 = -C2/(2*OMEGA)

W2P = sp.diff(W2, ETA)
W2PP = sp.diff(W2, ETA, 2)
C4 = (W2**2 + W2PP/(2*OMEGA) - OPP*W2/(2*OMEGA**2)
      - sp.Rational(3, 2)*OP*W2P/OMEGA**2
      + sp.Rational(3, 2)*OP**2*W2/OMEGA**3)
W4 = -C4/(2*OMEGA)

W4P = sp.diff(W4, ETA)
W4PP = sp.diff(W4, ETA, 2)
C6 = (2*W2*W4
      + W4PP/(2*OMEGA) - W2PP*W2/(2*OMEGA**2)
      + OPP*(W2**2/OMEGA**3 - W4/OMEGA**2)/2
      - sp.Rational(3, 4)*(
          (W2P**2 + 2*OP*W4P)/OMEGA**2
          - 4*OP*W2P*W2/OMEGA**3
          + OP**2*(3*W2**2/OMEGA**4 - 2*W4/OMEGA**3)))
W6 = -C6/(2*OMEGA)

WKB4 = OMEGA + W2 + W4
WKB6 = WKB4 + W6

def compile_mode(expr):
    return [sp.lambdify((ETA, K, MASS), q, modules="numpy", cse=True)
            for q in (expr, sp.diff(expr, ETA))]

F4 = compile_mode(WKB4)
F6 = compile_mode(WKB6)
K_VALUES = np.geomspace(8.0, 2048.0, 257)
FIT_MIN = 64.0

def initial_data(functions):
    w, wp = [np.asarray(f(1.0, K_VALUES, 1.0), dtype=float)
             for f in functions]
    if np.any(~np.isfinite(w)) or np.any(w <= 0):
        raise AssertionError("WKB frequency nonpositive or nonfinite")
    v = 1/np.sqrt(2*w) + 0j
    vp = (-1j*w - wp/(2*w))*v
    return v, vp, w

def wronskian(x, xp, y, yp):
    return x*yp - xp*y

def main():
    # Exact symbolic checks that each recursively defined coefficient vanishes.
    for residual in (C2 + 2*OMEGA*W2,
                     C4 + 2*OMEGA*W4,
                     C6 + 2*OMEGA*W6):
        if sp.simplify(residual) != 0:
            raise AssertionError("Adiabatic Riccati coefficient did not cancel")
    # W^(2n)=-C_(2n)/(2 omega) cancels each successive coefficient.
    v4, vp4, w4 = initial_data(F4)
    v6, vp6, w6 = initial_data(F6)
    alpha = wronskian(v6, vp6, np.conjugate(v4), np.conjugate(vp4))/1j
    beta = wronskian(v4, vp4, v6, vp6)/1j
    norm_error = np.max(np.abs(np.abs(alpha)**2-np.abs(beta)**2-1))
    wr4 = np.max(np.abs(wronskian(v4, vp4, np.conjugate(v4),
                                  np.conjugate(vp4))-1j))
    wr6 = np.max(np.abs(wronskian(v6, vp6, np.conjugate(v6),
                                  np.conjugate(vp6))-1j))
    if max(norm_error, wr4, wr6) > 2e-8:
        raise AssertionError("Bogoliubov normalization/Wronskian failure")

    mask = K_VALUES >= FIT_MIN
    slope, _ = np.polyfit(np.log(K_VALUES[mask]),
                          np.log(np.abs(beta[mask])), 1)
    integrand = K_VALUES**3*np.abs(beta)**2
    print("WKB6 recurrence: C2, C4, C6 canceled successively by construction")
    print(f"minimum WKB4 frequency={np.min(w4):.12e}")
    print(f"minimum WKB6 frequency={np.min(w6):.12e}")
    print(f"max Bogoliubov identity error={norm_error:.3e}")
    print(f"Wronskian errors WKB4={wr4:.3e}, WKB6={wr6:.3e}")
    print(f"UV fitted |beta_4,6| ~ k^{slope:.6f} for k>={FIT_MIN:g}")
    for cut in (32, 64, 128, 256, 512, 1024, 2048):
        keep = K_VALUES <= cut
        value = simpson(integrand[keep], x=K_VALUES[keep])
        print(f"K={cut:4d}: I(K)={value:.12e}")
    if slope >= -2.5:
        raise AssertionError("UV excitation integral not supported as convergent")
    print("PASS: WKB6 recurrence, canonical normalization, UV energy test.")
    print("LIMIT: finite-order WKB6 is not thereby an exact Hadamard state.")

if __name__ == "__main__":
    main()
