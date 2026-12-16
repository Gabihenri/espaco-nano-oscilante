#!/usr/bin/env python3
"""Fine amplitude scan of the operational second positive Floquet peak onset."""
import numpy as np

GAMMA=0.03
LOW=0.7120757324
HIGH=0.7120772949
AMPLITUDES=np.linspace(LOW,HIGH, nine:=9)
WIDTH=0.40
SPACINGS=(2.5e-5,1.25e-5)
STEP_COUNTS=(4096,8192)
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


def peaks(x,y):
    ids=np.flatnonzero((y[1:-1]>=y[:-2])&(y[1:-1]>=y[2:])&(y[1:-1]>0))+1
    ranked=ids[np.argsort(y[ids])[::-1]]
    out=[]
    for i in ranked[:3]:
        ym,y0,yp=map(float,y[i-1:i+2]); den=ym-2*y0+yp
        ok=den<0 and abs(den)>1e-30
        if ok:
            delta=0.5*(ym-yp)/den; ok=abs(delta)<=1
        if ok:
            dx=float(x[i+1]-x[i]); out.append((float(x[i]+delta*dx),float(y0-0.25*(ym-yp)*delta),True))
        else: out.append((float(x[i]),float(y[i]),False))
    return len(ids),out


def main():
    counts={}; max_det=0.0
    for spacing in SPACINGS:
        for i,e0 in enumerate(AMPLITUDES):
            for steps in STEP_COUNTS:
                x,y,det=spectrum(float(e0),spacing,steps); max_det=max(max_det,det)
                n,pk=peaks(x,y); counts[(spacing,i,steps)]=n
                second=pk[1] if len(pk)>1 else None
                print(f"FINE spacing={spacing:.8e}; index={i}; eps={e0:.12e}; steps={steps}; count={n}; second={second}; det={det:.3e}")
    onset=[]
    for spacing in SPACINGS:
        for steps in STEP_COUNTS:
            seq=[counts[(spacing,i,steps)] for i in range(len(AMPLITUDES))]
            first=next((i for i,n in enumerate(seq) if n>=2),None)
            onset.append(first)
            print(f"ONSET spacing={spacing:.8e}; steps={steps}; first_index={first}; counts={seq}")
    disagreement=sum(len({counts[(sp,i,st)] for sp in SPACINGS for st in STEP_COUNTS})>1 for i in range(len(AMPLITUDES)))
    print(f"SUMMARY amplitudes={len(AMPLITUDES)}; onset_indices={onset}; disagreement_points={disagreement}; max_det={max_det:.3e}")
    print("OK: fine amplitude scan completed.")
    print("LIMIT: finite grids and local-peak detector; no continuous bifurcation or physical resonance is proved.")


if __name__=="__main__": main()
