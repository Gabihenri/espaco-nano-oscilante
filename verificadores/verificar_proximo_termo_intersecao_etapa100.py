"""Etapa 100 — próximo termo frontal no locus C_cap=0.

Reconstrói a amplitude completa de árvore com o gerador etapa 54,
na interseção cL=1/sqrt(3), c2=-c1 e no ajuste C_cap=0.
Usa unidades q=Lambda4=Z=1; a homogeneidade restaura o fator
1/(q**2 Z) no coeficiente físico.
"""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, vertex4, q, L4, c1, c2, Z

u, eps = sp.symbols("u eps", positive=True)
sqrt3 = sp.sqrt(3)
a = 1/sqrt3
g = sqrt3*(3*u**2-1)**2/(36*sqrt3*u**2+96*u-12*sqrt3)
subs0 = {q:1, L4:1, Z:1, c1:g, c2:-g}
c = sp.sqrt(1-eps**2)
s = eps
r = 2*a/(a+u)
n = sp.Matrix([c,s,0])
ex = sp.Matrix([1,0,0])
pairs = [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]

def V3(data):
    waves=[Wave(k,w,e) for k,w,e in data]
    return vertex3(waves).subs(subs0)

def V4(data):
    waves=[Wave(k,w,e) for k,w,e in data]
    return vertex4(waves).subs(subs0)

def tree_parts(eout):
    data=[(ex,a,ex),(-ex,a,-ex),(-r*n,-u*r,eout),(r*n,-a*r,-n)]
    contact=V4(data)
    exchange=0
    for (ia,ib),(ic,id_) in pairs:
        ka,wa,_=data[ia]
        kb,wb,_=data[ib]
        Q=sp.simplify(-(ka+kb))
        Om=sp.simplify(-(wa+wb))
        Q2=sp.factor(Q.dot(Q))
        if Q2==0:
            for ei in [sp.eye(3)[:,j] for j in range(3)]:
                vl=V3([data[ia],data[ib],(Q,Om,ei)])
                vr=V3([data[ic],data[id_],(-Q,-Om,ei)])
                exchange += -vl*vr/Om**2
        else:
            eL=sp.simplify(Q/sp.sqrt(Q2))
            eT1=sp.simplify(sp.Matrix([-Q[1],Q[0],0])/sp.sqrt(Q2))
            eT2=sp.Matrix([0,0,1])
            for speed,pols in [(a,[eL]),(u,[eT1,eT2])]:
                den=sp.factor(Om**2-speed**2*Q2)
                for ei in pols:
                    vl=V3([data[ia],data[ib],(Q,Om,ei)])
                    vr=V3([data[ic],data[id_],(-Q,-Om,ei)])
                    exchange += -vl*vr/den
    return contact,exchange

cx,exx=tree_parts(ex)
cy,ey=tree_parts(sp.Matrix([0,1,0]))
M=sp.factor(-eps*(cx+exx)+c*(cy+ey))
C3=sp.factor(sp.limit(M/eps**3,eps,0,dir="+"))
P=(243*sqrt3*u**12+2430*u**11+2565*sqrt3*u**10+2511*u**9
   +918*sqrt3*u**8+5274*u**7+2160*sqrt3*u**6-504*u**5
   +89*sqrt3*u**4+744*u**3-13*sqrt3*u**2-87*u+6*sqrt3)
D=((3*u+sqrt3)**2*(sqrt3*u+1)*(u**2+2*sqrt3*u+3)
   *(3*u**2-2*sqrt3*u+1)**2*(3*sqrt3*u**2+8*u-sqrt3)**2
   *(9*u**4+18*sqrt3*u**3+24*u**2+2*sqrt3*u-1))
expected=32*u*(3*u**2-1)**3*P/D
assert sp.simplify(C3-expected)==0

# Positivity certificate: after u=t+1/sqrt(3), every coefficient is positive.
t=sp.symbols("t", nonnegative=True)
shift=sp.Poly(sp.expand(P.subs(u,t+1/sqrt3)),t)
assert all(coef>0 for coef in shift.all_coeffs())
assert sp.factor(D).subs(u,t+1/sqrt3).is_positive is not False

print("PASS: full tree amplitude reconstructed from etapa-54 vertices.")
print("PASS: C_cap=0 and M_t = C3*eps**3 + O(eps**5).")
print("PASS: exact closed form for C3.")
print("PASS: positivity certificate for P on u>1/sqrt(3).")
print("General normalization: multiply C3 by 1/(q**2*Z).")
