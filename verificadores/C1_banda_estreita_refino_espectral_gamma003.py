#!/usr/bin/env python3
"""High-resolution local audit of the narrow secondary Floquet component."""
import numpy as np

GAMMA = 0.03
AMPLITUDES = (
    0.7120757568125,
    0.7120757812250,
    0.7120758056375,
    0.7120758300500,
    0.7120758544625,
)
CENTER = 0.6381166
HALF_WIDTH = 8.0e-5
DF = 1.0e-6
STEP_COUNTS = (8192, 16384, 32768)
DET_TOL = 5.0e-10


def local_spectrum(eps, steps):
    freq = np.arange(CENTER-HALF_WIDTH, CENTER+HALF_WIDTH+DF/2, DF)
    period = 2*np.pi/freq
    h = period/steps
    a=np.ones_like(freq); b=np.zeros_like(freq)
    c=np.zeros_like(freq); d=np.ones_like(freq)
    for j in range(steps):
        phase=2*np.pi*(j+0.5)/steps
        nu2=1-GAMMA**2+eps*np.cos(phase)
        if np.any(nu2 <= 0):
            raise AssertionError("non-positive transformed frequency")
        nu=np.sqrt(nu2)
        cs=np.cos(nu*h); sn=np.sin(nu*h)
        p,q,r,s=cs,sn/nu,-nu*sn,cs
        a,b,c,d=p*a+q*c,p*b+q*d,r*a+s*c,r*b+s*d
    tr=a+d
    mu_y=np.zeros_like(freq)
    mask=np.abs(tr)>2
    radius=0.5*(np.abs(tr[mask])+np.sqrt(tr[mask]**2-4))
    mu_y[mask]=np.log(radius)/period[mask]
    mu=mu_y-GAMMA
    det=float(np.max(np.abs(a*d-b*c-1)))
    if det>DET_TOL:
        raise AssertionError(f"determinant error {det:.3e}")
    return freq,mu,det


def crossing(x0,y0,x1,y1):
    if y1==y0:
        return 0.5*(x0+x1)
    return x0-y0*(x1-x0)/(y1-y0)


def bands(freq,mu):
    mask=mu>0
    edges=np.diff(np.r_[False,mask,False].astype(int))
    starts=np.flatnonzero(edges==1)
    ends=np.flatnonzero(edges==-1)-1
    result=[]
    for lo,hi in zip(starts,ends):
        left=freq[lo] if lo==0 else crossing(freq[lo-1],mu[lo-1],freq[lo],mu[lo])
        right=freq[hi] if hi==len(freq)-1 else crossing(freq[hi],mu[hi],freq[hi+1],mu[hi+1])
        peak=lo+int(np.argmax(mu[lo:hi+1]))
        result.append((float(left),float(right),float(freq[peak]),float(mu[peak]),lo==0 or hi==len(freq)-1))
    return result


def main():
    for eps in AMPLITUDES:
        for steps in STEP_COUNTS:
            freq,mu,det=local_spectrum(eps,steps)
            found=bands(freq,mu)
            desc=";".join(
                f"[{lo:.9f},{hi:.9f}]@{fp:.9f}:mu={mp:.8e}:edge={edge}"
                for lo,hi,fp,mp,edge in found
            ) or "none"
            print(f"LOCAL eps={eps:.13f}; steps={steps}; n={len(found)}; bands={desc}; det={det:.3e}")
    print("OK: local spectral refinement completed.")
    print("LIMIT: finite local grid and temporal resolutions; linear edge interpolation is not rigorous root certification.")


if __name__=="__main__":
    main()
