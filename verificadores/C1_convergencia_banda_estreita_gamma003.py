#!/usr/bin/env python3
"""Convergence audit of the narrow C1 Floquet band on a fine local grid."""
import numpy as np

GAMMA=0.03
AMPLITUDES=(0.7120757568125,0.7120758056375,0.7120758544625)
CENTER=0.6381246
HALF_WIDTH=4.0e-5
DF=2.0e-7
STEP_COUNTS=(16384,32768,65536)
DET_TOL=5.0e-10


def spectrum(eps,steps):
    freq=np.arange(CENTER-HALF_WIDTH,CENTER+HALF_WIDTH+DF/2,DF)
    period=2*np.pi/freq
    h=period/steps
    a=np.ones_like(freq); b=np.zeros_like(freq)
    c=np.zeros_like(freq); d=np.ones_like(freq)
    for j in range(steps):
        phase=2*np.pi*(j+0.5)/steps
        nu=np.sqrt(1-GAMMA**2+eps*np.cos(phase))
        cs=np.cos(nu*h); sn=np.sin(nu*h)
        p,q,r,s=cs,sn/nu,-nu*sn,cs
        a,b,c,d=p*a+q*c,p*b+q*d,r*a+s*c,r*b+s*d
    tr=a+d
    muy=np.zeros_like(freq)
    mask=np.abs(tr)>2
    radius=.5*(np.abs(tr[mask])+np.sqrt(tr[mask]**2-4))
    muy[mask]=np.log(radius)/period[mask]
    mu=muy-GAMMA
    det=float(np.max(np.abs(a*d-b*c-1)))
    if det>DET_TOL:
        raise AssertionError(f"determinant error {det:.3e}")
    return freq,mu,det


def interp(x0,y0,x1,y1):
    if y1==y0:return .5*(x0+x1)
    return x0-y0*(x1-x0)/(y1-y0)


def extract(freq,mu):
    mask=mu>0
    edge=np.diff(np.r_[False,mask,False].astype(int))
    starts=np.flatnonzero(edge==1); ends=np.flatnonzero(edge==-1)-1
    bands=[]
    for lo,hi in zip(starts,ends):
        left=freq[lo] if lo==0 else interp(freq[lo-1],mu[lo-1],freq[lo],mu[lo])
        right=freq[hi] if hi==len(freq)-1 else interp(freq[hi],mu[hi],freq[hi+1],mu[hi+1])
        k=lo+int(np.argmax(mu[lo:hi+1]))
        xp=float(freq[k]); yp=float(mu[k])
        if 0<k<len(freq)-1:
            x1,x2,x3=freq[k-1:k+2]; y1,y2,y3=mu[k-1:k+2]
            den=y1-2*y2+y3
            if den!=0:
                delta=.5*(y1-y3)/den
                xp=float(x2+delta*(x2-x1))
                yp=float(y2-.25*(y1-y3)*delta)
        bands.append((float(left),float(right),xp,yp,lo==0 or hi==len(freq)-1))
    return bands


def main():
    for eps in AMPLITUDES:
        for steps in STEP_COUNTS:
            freq,mu,det=spectrum(eps,steps)
            bs=extract(freq,mu)
            desc=";".join(
                f"[{l:.10f},{r:.10f}] width={r-l:.3e} peak={p:.10f} mu={m:.8e} edge={e}"
                for l,r,p,m,e in bs
            ) or "none"
            print(f"FINE eps={eps:.13f}; steps={steps}; n={len(bs)}; bands={desc}; det={det:.3e}")
    print("OK: fine-grid convergence audit completed.")
    print("LIMIT: finite amplitudes, local frequency window and temporal resolutions; interpolation is not interval root certification.")


if __name__=="__main__":
    main()
