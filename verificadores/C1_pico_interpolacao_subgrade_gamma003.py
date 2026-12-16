#!/usr/bin/env python3
"""Sub-grid parabolic peak interpolation audit for damped Mathieu Floquet exponent."""
import numpy as np

GAMMA=0.03
ORDER=3
CENTER=0.7120788574
OFFSETS=np.linspace(-1.5e-4,1.5e-4,13)
RESOLUTIONS=((6401,2048),(12801,2048),(12801,4096))
WINDOW=0.16
DET_TOL=5e-10

def spectrum(eps, points, steps):
    center=2*np.sqrt(1-GAMMA*GAMMA)/ORDER
    freqs=np.linspace(center-WINDOW,center+WINDOW,points)
    period=2*np.pi/freqs; h=period/steps
    a=np.ones(points); b=np.zeros(points); c=np.zeros(points); d=np.ones(points)
    for j in range(steps):
        phase=freqs*(j+0.5)*h
        nu2=1-GAMMA*GAMMA+eps*np.cos(phase)
        if np.any(nu2<=0): raise AssertionError("non-positive transformed frequency")
        nu=np.sqrt(nu2); cs=np.cos(nu*h); sn=np.sin(nu*h)
        p,q,r,s=cs,sn/nu,-nu*sn,cs
        a,b,c,d=p*a+q*c,p*b+q*d,r*a+s*c,r*b+s*d
    tr=a+d; mu_y=np.zeros(points); mask=np.abs(tr)>2
    radius=0.5*(np.abs(tr[mask])+np.sqrt(tr[mask]**2-4))
    mu_y[mask]=np.log(radius)/period[mask]
    mu=mu_y-GAMMA
    det=float(np.max(np.abs(a*d-b*c-1)))
    if det>DET_TOL: raise AssertionError(f"determinant error {det}")
    return freqs,mu,det

def peak_parabolic(x,y):
    i=int(np.argmax(y))
    if i==0 or i==len(y)-1:
        return float(y[i]),float(x[i]),False
    ym,y0,yp=map(float,y[i-1:i+2])
    denom=ym-2*y0+yp
    if denom>=0 or abs(denom)<1e-30:
        return float(y0),float(x[i]),False
    delta=0.5*(ym-yp)/denom
    if abs(delta)>1:
        return float(y0),float(x[i]),False
    dx=float(x[i+1]-x[i])
    yv=y0-0.25*(ym-yp)*delta
    xv=float(x[i]+delta*dx)
    return yv,xv,True

def main():
    eps=CENTER+OFFSETS
    summaries=[]
    for points,steps in RESOLUTIONS:
        vals=[]; peak_freqs=[]; accepted=0; detmax=0.0
        for e in eps:
            x,y,det=spectrum(float(e),points,steps)
            value,frequency,ok=peak_parabolic(x,y)
            vals.append(value); peak_freqs.append(frequency)
            accepted+=int(ok); detmax=max(detmax,det)
        vals=np.asarray(vals)
        slope,intercept=np.polyfit(eps,vals,1)
        curvature=2*np.polyfit(eps,vals,2)[0]
        residual=vals-(slope*eps+intercept)
        ss=float(np.sum(residual**2)); total=float(np.sum((vals-np.mean(vals))**2))
        r2=1-ss/total if total else 1.0
        sec=np.diff(vals,2)/(eps[1]-eps[0])**2
        print(f"INTERP points={points}; steps={steps}; accepted={accepted}/13; slope={slope:.12e}; curvature={curvature:.12e}; r2={r2:.12f}; residual_max={np.max(np.abs(residual)):.12e}; second_diff_min={np.min(sec):.12e}; second_diff_max={np.max(sec):.12e}; peak_freq_min={min(peak_freqs):.12e}; peak_freq_max={max(peak_freqs):.12e}; det_max={detmax:.3e}")
        summaries.append((slope,curvature,np.asarray(peak_freqs)))
    for j in (1,2):
        ds=abs(summaries[j][0]-summaries[0][0])
        dc=abs(summaries[j][1]-summaries[0][1])
        df=float(np.max(np.abs(summaries[j][2]-summaries[0][2])))
        print(f"COMPARE baseline_vs_{j}; slope_diff={ds:.12e}; curvature_diff={dc:.12e}; peak_frequency_diff_max={df:.12e}")
    print("OK: sub-grid parabolic interpolation audit completed.")
    print("LIMIT: local quadratic interpolation of a sampled spectral maximum; not a certified continuous maximizer or physical resonance result.")

if __name__=="__main__": main()
