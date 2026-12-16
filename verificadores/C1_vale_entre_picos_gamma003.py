#!/usr/bin/env python3
"""Audit whether two positive local Floquet maxima are separated by a stable gap."""
import numpy as np

GAMMA = 0.03
LOW = 0.7120757324
HIGH = 0.7120759277
AMPLITUDES = (LOW, 0.5*(LOW+HIGH), HIGH)
WIDTH = 0.40
SPACING = 2.5e-5
STEP_COUNTS = (4096, 8192)
DET_TOL = 5e-10


def spectrum(eps, steps):
    center = 2*np.sqrt(1-GAMMA**2)/3
    count = int(round(2*WIDTH/SPACING))+1
    x = np.linspace(center-WIDTH, center+WIDTH, count)
    period = 2*np.pi/x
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
    return x,mu,det


def main():
    for eps in AMPLITUDES:
        for steps in STEP_COUNTS:
            x,y,det=spectrum(float(eps),steps)
            ids=np.flatnonzero((y[1:-1]>=y[:-2])&(y[1:-1]>=y[2:]))+1
            ids=ids[np.argsort(y[ids])[::-1]]
            positive=[int(i) for i in ids if y[i] > 0][:2]
            components=int(np.count_nonzero((y>0)&np.r_[True,y[:-1]<=0]))
            if len(positive)>=2:
                left,right=sorted(positive[:2])
                valley=left+int(np.argmin(y[left:right+1]))
                gap=float(y[valley])
                peak1=float(y[left]); peak2=float(y[right])
                separation=float(x[right]-x[left])
                print(f"PAIR eps={eps:.12e}; steps={steps}; f_left={x[left]:.12e}; f_right={x[right]:.12e}; peak_left={peak1:.12e}; peak_right={peak2:.12e}; valley_f={x[valley]:.12e}; valley={gap:.12e}; separation={separation:.12e}; positive_components={components}; det={det:.3e}")
            else:
                print(f"PAIR eps={eps:.12e}; steps={steps}; positive_peaks={len(positive)}; positive_components={components}; det={det:.3e}")
    print("OK: inter-peak valley and positive-component audit completed.")
    print("LIMIT: three amplitudes, one finite spectral window and two time resolutions; not a continuous bifurcation or physical-resonance proof.")


if __name__=="__main__":
    main()
