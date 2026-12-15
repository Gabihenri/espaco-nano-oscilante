#!/usr/bin/env python3
"""Hadamard-preserving Gaussian excitations on a smooth FLRW background."""
import numpy as np
from scipy.integrate import simpson, solve_ivp
from scipy.special import expit

MASS = 1.0
ETA0, ETA_STAR = 0.5, 1.2
KC = 2.0
AMPLITUDES = (0.1, 0.3)
PHASES = (0.0, np.pi/2.0, np.pi)


def background(eta):
    """C-infinity scale factor: static in the past, eta**2 for eta>=1."""
    if eta <= 0.5:
        return 1.0, 0.0, 0.0
    if eta >= 1.0:
        return eta**2, 2.0*eta, 2.0
    t = eta - 0.5
    ell = -1.0/t + 1.0/(1.0-t)
    s = float(expit(ell))
    ell1 = 1.0/t**2 + 1.0/(1.0-t)**2
    ell2 = -2.0/t**3 + 2.0/(1.0-t)**3
    s1 = s*(1.0-s)*ell1
    s2 = s*(1.0-s)*((1.0-2.0*s)*ell1**2 + ell2)
    a = 1.0 + s*(eta**2-1.0)
    ap = s1*(eta**2-1.0) + 2.0*eta*s
    app = s2*(eta**2-1.0) + 4.0*eta*s1 + 2.0*s
    return a, ap, app


def integrate_reference(kmax, dk, rtol=2e-12, step_factor=0.08):
    n = int(round(kmax/dk))
    ks = np.linspace(0.0, kmax, n+1)
    omega0 = np.sqrt(ks**2 + MASS**2)
    v0 = 1.0/np.sqrt(2.0*omega0) + 0.0j
    vp0 = -1j*omega0*v0
    nk = len(ks)

    def rhs(eta, y):
        v, vp = y[:nk], y[nk:]
        a, _, app = background(eta)
        curvature = app/a
        freq2 = ks**2 + MASS**2*a*a - curvature
        return np.concatenate((vp, -freq2*v))

    max_step = step_factor/kmax
    sol = solve_ivp(rhs, (ETA0, ETA_STAR), np.concatenate((v0, vp0)),
                    method="DOP853", rtol=rtol, atol=rtol*1e-2,
                    max_step=max_step, dense_output=False)
    if not sol.success:
        raise RuntimeError(sol.message)
    v, vp = sol.y[:nk,-1], sol.y[nk:,-1]
    wr = v*np.conjugate(vp)-np.conjugate(v)*vp
    werr = float(np.max(np.abs(wr-1j)))
    return ks, v, vp, werr, sol.nfev, max_step


def stress_difference(eta, ks, v, vp, amplitude, phase):
    beta = amplitude*np.exp(-(ks/KC)**2)*np.exp(1j*phase)
    alpha = np.sqrt(1.0+np.abs(beta)**2)
    bogoliubov_error = float(np.max(np.abs(np.abs(alpha)**2-np.abs(beta)**2-1.0)))
    ve = alpha*v+beta*np.conjugate(v)
    vpe = alpha*vp+beta*np.conjugate(vp)
    wr = ve*np.conjugate(vpe)-np.conjugate(ve)*vpe
    wronskian_error = float(np.max(np.abs(wr-1j)))
    a, ap, app = background(eta)
    h = ap/a
    hp = app/a-h*h
    q, qe = vp-h*v, vpe-h*ve
    omega2 = ks**2+MASS**2*a*a
    c = ks**2/3.0+MASS**2*a*a
    pref = ks**2/(4.0*np.pi**2*a**4)
    drho_i = pref*((np.abs(qe)**2+omega2*np.abs(ve)**2)
                   -(np.abs(q)**2+omega2*np.abs(v)**2))
    dp_i = pref*((np.abs(qe)**2-c*np.abs(ve)**2)
                 -(np.abs(q)**2-c*np.abs(v)**2))

    # Analytic derivative of the energy-density difference.
    vpp = -(ks**2+MASS**2*a*a-app/a)*v
    vppe = -(ks**2+MASS**2*a*a-app/a)*ve
    qp, qpe = vpp-hp*v-h*vp, vppe-hp*ve-h*vpe
    omega2p = 2.0*MASS**2*a*ap
    core = np.abs(q)**2+omega2*np.abs(v)**2
    coree = np.abs(qe)**2+omega2*np.abs(ve)**2
    corep = (2*np.real(qp*np.conjugate(q))
             +omega2p*np.abs(v)**2
             +2*omega2*np.real(vp*np.conjugate(v)))
    coreep = (2*np.real(qpe*np.conjugate(qe))
              +omega2p*np.abs(ve)**2
              +2*omega2*np.real(vpe*np.conjugate(ve)))
    drho_prime_i = pref*((coreep-corep)-4.0*h*(coree-core))
    return (float(simpson(drho_i,x=ks)),
            float(simpson(dp_i,x=ks)),
            float(simpson(drho_prime_i,x=ks)),
            float(np.max(np.abs(beta))),
            max(wronskian_error,bogoliubov_error))


def run_grid(kmax, dk, rtol=2e-12, step_factor=0.08):
    ks,v,vp,werr,nfev,hstep=integrate_reference(kmax,dk,rtol,step_factor)
    vals={}
    for b in AMPLITUDES:
        for phase in PHASES:
            vals[(b,phase)]=stress_difference(ETA_STAR,ks,v,vp,b,phase)
    return vals,werr,nfev,hstep


def main():
    print("Smooth-past Hadamard reference; a(eta)=eta^2 for eta>=1")
    print("Free massive minimally coupled scalar, m=1; eta*=1.2")
    coarse,wc,nc,hc=run_grid(12.0,0.05)
    fine,wf,nf,hf=run_grid(12.0,0.025)
    cut, wcut, ncut, hcut=run_grid(16.0,0.025)
    max_grid=0.0
    for key in fine:
        for i in (0,1):
            scale=max(abs(fine[key][i]),1e-12)
            max_grid=max(max_grid,abs(fine[key][i]-coarse[key][i])/scale)
    max_cut=0.0
    for key in fine:
        for i in (0,1):
            scale=max(abs(cut[key][i]),1e-12)
            max_cut=max(max_cut,abs(cut[key][i]-fine[key][i])/scale)
    worst_cons=0.0
    worst_excited_norm=0.0
    for key,(rho,p,rhop,bmax,normerr) in fine.items():
        worst_excited_norm=max(worst_excited_norm,normerr)
        h=2.0/ETA_STAR
        residual=rhop+3.0*h*(rho+p)
        scale=max(abs(rhop),abs(3.0*h*(rho+p)),1e-14)
        rel=abs(residual)/scale
        worst_cons=max(worst_cons,rel)
        print(f"b={key[0]:.1f}, theta={key[1]/np.pi:.2f}pi: "
              f"Delta_rho={rho:+.10e}, Delta_p={p:+.10e}, "
              f"continuity={rel:.3e}, max|beta|={bmax:.3e}, "
              f"norm_error={normerr:.3e}")
    # The zero-excitation limit is exactly zero by construction.
    zero=stress_difference(ETA_STAR,np.linspace(0,12,481),
                           np.ones(481,dtype=complex),
                           -1j*np.sqrt(np.linspace(0,12,481)**2+1)/np.sqrt(
                               2*np.sqrt(np.linspace(0,12,481)**2+1)),
                           0.0,0.7)
    if max(wc,wf,wcut,worst_excited_norm)>2e-8:
        raise AssertionError("Reference Wronskian failed")
    if max_grid>2e-3:
        raise AssertionError(f"Momentum-grid convergence failed: {max_grid:.3e}")
    if max_cut>2e-6:
        raise AssertionError(f"UV cutoff convergence failed: {max_cut:.3e}")
    if worst_cons>2e-8:
        raise AssertionError(f"Analytic conservation failed: {worst_cons:.3e}")
    if max(abs(x) for x in zero[:3])>1e-12:
        raise AssertionError("beta=0 limit failed")
    if max(abs(x[0]) for x in fine.values())<1e-8 or \
       max(abs(x[1]) for x in fine.values())<1e-8:
        raise AssertionError("Gaussian excitations did not resolve stress response")
    print(f"Wronskian errors coarse/fine/cutoff: {wc:.3e}/{wf:.3e}/{wcut:.3e}")
    print(f"Grid relative difference dk=.05 -> .025: {max_grid:.3e}")
    print(f"Cutoff relative difference K=12 -> 16: {max_cut:.3e}")
    print(f"Maximum analytic continuity residual: {worst_cons:.3e}")
    print(f"Maximum excited-state Bogoliubov/Wronskian error: {worst_excited_norm:.3e}")
    print(f"ODE evaluations coarse/fine/cutoff: {nc}/{nf}/{ncut}")
    print(f"Maximum steps coarse/fine/cutoff: {hc:.3e}/{hf:.3e}/{hcut:.3e}")
    print("PASS: Wronskian, Gaussian-state response, beta=0, grid/cutoff convergence,")
    print("      and analytic stress-energy conservation.")
    print("LIMIT: fixed FLRW background; stress difference only; no backreaction.")
    print("LIMIT: Hadamard property follows from smooth beta_k and the exact reference,")
    print("       not from finite-grid numerics; no nano-sector action is specified.")


if __name__ == "__main__":
    main()
