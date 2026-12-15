#!/usr/bin/env python3
"""Etapa 196: auditoria algébrica da ação cúbica escalar ADM em gauge plana."""
import math
import random
import unittest

HC, H0, T, KAPPA, A0 = 0.3, 0.2, 1.0, 1.0, 1.0
C = math.sqrt(2.0*H0*T/KAPPA)

def background(t):
    z=math.tanh(t/T); sech=1.0/math.cosh(t/T)
    H=HC-H0*z
    a=A0*math.exp(HC*t-H0*T*math.log(math.cosh(t/T)))
    phi=C*math.asin(z); pd=C/T*sech; u=phi/C
    V=(3*(HC-H0*math.sin(u))**2-(H0/T)*math.cos(u)**2)/KAPPA
    Vp=(-6*H0*(HC-H0*math.sin(u))*math.cos(u)+2*H0/T*math.cos(u)*math.sin(u))/(KAPPA*C)
    Vpp=((3*H0*T+1)*(1-2*z*z)+3*HC*T*z)/T**2
    Vppp=sech/(C*T*T)*(3*HC*T-(12*H0*T+4)*z)
    return H,a,phi,pd,V,Vp,Vpp,Vppp,z,sech

def poly_mul(x,y):
    return [sum(x[j]*y[i-j] for j in range(i+1)) for i in range(4)]

def poly_scale(x,c):
    return [c*v for v in x]

def poly_inv(x):
    y=[1.0/x[0],0.0,0.0,0.0]
    for n in range(1,4):
        y[n]=-sum(x[k]*y[n-k] for k in range(1,n+1))/x[0]
    return y

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def cubic_density_formula(t,q,qdot,gradq,gradchi,hesschi):
    H,a,phi,pd,V,Vp,Vpp,Vppp,_,_=background(t)
    alpha=KAPPA*pd*q/(2*H)
    lap=sum(hesschi[i][i] for i in range(3))
    lapchi=-KAPPA*a*a/(2*H)*(pd*qdot+Vp*q+2*V*alpha)
    A=sum(hesschi[i][j]**2 for i in range(3) for j in range(3))-lap*lap
    return a**3*((6*H*H*alpha**3+4*H*alpha**2*lapchi/a**2-alpha*A/a**4)/(2*KAPPA)
      -qdot*dot(gradchi,gradq)/a**2-alpha*qdot*qdot/2
      +alpha*pd*dot(gradchi,gradq)/a**2+alpha**2*pd*qdot-alpha**3*pd*pd/2
      -alpha*dot(gradq,gradq)/(2*a**2)-alpha*Vpp*q*q/2-Vppp*q**3/6)

def cubic_density_from_adm(t,q,qdot,gradq,gradchi,hesschi):
    H,a,phi,pd,V,Vp,Vpp,Vppp,_,_=background(t)
    alpha=KAPPA*pd*q/(2*H)
    lap=sum(hesschi[i][i] for i in range(3))
    lapchi=-KAPPA*a*a/(2*H)*(pd*qdot+Vp*q+2*V*alpha)
    hess_sq=sum(hesschi[i][j]**2 for i in range(3) for j in range(3))
    A=hess_sq-lap*lap
    Ninv=poly_inv([1.0,alpha,0.0,0.0])
    E=[-6*H*H,4*H*lapchi/a**2,A/a**4,0.0]
    grav=poly_scale(poly_mul(Ninv,E),1/(2*KAPPA))
    D=[pd,qdot,-dot(gradchi,gradq)/a**2,0.0]
    kinetic=poly_scale(poly_mul(Ninv,poly_mul(D,D)),0.5)
    matter=[V,Vp*q,0.5*Vpp*q*q+dot(gradq,gradq)/(2*a*a),Vppp*q**3/6]
    potential=poly_scale(poly_mul([1.0,alpha,0.0,0.0],matter),-1.0)
    return a**3*(grav[3]+kinetic[3]+potential[3])

def constraints_residuals(t,q,qdot):
    H,a,phi,pd,V,Vp,Vpp,Vppp,_,_=background(t)
    alpha=KAPPA*pd*q/(2*H)
    lapchi=-KAPPA*a*a/(2*H)*(pd*qdot+Vp*q+2*V*alpha)
    momentum=2*H*alpha-KAPPA*pd*q
    ham=-4*H*lapchi/a**2-12*H*H*alpha-2*KAPPA*(pd*qdot-alpha*pd*pd+Vp*q)
    return momentum,ham

class CubicADMTests(unittest.TestCase):
    def test_background_equations(self):
        for t in (-3,-1,0,1,3):
            H,a,phi,pd,V,*_=background(t)
            self.assertAlmostEqual(3*H*H,KAPPA*(0.5*pd*pd+V),places=12)
            self.assertAlmostEqual(pd*pd,2*H0/(KAPPA*T)*(1-math.tanh(t/T)**2),places=12)
            self.assertGreater(H,0); self.assertGreater(a,0)

    def test_linear_constraints(self):
        for t in (-2,-0.5,0,1,3):
            for q,qdot in ((0.03,-0.02),(-0.1,0.07),(0.2,0.11)):
                mom,ham=constraints_residuals(t,q,qdot)
                self.assertAlmostEqual(mom,0.0,delta=1e-13)
                self.assertAlmostEqual(ham,0.0,delta=2e-13)

    def test_cubic_action_matches_full_adm_series(self):
        rng=random.Random(196)
        for _ in range(40):
            t=rng.choice((-2.0,-0.7,0.0,0.8,2.0))
            q=rng.uniform(-0.2,0.2); qdot=rng.uniform(-0.3,0.3)
            gradq=[rng.uniform(-0.4,0.4) for _ in range(3)]
            gradchi=[rng.uniform(-0.3,0.3) for _ in range(3)]
            hess=[[rng.uniform(-0.3,0.3) for _ in range(3)] for _ in range(3)]
            for i in range(3):
                for j in range(i): hess[i][j]=hess[j][i]
            direct=cubic_density_formula(t,q,qdot,gradq,gradchi,hess)
            expanded=cubic_density_from_adm(t,q,qdot,gradq,gradchi,hess)
            self.assertAlmostEqual(direct,expanded,delta=2e-12)

    def test_vthird_finite_difference(self):
        for t in (-2,-1,0,1,2):
            H,a,phi,pd,V,Vp,Vpp,Vppp,*_=background(t)
            step=1e-3*C
            def potential(x):
                u=x/C
                return (3*(HC-H0*math.sin(u))**2-(H0/T)*math.cos(u)**2)/KAPPA
            numeric=(potential(phi+2*step)-2*potential(phi+step)+2*potential(phi-step)-potential(phi-2*step))/(2*step**3)
            self.assertAlmostEqual(Vppp,numeric,delta=1e-5)

if __name__ == "__main__":
    print("Etapa 196 — testes da ação cúbica escalar ADM")
    unittest.main(verbosity=2)
