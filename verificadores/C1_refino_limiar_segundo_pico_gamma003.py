#!/usr/bin/env python3
"""Refine the operational onset of a second positive local Floquet maximum."""
import numpy as np

GAMMA = 0.03
LOW = 0.7120538574
HIGH = 0.7120788574
AMPLITUDES = np.linspace(LOW, HIGH, 17)
WIDTH = 0.40
SPACINGS = (2.5e-5, 1.25e-5)
STEP_COUNTS = (4096, 8192)
DET_TOL = 5e-10


def spectrum(eps, spacing, steps):
    center = 2 * np.sqrt(1 - GAMMA**2) / 3
    count = int(round(2 * WIDTH / spacing)) + 1
    x = np.linspace(center - WIDTH, center + WIDTH, count)
    period = 2*np.pi/x
    h = period/steps
    a=np.ones(count); b=np.zeros(count); c=np.zeros(count); d=np.ones(count)
    for j in range(steps):
        phase = 2*np.pi*(j+0.5)/steps
        nu2 = 1-GAMMA**2 + eps*np.cos(phase)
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
    if det>DET_TOL:
        raise AssertionError(f"determinant error {det}")
    return x,mu,det


def local_positive_peaks(x,y):
    ids=np.flatnonzero((y[1:-1]>=y[:-2])&(y[1:-1]>=y[2:])&(y[1:-1]>0))+1
    ranked=ids[np.argsort(y[ids])[::-1]]
    peaks=[]
    for i in ranked[:3]:
        ym,y0,yp=map(float,y[i-1:i+2])
        den=ym-2*y0+yp
        ok=den<0 and abs(den)>1e-30
        if ok:
            delta=0.5*(ym-yp)/den
            ok=abs(delta)<=1
        if ok:
            dx=float(x[i+1]-x[i])
            freq=float(x[i]+delta*dx)
            value=float(y0-0.25*(ym-yp)*delta)
        else:
            freq,value=float(x[i]),float(y[i])
        peaks.append((freq,value,bool(ok)))
    return len(ids),peaks


def main():
    counts={}
    max_det=0.0
    for spacing in SPACINGS:
        for idx,eps0 in enumerate(AMPLITUDES):
            eps=float(eps0)
            for steps in STEP_COUNTS:
                x,y,det=spectrum(eps,spacing,steps)
                max_det=max(max_det,det)
                n,peaks=local_positive_peaks(x,y)
                counts[(spacing,idx,steps)]=n
                p2=peaks[1] if len(peaks)>1 else None
                p2s="none" if p2 is None else f"({p2[0]:.12e},{p2[1]:.12e},interp={int(p2[2])})"
                print(f"REFINE spacing={spacing:.8e}; amp_index={idx}; eps={eps:.12e}; "
                      f"steps={steps}; positive_peak_count={n}; second={p2s}; det={det:.3e}")
    for spacing in SPACINGS:
        for steps in STEP_COUNTS:
            seq=[counts[(spacing,i,steps)] for i in range(len(AMPLITUDES))]
            first=next((i for i,n in enumerate(seq) if n>=2),None)
            print(f"ONSET spacing={spacing:.8e}; steps={steps}; first_second_peak_index={first}; counts={seq}")
    mismatches=0
    for i in range(len(AMPLITUDES)):
        vals=[counts[(sp,i,st)] for sp in SPACINGS for st in STEP_COUNTS]
        if len(set(vals))>1:
            mismatches+=1
            print(f"RESOLUTION_SENSITIVITY amp_index={i}; counts={vals}")
    print(f"SUMMARY amplitudes={len(AMPLITUDES)}; spectral_spacings={len(SPACINGS)}; "
          f"temporal_resolutions={len(STEP_COUNTS)}; amplitude_points_with_resolution_disagreement={mismatches}; "
          f"max_det={max_det:.3e}")
    print("OK: operational onset refinement completed.")
    print("LIMIT: finite amplitude and spectral grids; local positive-peak detection is operational, "
          "not a proof of continuous bifurcation or physical resonance.")


if __name__=="__main__":
    main()
