#!/usr/bin/env python3
"""Local 2D stability map in (epsilon, Omega) from the Fourier-Hill method."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals
from scipy.optimize import brentq

GAMMA=0.03
EPSILONS=np.linspace(0.7120757568125,0.7120758544625,9)
OMEGAS=np.linspace(0.63808,0.63817,37)
CENTER=0.63812485
TRUNCATION=12
SIGMA_BRACKET=(0.09,0.098)
POSITIVE_TOL=1e-11
RTOL=2.3e-13
ATOL=2.3e-14
DIRECT_TOL=2e-9
DET_TOL=2e-10


def hill_mu(eps,omega):
    a=4*(1-GAMMA**2)/(omega**2)
    Q=-2*eps/(omega**2)
    n=np.arange(-TRUNCATION,TRUNCATION+1)
    def selected(sigma):
        nu=1.0-1j*sigma
        H=np.diag((nu+2*n)**2).astype(complex)
        for j in range(2*TRUNCATION):
            H[j,j+1]=Q
            H[j+1,j]=Q
        values=eigvals(H)
        return values[int(np.argmin(np.abs(values-a)))]
    sigma=brentq(lambda s:float(selected(s).real-a),*SIGMA_BRACKET,
                 xtol=5e-15,rtol=1e-14)
    value=selected(sigma)
    if abs(value.imag)>1e-8:
        raise AssertionError(f"Fourier-Hill imaginary residual {abs(value.imag):.3e}")
    return float(omega*sigma/2-GAMMA)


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


def count_runs(mask):
    return int(np.sum(mask & ~np.r_[False,mask[:-1]]))


def main():
    values=np.array([[hill_mu(eps,omega) for omega in OMEGAS]
                     for eps in EPSILONS])
    if np.min(np.diff(values,axis=0))<=0:
        raise AssertionError("mu is not strictly increasing with epsilon on the sampled grid")
    widths=[]
    boundaries=[]
    for i,eps in enumerate(EPSILONS):
        row=values[i]
        positive=row>POSITIVE_TOL
        runs=count_runs(positive)
        if runs!=1 or positive[0] or positive[-1]:
            raise AssertionError(f"expected one interior positive component, got {runs}")
        left=brentq(lambda om:hill_mu(eps,om),float(OMEGAS[0]),CENTER,
                    xtol=1e-14,rtol=1e-14)
        right=brentq(lambda om:hill_mu(eps,om),CENTER,float(OMEGAS[-1]),
                     xtol=1e-14,rtol=1e-14)
        width=right-left
        widths.append(width)
        boundaries.append((left,right))
        print(
            f"MAP eps={eps:.13f}; positive_grid_points={int(positive.sum())}; "
            f"components={runs}; left={left:.15f}; right={right:.15f}; "
            f"width={width:.12e}; mu_max_grid={row.max():.12e}"
        )
    if any(b<=a for a,b in zip(widths,widths[1:])):
        raise AssertionError("local neutral-window width is not increasing with epsilon")
    direct_errors=[]
    det_errors=[]
    for i in (0,4,8):
        eps=float(EPSILONS[i])
        for omega in boundaries[i]:
            mu,dets=direct_mu(eps,omega)
            direct_errors.append(abs(mu))
            det_errors.append(dets)
        center_mu,dets=direct_mu(eps,CENTER)
        direct_errors.append(abs(center_mu-hill_mu(eps,CENTER)))
        det_errors.append(dets)
    if max(direct_errors)>DIRECT_TOL:
        raise AssertionError(f"direct DOP853 mismatch {max(direct_errors):.3e}")
    print(
        f"SUMMARY rows={len(EPSILONS)}; omega_points={len(OMEGAS)}; "
        f"grid_mu_epsilon_min_increment={np.min(np.diff(values,axis=0)):.3e}; "
        f"width_range=[{min(widths):.12e},{max(widths):.12e}]; "
        f"max_direct_error={max(direct_errors):.3e}; "
        f"max_det_error={max(det_errors):.3e}"
    )
    print("OK: one sampled positive component per amplitude row; neutral curves cross-checked.")
    print("LIMIT: finite local grid, one antiperiodic branch and selected direct checks; not a global stability diagram.")


if __name__=="__main__":
    main()
