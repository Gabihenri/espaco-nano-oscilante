#!/usr/bin/env python3
"""Refine the amplitude transition in the sampled damped-Floquet spectrum."""
import numpy as np

GAMMA = 0.03
LOW = 0.7120757324
HIGH = 0.7120759277
AMPLITUDES = np.linspace(LOW, HIGH, 9)
WIDTH = 0.40
SPACING = 2.5e-5
STEP_COUNTS = (4096, 8192, 16384)
DET_TOL = 5e-10


def spectrum(eps, steps):
    center = 2*np.sqrt(1-GAMMA**2)/3
    count = int(round(2*WIDTH/SPACING))+1
    freq = np.linspace(center-WIDTH, center+WIDTH, count)
    period = 2*np.pi/freq
    h = period/steps
    a=np.ones(count); b=np.zeros(count); c=np.zeros(count); d=np.ones(count)
    for j in range(steps):
        phase=2*np.pi*(j+0.5)/steps
        nu2=1-GAMMA**2+eps*np.cos(phase)
        if nu2 <= 0:
            raise AssertionError("non-positive transformed frequency")
        nu=np.sqrt(nu2)
        cs=np.cos(nu*h); sn=np.sin(nu*h)
        p,q,r,s=cs,sn/nu,-nu*sn,cs
        a,b,c,d=p*a+q*c,p*b+q*d,r*a+s*c,r*b+s*d
    tr=a+d
    mu_y=np.zeros(count)
    mask=np.abs(tr)>2
    radius=0.5*(np.abs(tr[mask])+np.sqrt(tr[mask]**2-4))
    mu_y[mask]=np.log(radius)/period[mask]
    mu=mu_y-GAMMA
    det=float(np.max(np.abs(a*d-b*c-1)))
    if det > DET_TOL:
        raise AssertionError(f"determinant error {det:.3e}")
    return freq,mu,det


def crossing(x0, y0, x1, y1):
    if y1 == y0:
        return 0.5*(x0+x1)
    return x0 - y0*(x1-x0)/(y1-y0)


def components(freq, mu):
    mask = mu > 0
    edges = np.diff(np.r_[False, mask, False].astype(int))
    starts = np.flatnonzero(edges == 1)
    ends = np.flatnonzero(edges == -1)-1
    out=[]
    for lo,hi in zip(starts,ends):
        left = freq[lo] if lo == 0 else crossing(freq[lo-1],mu[lo-1],freq[lo],mu[lo])
        right = freq[hi] if hi == len(freq)-1 else crossing(freq[hi],mu[hi],freq[hi+1],mu[hi+1])
        peak=lo+int(np.argmax(mu[lo:hi+1]))
        out.append((float(left),float(right),float(freq[peak]),float(mu[peak]),lo==0 or hi==len(freq)-1))
    return out


def main():
    for eps in AMPLITUDES:
        for steps in STEP_COUNTS:
            freq,mu,det=spectrum(float(eps),steps)
            bands=components(freq,mu)
            encoded=";".join(
                f"[{lo:.10f},{hi:.10f}]@{fp:.10f}:mu={mp:.6e}:edge={edge}"
                for lo,hi,fp,mp,edge in bands
            ) or "none"
            print(f"SCAN eps={eps:.12e}; steps={steps}; components={len(bands)}; bands={encoded}; det={det:.3e}")
    print("OK: amplitude-transition refinement completed.")
    print("LIMIT: nine amplitudes, finite spectral window/grid and three temporal resolutions; no continuous bifurcation or physical-resonance proof.")


if __name__=="__main__":
    main()
