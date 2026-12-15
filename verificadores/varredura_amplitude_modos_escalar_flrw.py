#!/usr/bin/env python3
"""Parameter sweep for a canonical scalar with quadratic potential."""
import numpy as np
from scipy.integrate import solve_ivp
MPL = MASS = 1.0
T0, TF = 0.0, 30.0
RTOL, ATOL, MAX_STEP = 1e-9, 1e-11, 1e-2
CHI0_VALUES = (0.5, 1.0, 2.0, 3.0)
K_MODES = (0.0, 1.0, 3.0, 10.0)
SAMPLES = 3001

def hubble(chi, pi):
    h2 = (pi*pi + MASS*MASS*chi*chi)/(6.0*MPL*MPL)
    if h2 <= 0.0:
        raise ValueError("H^2 nao positivo.")
    return float(np.sqrt(h2))

def integrate_background(chi0):
    def rhs(_t, y):
        a, chi, pi = y
        H = hubble(chi, pi)
        return (a*H, pi, -3.0*H*pi-MASS*MASS*chi)
    sol = solve_ivp(rhs, (T0, TF), (1.0, chi0, 0.0),
                    rtol=RTOL, atol=ATOL, max_step=MAX_STEP, dense_output=True)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol

def quantities(t, bg):
    a, chi, pi = bg.sol(t)
    H = hubble(chi, pi)
    pi_dot = -3.0*H*pi-MASS*MASS*chi
    H_dot = -pi*pi/(2.0*MPL*MPL)
    derivative = 3.0*pi*pi + 2.0*pi*pi_dot/H - pi*pi*H_dot/(H*H)
    mq2 = MASS*MASS-derivative/(MPL*MPL)
    rho = 0.5*pi*pi+0.5*MASS*MASS*chi*chi
    residual = H*H-rho/(3.0*MPL*MPL)
    return float(a), H, float(mq2), float(residual)

def integrate_mode(k, bg):
    def rhs(t, y):
        Q, Qdot = y
        a, H, mq2, _ = quantities(t, bg)
        return (Qdot, -3.0*H*Qdot-(k*k/(a*a)+mq2)*Q)
    sol = solve_ivp(rhs, (T0, TF), (1.0, 0.0),
                    rtol=RTOL, atol=ATOL, max_step=MAX_STEP, dense_output=True)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol

def analyze(chi0):
    bg = integrate_background(chi0)
    grid = np.linspace(T0, TF, SAMPLES)
    values = [quantities(t, bg) for t in grid]
    mq = np.array([v[2] for v in values])
    residual = max(abs(v[3]) for v in values)
    if residual > 1e-10:
        raise AssertionError(f"Friedmann residual {residual:.3e}")
    modes = []
    for k in K_MODES:
        q = integrate_mode(k, bg).sol(grid)[0]
        modes.append((k, float(np.max(np.abs(q))), float(q[-1])))
    return (hubble(chi0, 0.0), float(mq.min()), float(grid[mq.argmin()]),
            float(mq.max()), float(grid[mq.argmax()]), residual, modes)

def main():
    print("M_Pl=m=1; t=[0,30]; Q(0)=1; Qdot(0)=0")
    for chi0 in CHI0_VALUES:
        H0, mn, tmn, mx, tmx, residual, modes = analyze(chi0)
        print(f"chi0={chi0:.1f}; H0={H0:.6f}; min MQ2={mn:.6f} at {tmn:.2f}; "
              f"max MQ2={mx:.6f} at {tmx:.2f}; Friedmann={residual:.3e}")
        for k, amplification, final in modes:
            print(f"  k={k:g}: max|Q|={amplification:.6f}; Q(30)={final:.6f}")
    print("LIMITES: varredura classica ilustrativa; sem espectro quantico, backreaction ou prova de estabilidade global.")

if __name__ == "__main__":
    main()
