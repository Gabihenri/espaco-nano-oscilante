#!/usr/bin/env python3
"""Etapa 255 — auditoria exata da dependência em polarização TT.

Recalcula por contrações matriciais os coeficientes ADM m,g1,g2,b
da Etapa 245 para tríades 90° e 45°, nas polarizações + e x.
Não calcula uma Hessiana cosmológica completa.
"""
import sympy as sp
import unittest

I=sp.I
sqrt2=sp.sqrt(2)
a,H,kappa,pd=sp.symbols("a H kappa pd", positive=True, real=True)

def outer(x,y):
    return sp.Matrix(3,3,lambda i,j:x[i]*y[j])

def coefficients(P,Q,pol):
    g=sp.Matrix([P[i]+Q[i] for i in range(3)])
    gnorm=sp.sqrt(sum(z*z for z in g))
    u=sp.Matrix([-g[1],g[0],0])/gnorm
    v=sp.Matrix([0,0,1])
    if pol=="plus":
        e=(outer(u,u)-outer(v,v))/sqrt2
    elif pol=="cross":
        e=(outer(u,v)+outer(v,u))/sqrt2
    else:
        raise ValueError(pol)
    rr=sp.Matrix([-z for z in P])
    ss=sp.Matrix([-z for z in Q])
    R=sp.zeros(3,3)
    for i in range(3):
        for j in range(3):
            first=sum(e[i,k]*(-ss[k]*ss[j])/2 for k in range(3))
            second=0
            for m in range(3):
                Gamma=I*(g[i]*e[m,j]+g[j]*e[m,i]-g[m]*e[i,j])/4
                second += Gamma*(I*ss[m])
            R[i,j]=sp.simplify((first+second)/a**2)
    S0=outer(rr,rr)/a**2
    trR=sp.trace(R)
    trS=sp.trace(S0)
    m=sp.simplify(-a*pd/2*sum(e[i,j]*rr[i]*ss[j]
                               for i in range(3) for j in range(3)))
    g1=sp.simplify(a**3/(2*kappa)*4*H*trR)
    g2=sp.simplify(a**3/(2*kappa)*
                   (2*sp.trace(S0*R)-2*trS*trR))
    b=sp.simplify(-a/(4*kappa)*sum(e[i,j]*ss[i]*ss[j]
                                   for i in range(3) for j in range(3)))
    return {"m":m,"g1":g1,"g2":g2,"b":b,"e":e,"R":R}

TRIADS={
 "90":([2,0,0],[0,1,0]),
 "45":([2,0,0],[1,1,0]),
}
RESULTS={}
for name,(P,Q) in TRIADS.items():
    for pol in ("plus","cross"):
        RESULTS[(name,pol)]=coefficients(P,Q,pol)

class Etapa255Tests(unittest.TestCase):
    def test_plus_known_90(self):
        c=RESULTS[("90","plus")]
        self.assertEqual(sp.simplify(c["m"]-2*a*pd/(5*sqrt2)),0)
        self.assertEqual(sp.simplify(c["b"]+a/(5*sqrt2*kappa)),0)
        self.assertEqual(sp.simplify(c["g1"]+2*sqrt2*H*a/(5*kappa)),0)
        self.assertEqual(sp.simplify(sum(c["e"][i,j]*sp.Matrix([0,0,1])[i]*
            sp.Matrix([0,0,1])[j] for i in range(3) for j in range(3))),0)
    def test_plus_known_45(self):
        c=RESULTS[("45","plus")]
        self.assertEqual(sp.simplify(c["m"]-a*pd/(5*sqrt2)),0)
        self.assertEqual(sp.simplify(c["b"]+a/(10*sqrt2*kappa)),0)
        self.assertEqual(sp.simplify(c["g1"]+sqrt2*H*a/(5*kappa)),0)
    def test_cross_channel_vanishes_for_planar_momenta(self):
        for name in TRIADS:
            c=RESULTS[(name,"cross")]
            for key in ("m","g1","g2","b"):
                self.assertEqual(sp.simplify(c[key]),0,
                                 msg=f"{name} cross {key}: {c[key]}")
    def test_tt_normalization(self):
        for name in TRIADS:
            for pol in ("plus","cross"):
                e=RESULTS[(name,pol)]["e"]
                self.assertEqual(sp.simplify(sum(e[i,j]**2
                    for i in range(3) for j in range(3))-1),0)
                g=sp.Matrix([TRIADS[name][0][i]+TRIADS[name][1][i]
                             for i in range(3)])
                self.assertEqual(sp.simplify(e*g),sp.zeros(3,1))
                self.assertEqual(sp.simplify(sp.trace(e)),0)
    def test_slot_exchange_keeps_ordered_values(self):
        for name,(P,Q) in TRIADS.items():
            forward=RESULTS[(name,"plus")]
            reverse=coefficients(Q,P,"plus")
            # The slot-exchanged coefficient sets are not assumed identical.
            self.assertTrue(all(sp.simplify(forward[k]-reverse[k])==0
                                for k in ("m","b")))
            self.assertTrue(sp.simplify(forward["g2"]-reverse["g2"])!=0)

if __name__=="__main__":
    for name in TRIADS:
        for pol in ("plus","cross"):
            c=RESULTS[(name,pol)]
            print(name,pol,{k:sp.simplify(c[k]) for k in ("m","g1","g2","b")})
    unittest.main(verbosity=2)
