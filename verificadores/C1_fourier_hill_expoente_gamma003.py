#!/usr/bin/env python3
"""Independent Fourier-Hill characteristic-exponent check for the narrow C1 band."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals
from scipy.optimize import brentq

GAMMA=0.03
CASES=(
    (0.7120757568125,0.6381155),
    (0.7120758056375,0.63812485),
    (0.7120758544625,0.6381345),
)
TRUNCATIONS=(6,8,10,12,16,20)
SIGMA_BRACKET=(0.09,0.098)
RTOL=2.3e-13
ATOL=2.3e-14
SIGMA_TOL=2.0e-9
IMAG_TOL=1.0e-8
DET_TOL=2.0e-10


def damped_monodromy(eps,omega):
    period=2*np.pi/omega
    def lifted(t,v):
        M=v.reshape(2,2)
        A=np.array([[0.0,1.0],[-(1+eps*np.cos(omega*t)),-2*GAMMA]])
        return (A@M).reshape(4)
    sol=solve_ivp(lifted,(0.0,period),np.eye(2).reshape(4),
                  method="DOP853",rtol=RTOL,atol=ATOL,max_step=period/3000)
    if not sol.success:
        raise RuntimeError(sol.message)
    M=sol.y[:,-1].reshape(2,2)
    det_error=abs(float(np.linalg.det(M))-np.exp(-2*GAMMA*period))
    if det_error>DET_TOL:
        raise AssertionError(f"Liouville determinant error {det_error:.3e}")
    multipliers=np.linalg.eigvals(M)
    rho=float(np.max(np.abs(multipliers)))
    mu=float(np.log(rho)/period)
    # The dominant multiplier is negative: this is the antiperiodic Mathieu sector.
    dominant=multipliers[int(np.argmax(np.abs(multipliers)))]
    if dominant.real>=0 or abs(dominant.imag)>1e-7:
        raise AssertionError(f"expected a real negative dominant multiplier, got {dominant}")
    sigma=float(2*(mu+GAMMA)/omega)
    return sigma,mu,det_error


def hill_eigenvalue(a,Q,sigma,N):
    n=np.arange(-N,N+1)
    # Antiperiodic Floquet sector: nu = 1 - i*sigma, so
    # exp(i*nu*pi) = -exp(sigma*pi).
    nu=1.0-1j*sigma
    H=np.diag((nu+2*n)**2).astype(complex)
    for j in range(2*N):
        H[j,j+1]=Q
        H[j+1,j]=Q
    values=eigvals(H)
    return values[int(np.argmin(np.abs(values-a)))]


def main():
    for eps,omega in CASES:
        a=4*(1-GAMMA**2)/(omega**2)
        Q=-2*eps/(omega**2)
        sigma_direct,mu_direct,det_error=damped_monodromy(eps,omega)
        roots=[]
        max_imag=0.0
        for N in TRUNCATIONS:
            def residual(s):
                return float(hill_eigenvalue(a,Q,s,N).real-a)
            root=brentq(residual,*SIGMA_BRACKET,xtol=5e-15,rtol=1e-14)
            value=hill_eigenvalue(a,Q,root,N)
            roots.append(root)
            max_imag=max(max_imag,abs(float(value.imag)))
            print(
                f"HILL eps={eps:.13f}; omega={omega:.10f}; N={N}; "
                f"sigma={root:.15f}; imag_residual={abs(value.imag):.3e}; "
                f"delta_sigma={root-sigma_direct:+.3e}"
            )
        spread=float(max(roots)-min(roots))
        discrepancy=float(max(abs(x-sigma_direct) for x in roots))
        print(
            f"SUMMARY eps={eps:.13f}; a={a:.12f}; Q={Q:.12f}; "
            f"sigma_direct={sigma_direct:.15f}; mu_q={mu_direct:.12e}; "
            f"truncation_spread={spread:.3e}; max_delta={discrepancy:.3e}; "
            f"max_imag={max_imag:.3e}; det_error={det_error:.3e}"
        )
        if discrepancy>SIGMA_TOL:
            raise AssertionError(f"Hill/Fourier exponent mismatch {discrepancy:.3e}")
        if max_imag>IMAG_TOL:
            raise AssertionError(f"Hill eigenvalue has excessive imaginary residual {max_imag:.3e}")
    print("OK: Fourier-Hill antiperiodic characteristic exponents agree with direct monodromy.")
    print("LIMIT: finite Fourier truncations and three parameter pairs; numerical cross-check, not a global spectral proof.")


if __name__=="__main__":
    main()
