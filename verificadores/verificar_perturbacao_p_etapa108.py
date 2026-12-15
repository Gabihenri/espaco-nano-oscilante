"""Etapa 108 — perturbação p=c1+c2 na amplitude completa.

Corte exato:
 b=4/5, cL=1/sqrt(3), q=Lambda4=Z=1,
 c1=g*(4/5), c2=-g*(4/5)+p.
Reconstrói contato + trocas s,t,u + modos internos L/T e projeta
a polarização transversal física. Extrai M0..M3 em s.
"""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, vertex4, q, L4, c1, c2, Z

eps,p=sp.symbols("eps p")
sqrt3=sp.sqrt(3)
a=1/sqrt3
b=sp.Rational(4,5)
g=sp.factor(sqrt3*(3*b**2-1)**2/(36*sqrt3*b**2+96*b-12*sqrt3))
subs={q:1,L4:1,Z:1,c1:g,c2:-g+p}
c=sp.sqrt(1-eps**2)
s=eps
r=sp.simplify(2*a/(a+b))
n=sp.Matrix([c,s,0])
ex=sp.Matrix([1,0,0])
pairings=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]

def V3(data):
    return vertex3([Wave(k,w,e) for k,w,e in data]).subs(subs)

def V4(data):
    return vertex4([Wave(k,w,e) for k,w,e in data]).subs(subs)

def full_tree(eout):
    data=[(ex,a,ex),(-ex,a,-ex),(-r*n,-b*r,eout),(r*n,-a*r,-n)]
    result=V4(data)
    for (ia,ib),(ic,id_) in pairings:
        ka,wa,_=data[ia]
        kb,wb,_=data[ib]
        Q=sp.simplify(-(ka+kb))
        Omega=sp.simplify(-(wa+wb))
        Q2=sp.factor(Q.dot(Q))
        if Q2==0:
            for ei in [sp.eye(3)[:,j] for j in range(3)]:
                left=V3([data[ia],data[ib],(Q,Omega,ei)])
                right=V3([data[ic],data[id_],(-Q,-Omega,ei)])
                result += -left*right/Omega**2
        else:
            eL=sp.simplify(Q/sp.sqrt(Q2))
            eT1=sp.simplify(sp.Matrix([-Q[1],Q[0],0])/sp.sqrt(Q2))
            eT2=sp.Matrix([0,0,1])
            for speed,pols in [(a,[eL]),(b,[eT1,eT2])]:
                den=sp.factor(Omega**2-speed**2*Q2)
                for ei in pols:
                    left=V3([data[ia],data[ib],(Q,Omega,ei)])
                    right=V3([data[ic],data[id_],(-Q,-Omega,ei)])
                    result += -left*right/den
    return sp.factor(result)

Mx=full_tree(ex)
My=full_tree(sp.Matrix([0,1,0]))
Mt=sp.factor(sp.cancel(-s*Mx+c*My))
series=sp.series(Mt,eps,0,4).removeO()
M=[sp.factor(series.coeff(eps,j)) for j in range(4)]

# Exact coefficient identities for this fixed-b slice.
assert sp.simplify(M[0])==0
assert sp.simplify(M[2])==0
assert sp.simplify(M[1].subs(p,0))==0
assert sp.simplify(M[1]/p - sp.diff(M[1],p).subs(p,0)
                   - p*sp.diff(M[1],p,2)/2)==0

# A rational perturbation is an exact counterexample to cubic suppression.
p_test=sp.Rational(1,1000)
M1_test=sp.factor(M[1].subs(p,p_test))
assert M1_test != 0
assert sp.N(M1_test,30) < 0

# At p=0, recover the cubic coefficient from the tuned family.
M3_tuned=sp.factor(M[3].subs(p,0))
assert sp.N(M3_tuned,12) > 0

print("PASS: complete tree amplitude reconstructed exactly at b=4/5.")
print("PASS: M0(p)=0 and M2(p)=0 identically on this slice.")
print("PASS: M1(0)=0; detuning p=1/1000 gives M1 != 0.")
print("M1(p) =", M[1])
print("M1(1/1000) =", sp.N(M1_test,20))
print("M3(0) =", sp.N(M3_tuned,20))
print("Scope: one exact parameter slice; not a classification of the full parameter space.")
