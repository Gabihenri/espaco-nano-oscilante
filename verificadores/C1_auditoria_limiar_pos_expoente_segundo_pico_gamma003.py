#!/usr/bin/env python3
"""Audit the tiny positive second Floquet peak against amplitude, time and threshold resolution."""
import numpy as np

GAMMA=0.03
LOW=0.7120757324
HIGH=0.7120759277
AMPLITUDES=np.linspace(LOW,HIGH,9)
WIDTH=0.40
SPACINGS=(1.25e-5,6.25e-6)
STEP_COUNTS=(16384,32768)
THRESHOLDS=(0.0,1e-9,1e-8,2e-8,5e-8,1e-7)
DET_TOL=5e-10


def spectrum(eps,spacing,steps):
    center=2*np.sqrt(1-GAMMA**2)/3
    count=int(round(2*WIDTH/spacing))+1
    x=np.linspace(center-WIDTH,center+WIDTH,count)
    period=2*np.pi/x
    h=period/steps
    a=np.ones(count); b=np.zeros(count); c=np.zeros(count); d=np.ones(count)
    for j in range(steps):
        phase=2*np.pi*(j+0.5)/steps
        nu2=1-GAMMA**2+eps*np.cos(phase)
        if nu2<=0: raise AssertionError("non-positive transformed frequency")
        nu=np.sqrt(nu2); cs=np.cos(nu*h); sn=np.sin(nu*h)
        p,q,r,s=cs,sn/nu,-nu*sn,cs
        a,b,c,d=p*a+q*c,p*b+q*d,r*a+s*c,r*b+s*d
    tr=a+d; mu_y=np.zeros(count); mask=np.abs(tr)>2
    radius=0.5*(np.abs(tr[mask])+np.sqrt(tr[mask]**2-4))
    mu_y[mask]=np.log(radius)/period[mask]
    mu=mu_y-GAMMA
    det=float(np.max(np.abs(a*d-b*c-1)))
    if det>DET_TOL: raise AssertionError(f"determinant error {det}")
    return x,mu,det


def local_peaks(x,y,threshold):
    ids=np.flatnonzero((y[1:-1]>=y[:-2])&(y[1:-1]>=y[2:])&(y[1:-1]>threshold))+1
    ranked=ids[np.argsort(y[ids])[::-1]]
    out=[]
    for i in ranked[:3]:
        ym,y0,yp=map(float,y[i-1:i+2]); den=ym-2*y0+yp
        ok=den<0 and abs(den)>1e-30
        if ok:
            delta=0.5*(ym-yp)/den; ok=abs(delta)<=1
        if ok:
            dx=float(x[i+1]-x[i])
            out.append((float(x[i]+delta*dx),float(y0-0.25*(ym-yp)*delta),True))
        else: out.append((float(x[i]),float(y[i]),False))
    return len(ids),out


def main():
    data={}; max_det=0.0
    for spacing in SPACINGS:
        for i,eps in enumerate(AMPLITUDES):
            for steps in STEP_COUNTS:
                x,y,det=spectrum(float(eps),spacing,steps); max_det=max(max_det,det)
                data[(spacing,i,steps)]=(x,y)
                n0,pk0=local_peaks(x,y,0.0)
                second=pk0[1] if len(pk0)>1 else None
                print(f"PEAK spacing={spacing:.8e}; index={i}; eps={eps:.12e}; steps={steps}; count0={n0}; second0={second}; det={det:.3e}")
    for threshold in THRESHOLDS:
        onsets=[]
        for spacing in SPACINGS:
            for steps in STEP_COUNTS:
                seq=[]
                for i in range(len(AMPLITUDES)):
                    x,y=data[(spacing,i,steps)]
                    n,_=local_peaks(x,y,threshold); seq.append(n)
                first=next((i for i,n in enumerate(seq) if n>=2),None)
                onsets.append(first)
                print(f"THRESHOLD threshold={threshold:.1e}; spacing={spacing:.8e}; steps={steps}; first_index={first}; counts={seq}")
        print(f"THRESHOLD_SUMMARY threshold={threshold:.1e}; onset_indices={onsets}; unanimous={len(set(onsets))==1}")
    disagreement=0
    for i in range(len(AMPLITUDES)):
        vals={local_peaks(*data[(sp,i,st)],0.0)[0] for sp in SPACINGS for st in STEP_COUNTS}
        disagreement += len(vals)>1
    print(f"SUMMARY amplitudes={len(AMPLITUDES)}; configurations={len(SPACINGS)*len(STEP_COUNTS)}; zero_threshold_disagreement_points={disagreement}; max_det={max_det:.3e}")
    print("OK: amplitude/time/threshold sensitivity audit completed.")
    print("LIMIT: finite grids and local-peak detector; not a continuous bifurcation or physical resonance proof.")


if __name__=="__main__": main()
