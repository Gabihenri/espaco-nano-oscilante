#!/usr/bin/env python3
"""Audit spectral-window dependence and competing Floquet maxima at gamma=0.03."""
import numpy as np

GAMMA=0.03
ORDER=3
CENTER=0.7120788574
OFFSETS=np.linspace(-1.5e-4,1.5e-4,13)
HALF_WIDTHS=(0.06,0.08,0.12,0.16,0.24)
TARGET_SPACING=2.5e-5
STEPS=2048
DET_TOL=5e-10

def spectrum(eps, half_width):
    center=2*np.sqrt(1-GAMMA*GAMMA)/ORDER
    points=int(round(2*half_width/TARGET_SPACING))+1
    freqs=np.linspace(center-half_width,center+half_width,points)
    period=2*np.pi/freqs; h=period/STEPS
    a=np.ones(points); b=np.zeros(points); c=np.zeros(points); d=np.ones(points)
    for j in range(STEPS):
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

def parabolic(x,y,i):
    if i==0 or i==len(y)-1: return float(y[i]),float(x[i]),False
    ym,y0,yp=map(float,y[i-1:i+2]); den=ym-2*y0+yp
    if den>=0 or abs(den)<1e-30: return float(y0),float(x[i]),False
    delta=0.5*(ym-yp)/den
    if abs(delta)>1: return float(y0),float(x[i]),False
    dx=float(x[i+1]-x[i])
    return float(y0-0.25*(ym-yp)*delta),float(x[i]+delta*dx),True

def main():
    eps=CENTER+OFFSETS
    rows=[]
    for width in HALF_WIDTHS:
        vals=[]; freqs=[]; margins=[]; counts=[]; accepted=0; detmax=0.0
        for e in eps:
            x,y,det=spectrum(float(e),width); detmax=max(detmax,det)
            peaks=np.flatnonzero((y[1:-1]>=y[:-2]) & (y[1:-1]>=y[2:]) & (y[1:-1]>0))+1
            counts.append(int(len(peaks)))
            order=np.argsort(y[peaks])[::-1] if len(peaks) else np.array([],dtype=int)
            if len(peaks)>1:
                top=y[peaks[order[0]]]; second=y[peaks[order[1]]]
                margins.append(float(top-second))
            else: margins.append(float("nan"))
            i=int(np.argmax(y)); value,frequency,ok=parabolic(x,y,i)
            vals.append(value); freqs.append(frequency); accepted+=int(ok)
        vals=np.asarray(vals); slope,intercept=np.polyfit(eps,vals,1)
        curvature=2*np.polyfit(eps,vals,2)[0]
        sec=np.diff(vals,2)/(eps[1]-eps[0])**2
        residual=vals-(slope*eps+intercept)
        ss=float(np.sum(residual**2)); total=float(np.sum((vals-np.mean(vals))**2))
        r2=1-ss/total if total else 1.0
        center=2*np.sqrt(1-GAMMA*GAMMA)/ORDER
        boundary_margin=min(min(freqs)-(center-width),(center+width)-max(freqs))
        row=(width,slope,curvature,min(counts),max(counts),min(freqs),max(freqs),boundary_margin,min(margins),max(margins),float(np.min(sec)),float(np.max(sec)))
        rows.append(row)
        print(f"WINDOW half_width={width:.3f}; points={int(round(2*width/TARGET_SPACING))+1}; accepted={accepted}/13; slope={slope:.12e}; curvature={curvature:.12e}; r2={r2:.12f}; residual_max={np.max(np.abs(residual)):.12e}; second_diff_min={np.min(sec):.12e}; second_diff_max={np.max(sec):.12e}; local_positive_peaks_min={min(counts)}; local_positive_peaks_max={max(counts)}; peak_freq_min={min(freqs):.12e}; peak_freq_max={max(freqs):.12e}; boundary_margin_min={boundary_margin:.12e}; top2_gap_min={np.nanmin(margins):.12e}; top2_gap_max={np.nanmax(margins):.12e}; det_max={detmax:.3e}")
    base=rows[3]
    for row in rows:
        print(f"COMPARE width={row[0]:.3f}; curvature_diff_vs_0.16={abs(row[2]-base[2]):.12e}; slope_diff_vs_0.16={abs(row[1]-base[1]):.12e}; peak_band_overlap=[{row[5]:.12e},{row[6]:.12e}]")
    print("OK: spectral-window and competing-maxima audit completed.")
    print("LIMIT: finite-window scan at fixed frequency spacing and temporal step count; local peak counting does not certify all continuous extrema or physical resonance.")

if __name__=="__main__": main()
