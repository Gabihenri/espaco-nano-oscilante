#!/usr/bin/env python3
"""Etapa 198: acoplamento escalar ADM em uma malha espacial 2D."""
import math
import unittest
import numpy as np

HC,H0,T,KAPPA,A0=.3,.2,1.,1.,1.
C0=math.sqrt(2*H0*T/KAPPA)
NGRID=24
AMP=1e-3
HFD=1e-4
COORD=2*np.pi*np.arange(NGRID)/NGRID
X,Y=np.meshgrid(COORD,COORD,indexing="ij")
KN=np.fft.fftfreq(NGRID,1/NGRID)
KX,KY=np.meshgrid(KN,KN,indexing="ij")
K2=KX*KX+KY*KY

def bg(t):
    z=math.tanh(t); s=1/math.cosh(t)
    H=HC-H0*z
    a=A0*math.exp(HC*t-H0*math.log(math.cosh(t)))
    pd=C0*s
    V=(3*(HC-H0*z)**2-H0*s*s)/KAPPA
    Vp=(-6*H0*(HC-H0*z)*s+2*H0*s*z)/(KAPPA*C0)
    Vpp=((3*H0+1)*(1-2*z*z)+3*HC*z)
    Vppp=s/C0*(3*HC-(12*H0+4)*z)
    return H,a,pd,V,Vp,Vpp,Vppp

def deriv(f,axis):
    F=np.fft.fftn(f)
    wave=KX if axis==0 else KY
    return np.fft.ifftn(1j*wave*F).real

def inverse_laplacian(source):
    F=np.fft.fftn(source)
    G=np.zeros_like(F,dtype=complex)
    nz=K2!=0
    G[nz]=-F[nz]/K2[nz]
    return np.fft.ifftn(G).real

def cubic_components(t,A,B,C,Ad,Bd,Cd,k1,k2):
    H,a,pd,V,Vp,Vpp,Vppp=bg(t)
    k3=(k1[0]+k2[0],k1[1]+k2[1])
    q=(A*np.cos(k1[0]*X+k1[1]*Y)
       +B*np.cos(k2[0]*X+k2[1]*Y)
       +C*np.cos(k3[0]*X+k3[1]*Y))
    qd=(Ad*np.cos(k1[0]*X+k1[1]*Y)
        +Bd*np.cos(k2[0]*X+k2[1]*Y)
        +Cd*np.cos(k3[0]*X+k3[1]*Y))
    alpha=KAPPA*pd*q/(2*H)
    lapchi=-KAPPA*a*a/(2*H)*(pd*qd+Vp*q+2*V*alpha)
    chi=inverse_laplacian(lapchi)
    gradchi=[deriv(chi,i) for i in (0,1)]
    gradq=[deriv(q,i) for i in (0,1)]
    F=np.fft.fftn(chi)
    hess=[[np.fft.ifftn(-ki*kj*F).real for kj in (KX,KY)]
          for ki in (KX,KY)]
    shear=sum(hess[i][j]**2 for i in range(2) for j in range(2))-lapchi**2
    dotgcgq=sum(gradchi[i]*gradq[i] for i in range(2))
    gradq2=sum(g*g for g in gradq)
    terms=[
      3*H*H*alpha**3/KAPPA,
      2*H*alpha**2*lapchi/(KAPPA*a*a),
      -alpha*shear/(2*KAPPA*a**4),
      -qd*dotgcgq/a**2,
      -alpha*qd**2/2,
      alpha*pd*dotgcgq/a**2,
      alpha**2*pd*qd,
      -alpha**3*pd**2/2,
      -alpha*gradq2/(2*a*a),
      -alpha*Vpp*q*q/2,
      -Vppp*q**3/6
    ]
    return np.array([a**3*np.mean(term) for term in terms])

def linear_rhs(t,y,k):
    H,a,pd,V,Vp,Vpp,Vppp=bg(t)
    return np.array([y[1],-3*H*y[1]-(k*k/a**2+Vpp)*y[0]])

def linear_mode(k,dt):
    ts=np.arange(-3,3+dt/2,dt)
    ys=np.zeros((len(ts),2)); ys[0]=[AMP,0.]
    for i,t in enumerate(ts[:-1]):
        h=dt; y=ys[i]
        z1=linear_rhs(t,y,k); z2=linear_rhs(t+h/2,y+h*z1/2,k)
        z3=linear_rhs(t+h/2,y+h*z2/2,k); z4=linear_rhs(t+h,y+h*z3,k)
        ys[i+1]=y+h*(z1+2*z2+2*z3+z4)/6
    return ts,ys

def run_triad(k1,k2,dt=.02):
    k3=(k1[0]+k2[0],k1[1]+k2[1])
    ts,m1=linear_mode(math.hypot(*k1),dt)
    _,m2=linear_mode(math.hypot(*k2),dt)
    n=len(ts); dL=np.zeros((n,11)); p=np.zeros((n,11))
    for i,t in enumerate(ts):
        lp=cubic_components(t,m1[i,0],m2[i,0],HFD,m1[i,1],m2[i,1],0,k1,k2)
        lm=cubic_components(t,m1[i,0],m2[i,0],-HFD,m1[i,1],m2[i,1],0,k1,k2)
        dL[i]=(lp-lm)/(2*HFD)
        lp=cubic_components(t,m1[i,0],m2[i,0],0,m1[i,1],m2[i,1],HFD,k1,k2)
        lm=cubic_components(t,m1[i,0],m2[i,0],0,m1[i,1],m2[i,1],-HFD,k1,k2)
        p[i]=(lp-lm)/(2*HFD)
    E=np.gradient(p,ts,axis=0,edge_order=2)-dL
    Etot=E.sum(axis=1); Epot=E[:,10]; Eshear=E[:,2]
    Eother=Etot-Epot-Eshear
    j=int(np.argmax(np.abs(Etot)))
    force=-2*Etot/np.array([bg(t)[1]**3 for t in ts])
    response=np.zeros((n,2)); kmag=math.hypot(*k3)
    def rhs(t,y,f):
        H,a,pd,V,Vp,Vpp,Vppp=bg(t)
        return np.array([y[1],-3*H*y[1]-(kmag**2/a**2+Vpp)*y[0]+f])
    for i,t in enumerate(ts[:-1]):
        h=ts[i+1]-t; f0,f1=force[i],force[i+1]; fm=(f0+f1)/2
        y=response[i]; z1=rhs(t,y,f0); z2=rhs(t+h/2,y+h*z1/2,fm)
        z3=rhs(t+h/2,y+h*z2/2,fm); z4=rhs(t+h,y+h*z3,f1)
        response[i+1]=y+h*(z1+2*z2+2*z3+z4)/6
    parent=max(np.max(np.abs(m1[:,0])),np.max(np.abs(m2[:,0])))
    angle=math.degrees(math.acos(np.dot(k1,k2)/(math.hypot(*k1)*math.hypot(*k2))))
    return dict(angle=angle,k1=k1,k2=k2,k3=k3,ts=ts,E=Etot,
      peak_t=float(ts[j]),peak_E=float(Etot[j]),peak_pot=float(Epot[j]),
      peak_shear=float(Eshear[j]),peak_other=float(Eother[j]),
      max_response=float(np.max(np.abs(response[:,0]))),
      response_ratio=float(np.max(np.abs(response[:,0]))/parent),
      response=response)

class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r90=run_triad((2,0),(0,1),.02)
        cls.r45=run_triad((2,0),(1,1),.02)
    def test_poisson_inverse_and_zero_mode(self):
        src=np.cos(2*X)+.3*np.cos(X+Y)
        chi=inverse_laplacian(src)
        recovered=np.fft.ifftn(-K2*np.fft.fftn(chi)).real
        self.assertLess(np.max(np.abs(recovered-src)),1e-12)
        self.assertAlmostEqual(float(np.mean(chi)),0.,places=13)
    def test_shear_vanishes_for_collinear_and_survives_noncollinear(self):
        col=cubic_components(.4,7e-4,9e-4,1e-4,0,0,0,(2,0),(2,0))[2]
        non=cubic_components(.4,7e-4,9e-4,1e-4,0,0,0,(2,0),(0,1))[2]
        self.assertLess(abs(col),1e-18)
        self.assertGreater(abs(non),1e-12)
    def test_potential_triad_projection(self):
        t=.4; a=bg(t)[1]; vppp=bg(t)[6]; A,B=7e-4,9e-4; h=HFD
        def potential(C):
            q=A*np.cos(2*X)+B*np.cos(Y)+C*np.cos(2*X+Y)
            return -a**3*vppp*np.mean(q**3)/6
        num=(potential(h)-potential(-h))/(2*h)
        self.assertAlmostEqual(num,-a**3*vppp*A*B/4,delta=2e-12)
    def test_angle_changes_the_mode_coupling(self):
        self.assertNotEqual(self.r90["peak_E"],self.r45["peak_E"])
        self.assertAlmostEqual(self.r90["angle"],90.,places=10)
        self.assertAlmostEqual(self.r45["angle"],45.,places=10)
    def test_response_finite_and_perturbative(self):
        for r in (self.r90,self.r45):
            self.assertTrue(np.isfinite(r["max_response"]))
            self.assertGreater(r["max_response"],0)
            self.assertLess(r["response_ratio"],1e-2)
    def test_temporal_convergence(self):
        fine=run_triad((2,0),(0,1),.01); coarse=self.r90
        for key in ("peak_E","max_response"):
            rel=abs(fine[key]-coarse[key])/abs(fine[key])
            self.assertLess(rel,2e-3)

if __name__=="__main__":
    for r in (run_triad((2,0),(0,1),.02),run_triad((2,0),(1,1),.02)):
        print(f"angulo={r['angle']:.1f} deg; k1={r['k1']}; k2={r['k2']}; k3={r['k3']}")
        print(f"pico t={r['peak_t']:+.3f}; E={r['peak_E']:+.8e}")
        print(f"potencial={r['peak_pot']:+.8e}; cisalhamento={r['peak_shear']:+.8e}; demais ADM={r['peak_other']:+.8e}")
        print(f"max |Q3(2)|={r['max_response']:.8e}; razao pais={r['response_ratio']:.8e}")
    unittest.main(verbosity=2)
