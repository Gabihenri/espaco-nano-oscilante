"""Etapa 125 — dependência EFT do numerador na curva de polos."""
import mpmath as mp
mp.mp.dps = 70
a,b=1/mp.sqrt(3),mp.mpf(4)/5
P,Q=mp.mpf(1),mp.mpf('0.7')
Aref=mp.mpf('2.00300523421579323512464234748')
Bref=mp.mpf('0.974675154314419418314641461631')

def dot(x,z): return sum(x[i]*z[i] for i in range(3))
def outer(x,z): return mp.matrix([[x[i]*z[j] for j in range(3)] for i in range(3)])
def trace(M): return sum(M[i,i] for i in range(3))
def vertex3(waves,c1,c2):
    total=0
    for i in range(3):
        j,k=[n for n in range(3) if n!=i]
        ki,wi,ei=waves[i]; kj,wj,ej=waves[j]; kk,wk,ek=waves[k]
        A=1j*(outer(ki,ei)+outer(ei,ki))
        D=(wj*wk-dot(kj,kk))*(outer(ej,ek)+outer(ek,ej))
        total += 2*c1*trace(A)*trace(D)+2*c2*trace(A*D)
    return total

def lam_on_pole(delta):
    lam0=(a*(P+Q)-b*(P-Q))/(Q*(a+b))
    def f(lam):
        rx=-P+(1-lam)*Q*mp.cos(delta)
        ry=(1-lam)*Q*mp.sin(delta)
        return b*mp.sqrt(rx*rx+ry*ry)+a*lam*Q-a*(P+Q)
    return mp.findroot(f,(lam0,lam0+mp.mpf('1e-10')))

def vertices(delta,c1,c2):
    lam=lam_on_pole(delta)
    q=mp.matrix([Q*mp.cos(delta),Q*mp.sin(delta),0])
    s=lam*q
    p=mp.matrix([-P,0,0]); r=p+q-s
    kmr,kms=-r,-s
    qi=q-s
    om=b*mp.sqrt(dot(r,r))-a*P
    nr,ns,nqi=mp.sqrt(dot(r,r)),mp.sqrt(dot(s,s)),mp.sqrt(dot(qi,qi))
    e0=mp.matrix([-1,0,0])
    e1=mp.matrix([mp.cos(delta),mp.sin(delta),0])
    e2=mp.matrix([-kmr[1]/nr,kmr[0]/nr,0])
    e3=s/ns
    eint=qi/nqi
    left=[(p,a*P,e0),(kmr,-b*nr,e2),(qi,om,eint)]
    right=[(q,a*Q,e1),(kms,-a*ns,e3),(-qi,-om,eint)]
    return vertex3(left,c1,c2),vertex3(right,c1,c2)

def coefficients():
    vl1=mp.diff(lambda d:vertices(d,1,0)[0],0)
    vl2=mp.diff(lambda d:vertices(d,0,1)[0],0)
    vr1=vertices(0,1,0)[1]
    vr2=vertices(0,0,1)[1]
    return vl1,vl2,vr1,vr2

vl1,vl2,vr1,vr2=coefficients()
assert abs(vl1-vl2)<mp.mpf('1e-55')
assert abs(vr1-vr2)<mp.mpf('1e-55')
A=abs(mp.im(vl1)); B=abs(mp.im(vr1))
assert abs(A-Aref)<mp.mpf('1e-25')
assert abs(B-Bref)<mp.mpf('1e-25')

rt3=mp.sqrt(3)
g=rt3*(3*b*b-1)**2/(36*rt3*b*b+96*b-12*rt3)
pstar=(-mp.mpf(7102049903018285349)
       +mp.mpf(93113590594547204800)*rt3)/mp.mpf(23376442270682068725300)
c1base,c2base=g,-g+pstar
def predicted(c1,c2):
    return -A*B*(c1+c2)**2
def measured_derivative(c1,c2):
    return mp.diff(lambda d: mp.fprod(vertices(d,c1,c2)),0)

# Verify the quadratic dependence and several independent EFT perturbations.
samples=[
 ("base",c1base,c2base),
 ("c1 +1%",c1base*mp.mpf('1.01'),c2base),
 ("c1 -1%",c1base*mp.mpf('.99'),c2base),
 ("c2 +1%",c1base,c2base*mp.mpf('1.01')),
 ("c2 -1%",c1base,c2base*mp.mpf('.99')),
 ("both +10%",c1base*mp.mpf('1.1'),c2base*mp.mpf('1.1')),
]
for label,c1,c2 in samples:
    pred=predicted(c1,c2)
    # Product derivative = VL'(0)*VR(0), since VL(0)=0.
    vl0p=mp.diff(lambda d:vertices(d,c1,c2)[0],0)
    vr0=vertices(0,c1,c2)[1]
    measured=vl0p*vr0
    assert abs(measured-pred)<mp.mpf('1e-45')
    print(label, "c1+c2=",mp.nstr(c1+c2,20),
          "N'=",mp.nstr(measured,28))
# Exact cancellation locus of this leading coefficient.
assert abs(predicted(mp.mpf('0.2'),mp.mpf('-0.2')))<mp.mpf('1e-65')
print("VL'(0)/( -i*(c1+c2)) =",mp.nstr(A,40))
print("VR(0)/( -i*(c1+c2)) =",mp.nstr(B,40))
print("N'(0) = -A*B*(c1+c2)^2 for this kinematics and polarization.")
print("PASS: EFT dependence and perturbative stability checked.")
