#!/usr/bin/env python3
"""Map the damped neutral boundary with an independent Fourier-Hill solver."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals
from scipy.optimize import brentq, minimize_scalar

GAMMA=0.03
AMPLITUDES=(
    0.7120757568125,
    0.7120757812250,
    0.7120758056375,
    0.7120758300500,
    0.7120758544625,
)
TRUNCATIONS=(8,12,16)
SIGMA_BRACKET=(0.09,0.098)
OMEGA_LEFT=(0.63808,0.63812485)
OMEGA_RIGHT=(0.63812485,0.63817)
RTOL=2.3e-13
ATOL=2.3e-14
BOUNDARY_MU_TOL=1.0e-9
DIRECT_HILL_TOL=2.0e-9
TRUNCATION_TOL=1.0e-9
DET_TOL=2.0e-10


def hill_eigenvalue(a,Q,sigma,N):
    n=np.arange(-N,N+1)
    nu=1.0-1j*sigma
    H=np.diag((nu+2*n)**2).astype(complex)
    for j in range(2*N):
        H[j,j+1]=Q
        H[j+1,j]=Q
    values=eigvals(H)
    return values[int(np.argmin(np.abs(values-a)))]


def hill_sigma_mu(eps,omega,N):
    a=4*(1-GAMMA**2)/(omega**2)
    Q=-2*eps/(omega**2)
    def residual(sigma):
        return float(hill_eigenvalue(a,Q,sigma,N).real-a)
    sigma=brentq(residual,*SIGMA_BRACKET,xtol=5e-15,rtol=1e-14)
    value=hill_eigenvalue(a,Q,sigma,N)
    mu=omega*sigma/2-GAMMA
    return float(sigma),float(mu),abs(float(value.imag))


def direct_mu(eps,omega):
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
    rho=float(np.max(np.abs(np.linalg.eigvals(M))))
    return float(np.log(rho)/period),det_error


def boundary(eps,N,bracket):
    return brentq(lambda omega:hill_sigma_mu(eps,omega,N)[1],*bracket,
                  xtol=1e-14,rtol=1e-14)


def main():
    widths_by_N={N:[] for N in TRUNCATIONS}
    rows=[]
    for eps in AMPLITUDES:
        per_N={}
        for N in TRUNCATIONS:
            left=boundary(eps,N,OMEGA_LEFT)
            right=boundary(eps,N,OMEGA_RIGHT)
            if not left<right:
                raise AssertionError("neutral-boundary order reversed")
            widths_by_N[N].append(right-left)
            per_N[N]=(left,right)
        left,right=per_N[12]
        direct_left,det_l=direct_mu(eps,left)
        direct_right,det_r=direct_mu(eps,right)
        if max(abs(direct_left),abs(direct_right))>BOUNDARY_MU_TOL:
            raise AssertionError("Fourier-Hill neutral boundary disagrees with direct monodromy")
        opt=minimize_scalar(
            lambda omega:-hill_sigma_mu(eps,omega,12)[1],
            bounds=(left,right),method="bounded",options={"xatol":1e-14})
        omega_peak=float(opt.x)
        sigma_peak,mu_peak,imag_peak=hill_sigma_mu(eps,omega_peak,12)
        direct_peak,det_p=direct_mu(eps,omega_peak)
        if abs(direct_peak-mu_peak)>DIRECT_HILL_TOL:
            raise AssertionError("peak exponent disagrees with direct monodromy")
        spread=max(
            abs(per_N[N][0]-left) for N in TRUNCATIONS
        )
        spread=max(spread,max(abs(per_N[N][1]-right) for N in TRUNCATIONS))
        if spread>TRUNCATION_TOL:
            raise AssertionError(f"boundary truncation spread {spread:.3e}")
        print(
            f"BOUNDARY eps={eps:.13f}; left={left:.15f}; right={right:.15f}; "
            f"width={right-left:.12e}; peak_omega={omega_peak:.15f}; "
            f"mu_peak={mu_peak:.12e}; direct_left={direct_left:+.3e}; "
            f"direct_right={direct_right:+.3e}; direct_peak_delta={direct_peak-mu_peak:+.3e}; "
            f"trunc_spread={spread:.3e}; imag_peak={imag_peak:.3e}; "
            f"det_max={max(det_l,det_r,det_p):.3e}"
        )
        rows.append((eps,left,right,omega_peak,mu_peak))
    widths=[r[2]-r[1] for r in rows]
    if any(b<=a for a,b in zip(widths,widths[1:])):
        raise AssertionError("band width is not increasing across the sampled amplitudes")
    print("WIDTHS:",",".join(f"{w:.12e}" for w in widths))
    print("OK: Fourier-Hill neutral boundaries and direct monodromy checks agree.")
    print("LIMIT: five amplitudes, one local antiperiodic branch and finite Fourier truncations; not a global stability chart.")


if __name__=="__main__":
    main()
