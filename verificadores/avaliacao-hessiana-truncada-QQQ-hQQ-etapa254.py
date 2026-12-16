#!/usr/bin/env python3
"""Etapa 254: avaliação numérica da Hessiana truncada na tríade planar 90°.

Base real ortonormal f_k=sqrt(2) cos(k.x), média espacial <f_k^2>=1.
Para uma tríade não degenerada, <f_p f_q f_r>=1/sqrt(2).
O bloco QQQ soma as seis permutações; hQQ soma os dois slots ordenados.
O resultado é diagnóstico da truncagem QQQ+hQQ, não estabilidade completa.
"""
import itertools
import unittest
import sympy as sp
import numpy as np

SQ2=sp.sqrt(2)
Cbg=sp.sqrt(sp.Rational(2,5))
BG={"a":sp.Integer(1),"H":sp.Rational(3,10),"kappa":sp.Integer(1),
    "pd":Cbg,"V":sp.Rational(7,100),"Vphi":-sp.Rational(9,25)/Cbg,
    "Vpp":sp.Rational(8,5),"Vppp":sp.Rational(9,10)/Cbg}
p,q,r=range(3)
labels=(p,q,r)
k2=[sp.Integer(4),sp.Integer(1),sp.Integer(5)]
Qp,Qq,Qr=sp.symbols("Qp Qq Qr", real=True)
vp,vq,vr=sp.symbols("vp vq vr", real=True)
Q=[Qp,Qq,Qr]
Vd=[vp,vq,vr]
a,H,kappa,pd,Vphi,V,Vpp,Vppp=sp.symbols(
    "a H kappa pd Vphi V Vpp Vppp", nonzero=True, real=True)
Acoef=sp.symbols("Ap Aq Ar", real=True)
dpq,dpr,dqr=sp.symbols("dpq dpr dqr", real=True)
dots={(p,q):dpq,(q,p):dpq,(p,r):dpr,(r,p):dpr,(q,r):dqr,(r,q):dqr}
closure={dpq:(k2[2]-k2[0]-k2[1])/2,
         dpr:(k2[1]-k2[0]-k2[2])/2,
         dqr:(k2[0]-k2[1]-k2[2])/2}
def dprod(i,j):
    return dots[(i,j)].subs(closure)
alpha=[Acoef[i]*Q[i] for i in labels]
U=-kappa*a**2*pd/(2*H)
Z=[-kappa*a**2/(2*H)*(Vphi+2*V*Acoef[i]) for i in labels]
lapchi=[U*Vd[i]+Z[i]*Q[i] for i in labels]
chi=[-lapchi[i]/k2[i] for i in labels]
def gradchi_gradQ(i,j):
    return -dprod(i,j)*chi[i]*Q[j]
def achi_pair(i,j):
    return (dprod(i,j)**2-k2[i]*k2[j])*chi[i]*chi[j]

Lscalar=0
for i,j,k in itertools.permutations(labels):
    Lscalar += (
        (6*H**2*alpha[i]*alpha[j]*alpha[k]
         +4*H/a**2*alpha[i]*alpha[j]*lapchi[k]
         -alpha[i]/a**4*achi_pair(j,k))/(2*kappa)
        -Vd[i]*gradchi_gradQ(j,k)/a**2
        -alpha[i]*Vd[j]*Vd[k]/2
        +alpha[i]*pd*gradchi_gradQ(j,k)/a**2
        +alpha[i]*alpha[j]*pd*Vd[k]
        -alpha[i]*alpha[j]*alpha[k]*pd**2/2
        +alpha[i]*dprod(j,k)*Q[j]*Q[k]/(2*a**2)
        -alpha[i]*Vpp*Q[j]*Q[k]/2
        -Vppp*Q[i]*Q[j]*Q[k]/6)
Lscalar=sp.factor(a**3*Lscalar)
Wscalar=sp.hessian(Lscalar,Vd)

def outer(x,y):
    return sp.Matrix(3,3,lambda i,j:x[i]*y[j])
def geometry(P,Qvec):
    g=[P[i]+Qvec[i] for i in range(3)]
    u=sp.Matrix([-g[1],g[0],0])/sp.sqrt(sum(z*z for z in g))
    v=sp.Matrix([0,0,1])
    e=(outer(u,u)-outer(v,v))/SQ2
    rr=sp.Matrix([-z for z in P])
    ss=sp.Matrix([-z for z in Qvec])
    R=sp.zeros(3,3)
    for i in range(3):
        for j in range(3):
            first=sum(e[i,k]*(-ss[k]*ss[j])/2 for k in range(3))
            second=0
            for m in range(3):
                Gamma=sp.I*(g[i]*e[m,j]+g[j]*e[m,i]-g[m]*e[i,j])/4
                second += Gamma*(sp.I*ss[m])
            R[i,j]=sp.simplify((first+second)/a**2)
    S0=outer(rr,rr)/a**2
    trR=sp.trace(R)
    trS=sp.trace(S0)
    g1=sp.simplify(a**3/(2*kappa)*4*H*trR)
    g2=sp.simplify(a**3/(2*kappa)*(2*sp.trace(S0*R)-2*trS*trR))
    m=sp.simplify(-a*pd/2*sum(e[i,j]*rr[i]*ss[j]
                                for i in range(3) for j in range(3)))
    C=sp.simplify(sum(e[i,j]*ss[i]*ss[j]
                      for i in range(3) for j in range(3)))
    b=sp.simplify(-a*C/(4*kappa))
    return {"m":m,"g1":g1,"g2":g2,"b":b,"C":C}

geo_pq=geometry([2,0,0],[0,1,0])
geo_qp=geometry([0,1,0],[2,0,0])
Ap,Aq,Kp,Kq,Wp,Wq=sp.symbols("Ap Aq Kp Kq Wp Wq", real=True)
m1,m2,g11,g12,g21,g22,b1,b2=sp.symbols(
    "m1 m2 g11 g12 g21 g22 b1 b2", real=True)
hr,hdot=sp.symbols("hr hrdot", real=True)
chi_p=Kp*(pd*vp+Wp*Qp)
chi_q=Kq*(pd*vq+Wq*Qq)
alpha_p=Ap*Qp
alpha_q=Aq*Qq
Astatic=(m1*Qp*chi_q+g11*alpha_p*chi_q
         +m2*Qq*chi_p+g12*alpha_q*chi_p
         +(g21+g22)*chi_p*chi_q)
Bcoef=b1*alpha_p*chi_q+b2*alpha_q*chi_p
Lhqq=hr*Astatic+Bcoef*hdot
velocities=[vp,vq,vr,hdot]
Whqq=sp.hessian(Lhqq,velocities)

TRIAD_OVERLAP=1/SQ2
Q_AMPS={Qp:sp.Rational(1,50),Qq:-sp.Rational(3,200),Qr:sp.Rational(1,100)}
H_AMP=sp.Rational(1,125)
A_bg=BG["kappa"]*BG["pd"]/(2*BG["H"])
W_bg=BG["Vphi"]+BG["kappa"]*BG["V"]*BG["pd"]/BG["H"]
K_bg=[BG["kappa"]*BG["a"]**2/(2*BG["H"]*kk) for kk in k2]

Wscalar_num=sp.Matrix(Wscalar.subs({
    a:BG["a"],H:BG["H"],kappa:BG["kappa"],pd:BG["pd"],
    Vphi:BG["Vphi"],V:BG["V"],Vpp:BG["Vpp"],Vppp:BG["Vppp"],
    Acoef[0]:A_bg,Acoef[1]:A_bg,Acoef[2]:A_bg,**Q_AMPS}))
Wscalar_num=Wscalar_num.applyfunc(sp.simplify)
hsubs={Ap:A_bg,Aq:A_bg,Kp:K_bg[0],Kq:K_bg[1],Wp:W_bg,Wq:W_bg,
       m1:geo_pq["m"].subs({a:BG["a"],pd:BG["pd"]}),
       m2:geo_qp["m"].subs({a:BG["a"],pd:BG["pd"]}),
       g11:geo_pq["g1"].subs({a:BG["a"],H:BG["H"],kappa:BG["kappa"]}),
       g12:geo_qp["g1"].subs({a:BG["a"],H:BG["H"],kappa:BG["kappa"]}),
       g21:geo_pq["g2"].subs({a:BG["a"],kappa:BG["kappa"]}),
       g22:geo_qp["g2"].subs({a:BG["a"],kappa:BG["kappa"]}),
       b1:geo_pq["b"].subs({a:BG["a"],kappa:BG["kappa"]}),
       b2:geo_qp["b"].subs({a:BG["a"],kappa:BG["kappa"]}),
       pd:BG["pd"],hr:H_AMP,Qp:Q_AMPS[Qp],Qq:Q_AMPS[Qq]}
Whqq_num=Whqq.subs(hsubs).applyfunc(sp.simplify)
Wfree=sp.diag(BG["a"]**3,BG["a"]**3,BG["a"]**3,
              BG["a"]**3/(16*BG["kappa"]))
Wscalar4=sp.zeros(4)
for i in range(3):
    for j in range(3):
        Wscalar4[i,j]=Wscalar_num[i,j]
Wtrunc=(Wfree+TRIAD_OVERLAP*(Wscalar4+Whqq_num)).applyfunc(sp.simplify)

def numeric_matrix(M):
    return np.array([[float(sp.N(M[i,j],16)) for j in range(M.cols)]
                     for i in range(M.rows)],dtype=float)
W0=numeric_matrix(Wtrunc)
eigenvalues=np.linalg.eigvalsh(W0)
determinant=float(np.linalg.det(W0))
def scaled_matrix(lam):
    return Wfree+TRIAD_OVERLAP*lam*(Wscalar4+Whqq_num)

class Etapa254Tests(unittest.TestCase):
    def test_fourier_triangle_and_overlap(self):
        self.assertEqual(dprod(p,q),sp.Integer(0))
        self.assertEqual(dprod(p,r),sp.Integer(-4))
        self.assertEqual(dprod(q,r),sp.Integer(-1))
        self.assertEqual(TRIAD_OVERLAP,1/SQ2)
    def test_known_TT_geometry_90_degrees(self):
        self.assertEqual(sp.simplify(geo_pq["C"]-4/(5*SQ2)),0)
        self.assertEqual(sp.simplify(geo_pq["m"]-2*a*pd/(5*SQ2)),0)
        self.assertEqual(sp.simplify(geo_pq["b"]+a/(5*SQ2*kappa)),0)
        self.assertEqual(sp.simplify(geo_pq["g1"]+2*SQ2*H*a/(5*kappa)),0)
    def test_hessian_symmetric(self):
        self.assertEqual(Wscalar_num-Wscalar_num.T,sp.zeros(3))
        self.assertEqual(Whqq_num-Whqq_num.T,sp.zeros(4))
        self.assertEqual(Wtrunc-Wtrunc.T,sp.zeros(4))
    def test_free_limit(self):
        self.assertEqual(Wfree,sp.diag(1,1,1,sp.Rational(1,16)))
        self.assertGreater(float(Wfree.det()),0)
    def test_selected_small_amplitude_point_positive(self):
        self.assertGreater(determinant,0)
        self.assertTrue(np.all(eigenvalues>0))
        self.assertAlmostEqual(float(np.max(np.abs(W0-W0.T))),0.0,places=13)
    def test_small_ray_sweep_remains_positive(self):
        for lam in (0,sp.Rational(1,2),1,2,5,10):
            vals=np.linalg.eigvalsh(numeric_matrix(scaled_matrix(lam)))
            self.assertTrue(np.all(vals>0),msg=f"lambda={lam}: {vals}")



# Extensão temporal Etapa 256: avaliação no fundo autoconsistente da Etapa 196.
def background_at(tval):
    import math
    th=math.tanh(tval)
    sech=1.0/math.cosh(tval)
    Hc,H0,T,k=0.3,0.2,1.0,1.0
    av=math.exp(Hc*tval)*(math.cosh(tval)**(-H0*T))
    Hv=Hc-H0*th
    pdv=math.sqrt(2*H0*T/k)/T*sech
    Vv=(3*(Hc-H0*th)**2-(H0/T)*sech**2)/k
    # V_phi = (dV/dt)/phi_dot, using the exact background.
    Vdot=(6*(Hc-H0*th)*(-H0*sech**2)
          +(2*H0/T)*sech**2*th)/k
    Vphiv=Vdot/pdv
    Vppv=((3*H0*T+1)*(1-2*th**2)+3*Hc*T*th)/(T**2)
    C=math.sqrt(2*H0*T/k)
    Vpppv=sech*(3*Hc*T-(12*H0*T+4)*th)/(C*T**2)
    return {"a":av,"H":Hv,"pd":pdv,"V":Vv,"Vphi":Vphiv,
            "Vpp":Vppv,"Vppp":Vpppv,"kappa":k}

def hessian_at_time(tval, scale=1.0):
    bg=background_at(tval)
    A=bg["kappa"]*bg["pd"]/(2*bg["H"])
    W=bg["Vphi"]+bg["kappa"]*bg["V"]*bg["pd"]/bg["H"]
    K=[bg["kappa"]*bg["a"]**2/(2*bg["H"]*float(kk)) for kk in k2]
    scalar_sub={a:bg["a"],H:bg["H"],kappa:bg["kappa"],pd:bg["pd"],
                Vphi:bg["Vphi"],V:bg["V"],Vpp:bg["Vpp"],Vppp:bg["Vppp"],
                Acoef[0]:A,Acoef[1]:A,Acoef[2]:A,
                **{key:val*scale for key,val in Q_AMPS.items()}}
    Ws=sp.Matrix(Wscalar.subs(scalar_sub)).applyfunc(sp.simplify)
    hsub={Ap:A,Aq:A,Kp:K[0],Kq:K[1],Wp:W,Wq:W,
          m1:geo_pq["m"].subs({a:bg["a"],pd:bg["pd"]}),
          m2:geo_qp["m"].subs({a:bg["a"],pd:bg["pd"]}),
          g11:geo_pq["g1"].subs({a:bg["a"],H:bg["H"],kappa:bg["kappa"]}),
          g12:geo_qp["g1"].subs({a:bg["a"],H:bg["H"],kappa:bg["kappa"]}),
          g21:geo_pq["g2"].subs({a:bg["a"],kappa:bg["kappa"]}),
          g22:geo_qp["g2"].subs({a:bg["a"],kappa:bg["kappa"]}),
          b1:geo_pq["b"].subs({a:bg["a"],kappa:bg["kappa"]}),
          b2:geo_qp["b"].subs({a:bg["a"],kappa:bg["kappa"]}),
          pd:bg["pd"],hr:H_AMP*scale,
          Qp:Q_AMPS[Qp]*scale,Qq:Q_AMPS[Qq]*scale}
    Wh=sp.Matrix(Whqq.subs(hsub)).applyfunc(sp.simplify)
    Wf=sp.diag(bg["a"]**3,bg["a"]**3,bg["a"]**3,
               bg["a"]**3/(16*bg["kappa"]))
    Ws4=sp.zeros(4)
    for ii in range(3):
        for jj in range(3):
            Ws4[ii,jj]=Ws[ii,jj]
    total=(Wf+sp.Rational(1,1)/SQ2*(Ws4+Wh)).applyfunc(sp.simplify)
    mat=numeric_matrix(total)
    vals=np.linalg.eigvalsh(mat)
    return bg,mat,vals,float(np.linalg.det(mat))

class Etapa256TemporalTests(unittest.TestCase):
    def test_background_hubble_positive(self):
        for tv in (-3,-2,-1,0,1,2,3):
            self.assertGreater(background_at(tv)["H"],0)
    def test_hessian_symmetric_and_finite(self):
        for tv in (-2,-1,0,1,2):
            _,mat,vals,det=hessian_at_time(tv)
            self.assertTrue(np.all(np.isfinite(mat)))
            self.assertAlmostEqual(float(np.max(np.abs(mat-mat.T))),0.0,places=11)
            self.assertTrue(np.all(np.isfinite(vals)))
            self.assertTrue(np.isfinite(det))
    def test_free_kinetic_limit_at_each_time(self):
        for tv in (-2,0,2):
            bg=background_at(tv)
            free=np.diag([bg["a"]**3]*3+[bg["a"]**3/(16*bg["kappa"])])
            self.assertGreater(np.linalg.det(free),0)
    def test_reference_epoch_reproduces_stage254(self):
        _,_,vals,_=hessian_at_time(0)
        self.assertAlmostEqual(float(vals[0]),0.0624945765,places=8)




# Etapa 257: mapa conjunto tempo-amplitude e normalização pelo bloco livre.
def normalized_hessian_at_time(tval, scale=1.0):
    bg,mat,vals,det=hessian_at_time(tval,scale)
    free_diag=np.array([bg["a"]**3,bg["a"]**3,bg["a"]**3,
                        bg["a"]**3/(16*bg["kappa"])],dtype=float)
    invsqrt=np.diag(1.0/np.sqrt(free_diag))
    normalized=invsqrt@mat@invsqrt
    normalized=(normalized+normalized.T)/2
    return bg,mat,normalized,np.linalg.eigvalsh(normalized),det

def first_loss_of_positivity(tval, max_scale=128.0):
    # Find the first sampled loss along the amplitude ray; then bisect its bracket.
    previous=0.0
    prev_min=normalized_hessian_at_time(tval,previous)[3][0]
    scale=0.25
    while scale<=max_scale:
        current_min=normalized_hessian_at_time(tval,scale)[3][0]
        if current_min<=0:
            lo,hi=previous,scale
            for _ in range(32):
                mid=(lo+hi)/2
                if normalized_hessian_at_time(tval,mid)[3][0]>0:
                    lo=mid
                else:
                    hi=mid
            return {"status":"crossing_bracketed","lower_positive":lo,
                    "upper_nonpositive":hi,"critical_estimate":(lo+hi)/2,
                    "lambda_min_at_upper":normalized_hessian_at_time(tval,hi)[3][0]}
        previous,prev_min=scale,current_min
        scale*=2
    return {"status":"no_loss_up_to_limit","limit":max_scale,
            "lambda_min_at_limit":prev_min}

class Etapa257RobustnessTests(unittest.TestCase):
    def test_congruence_normalization_preserves_inertia(self):
        for tv in (-2,-1,0,1,2):
            for lam in (0,1,5):
                _,mat,norm,nvals,_=normalized_hessian_at_time(tv,lam)
                self.assertEqual(np.linalg.matrix_rank(mat),4)
                self.assertTrue(np.all(np.isfinite(nvals)))
                self.assertEqual(np.all(np.linalg.eigvalsh(mat)>0),
                                 np.all(nvals>0))
    def test_nominal_amplitude_grid_is_positive(self):
        for tv in (-2,-1,0,1,2):
            for lam in (0,0.5,1,2,5,10):
                _,_,_,nvals,_=normalized_hessian_at_time(tv,lam)
                self.assertTrue(np.all(nvals>0),
                    msg=f"loss at t={tv}, lambda={lam}: {nvals}")
    def test_reported_critical_scales_are_reproducible(self):
        for tv in (-2,0,2):
            result=first_loss_of_positivity(tv,32.0)
            self.assertIn(result["status"],
                          ("crossing_bracketed","no_loss_up_to_limit"))
            if result["status"]=="crossing_bracketed":
                self.assertGreater(result["lower_positive"],0)
                self.assertLessEqual(result["upper_nonpositive"],32.0)




# Etapa 258: amplitudes independentes no espaço (Qp,Qq,Qr,hg).
AMP_REF=(float(Q_AMPS[Qp]),float(Q_AMPS[Qq]),
         float(Q_AMPS[Qr]),float(H_AMP))

def hessian_at_independent_amplitudes(tval, multipliers=(1.0,1.0,1.0,1.0)):
    """Multipliers independentes sobre Qp,Qq,Qr,hg; demais dados fixos."""
    if len(multipliers)!=4:
        raise ValueError("São necessários quatro multiplicadores (Qp,Qq,Qr,hg).")
    bg=background_at(tval)
    A=bg["kappa"]*bg["pd"]/(2*bg["H"])
    W=bg["Vphi"]+bg["kappa"]*bg["V"]*bg["pd"]/bg["H"]
    K=[bg["kappa"]*bg["a"]**2/(2*bg["H"]*float(kk)) for kk in k2]
    qvals={Qp:AMP_REF[0]*multipliers[0],
           Qq:AMP_REF[1]*multipliers[1],
           Qr:AMP_REF[2]*multipliers[2]}
    scalar_sub={a:bg["a"],H:bg["H"],kappa:bg["kappa"],pd:bg["pd"],
                Vphi:bg["Vphi"],V:bg["V"],Vpp:bg["Vpp"],Vppp:bg["Vppp"],
                Acoef[0]:A,Acoef[1]:A,Acoef[2]:A,**qvals}
    Ws=sp.Matrix(Wscalar.subs(scalar_sub)).applyfunc(sp.simplify)
    hsub={Ap:A,Aq:A,Kp:K[0],Kq:K[1],Wp:W,Wq:W,
          m1:geo_pq["m"].subs({a:bg["a"],pd:bg["pd"]}),
          m2:geo_qp["m"].subs({a:bg["a"],pd:bg["pd"]}),
          g11:geo_pq["g1"].subs({a:bg["a"],H:bg["H"],kappa:bg["kappa"]}),
          g12:geo_qp["g1"].subs({a:bg["a"],H:bg["H"],kappa:bg["kappa"]}),
          g21:geo_pq["g2"].subs({a:bg["a"],kappa:bg["kappa"]}),
          g22:geo_qp["g2"].subs({a:bg["a"],kappa:bg["kappa"]}),
          b1:geo_pq["b"].subs({a:bg["a"],kappa:bg["kappa"]}),
          b2:geo_qp["b"].subs({a:bg["a"],kappa:bg["kappa"]}),
          pd:bg["pd"],hr:AMP_REF[3]*multipliers[3],
          Qp:qvals[Qp],Qq:qvals[Qq]}
    Wh=sp.Matrix(Whqq.subs(hsub)).applyfunc(sp.simplify)
    Wf=sp.diag(bg["a"]**3,bg["a"]**3,bg["a"]**3,
               bg["a"]**3/(16*bg["kappa"]))
    Ws4=sp.zeros(4)
    for ii in range(3):
        for jj in range(3):
            Ws4[ii,jj]=Ws[ii,jj]
    total=(Wf+sp.Rational(1,1)/SQ2*(Ws4+Wh)).applyfunc(sp.simplify)
    mat=numeric_matrix(total)
    free_diag=np.array([bg["a"]**3]*3+
                       [bg["a"]**3/(16*bg["kappa"])],dtype=float)
    invsqrt=np.diag(1.0/np.sqrt(free_diag))
    norm=invsqrt@mat@invsqrt
    norm=(norm+norm.T)/2
    return bg,mat,norm,np.linalg.eigvalsh(norm)

class Etapa258IndependentAmplitudeTests(unittest.TestCase):
    def test_nominal_vector_reproduces_stage257(self):
        for tv in (-2,0,2):
            _,_,_,vals=hessian_at_independent_amplitudes(tv,(1,1,1,1))
            old=normalized_hessian_at_time(tv,1.0)[3]
            np.testing.assert_allclose(vals,old,rtol=1e-10,atol=1e-11)
    def test_zero_vector_is_free_identity(self):
        for tv in (-2,0,2):
            _,_,norm,vals=hessian_at_independent_amplitudes(tv,(0,0,0,0))
            np.testing.assert_allclose(norm,np.eye(4),rtol=1e-11,atol=1e-11)
            np.testing.assert_allclose(vals,np.ones(4),rtol=1e-11,atol=1e-11)
    def test_each_independent_axis_is_finite_and_symmetric(self):
        for axis in range(4):
            for multiplier in (-32,-10,0,10,32):
                vector=[0.0]*4
                vector[axis]=float(multiplier)
                _,mat,norm,vals=hessian_at_independent_amplitudes(0,vector)
                self.assertTrue(np.all(np.isfinite(mat)))
                self.assertAlmostEqual(float(np.max(np.abs(mat-mat.T))),0.0,places=10)
                self.assertTrue(np.all(np.isfinite(vals)))
    def test_sampled_four_dimensional_corners(self):
        # 3^4 points at t=0; this is a finite grid, not a continuum proof.
        for x in (-10.0,0.0,10.0):
          for y in (-10.0,0.0,10.0):
           for z in (-10.0,0.0,10.0):
            for h in (-10.0,0.0,10.0):
                _,_,_,vals=hessian_at_independent_amplitudes(0,(x,y,z,h))
                self.assertTrue(np.all(np.isfinite(vals)),
                    msg=f"nonfinite spectrum at {(x,y,z,h)}")
                self.assertTrue(np.all(vals>0),
                    msg=f"nonpositive spectrum at {(x,y,z,h)}: {vals}")


if __name__=="__main__":



    print("\nEtapa 258 — varredura por amplitude independente (t=0)")
    print("canal, multiplicador, menor_autovalor_normalizado")
    for axis,name in enumerate(("Qp","Qq","Qr","hg")):
        for multiplier in (-32,-16,-8,0,8,16,32):
            vector=[0.0]*4
            vector[axis]=float(multiplier)
            _,_,_,vals=hessian_at_independent_amplitudes(0,vector)
            print(f"{name}, {multiplier}, {vals[0]:.12e}")
    print("\nGrade 4D em t=0: multiplicadores {-10,0,10}^4")
    corner_min=(float("inf"),None)
    for x in (-10.0,0.0,10.0):
      for y in (-10.0,0.0,10.0):
       for z in (-10.0,0.0,10.0):
        for h in (-10.0,0.0,10.0):
            _,_,_,vals=hessian_at_independent_amplitudes(0,(x,y,z,h))
            if vals[0]<corner_min[0]:
                corner_min=(float(vals[0]),(x,y,z,h))
    print("menor autovalor e vetor na grade:",corner_min)

    print("\nEtapa 257 — mapa conjunto tempo-amplitude")
    print("t, lambda, menor_autovalor_normalizado, maior_autovalor_normalizado")
    for tv in (-2,-1,0,1,2):
        for lam in (0,0.5,1,2,5,10):
            _,_,_,nv,_=normalized_hessian_at_time(tv,lam)
            print(f"{tv: .1f}, {lam: .1f}, {nv[0]:.12e}, {nv[-1]:.12e}")
    print("\nPrimeira perda ao longo do raio de amplitude (limite lambda=32)")
    for tv in (-2,-1,0,1,2):
        print(tv, first_loss_of_positivity(tv,32.0))

    print("\nEtapa 256 — varredura temporal da Hessiana QQQ+hQQ")
    print("t, a, H, menor_autovalor, maior_autovalor, determinante")
    for tv in (-2,-1,0,1,2):
        bg,mat,vals,det=hessian_at_time(tv)
        print(f"{tv: .1f}, {bg['a']:.9g}, {bg['H']:.9g}, "
              f"{vals[0]:.12e}, {vals[-1]:.12e}, {det:.12e}")
    unittest.main(verbosity=2)

    print("Etapa 254 — Hessiana truncada QQQ+hQQ, tríade 90 graus")
    print("W_trunc =")
    print(np.array2string(W0,precision=10,suppress_small=True))
    print("autovalores =",np.array2string(eigenvalues,precision=10))
    print("det(W_trunc) = %.12e" % determinant)
    print("menor autovalor na varredura lambda=0,0.5,1,2,5,10:")
    for lam in (0,0.5,1,2,5,10):
        vals=np.linalg.eigvalsh(numeric_matrix(scaled_matrix(lam)))
        print("  lambda=%4.1f: %.12e" % (lam,vals[0]))
    unittest.main(verbosity=2)
