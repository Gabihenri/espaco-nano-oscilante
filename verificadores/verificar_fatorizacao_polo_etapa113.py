"""Etapa 113 — resíduo de fatorização no canal longitudinal.
Execute da raiz: python verificadores/verificar_fatorizacao_polo_etapa113.py
Depende do gerador_vertices_eft_etapa54.py e SymPy.
"""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, q, L4, c1, c2, Z
eps, p = sp.symbols("eps p")
sqrt3 = sp.sqrt(3); a = 1/sqrt3; b = sp.Rational(4,5)
g = sp.factor(sqrt3*(3*b**2-1)**2/(36*sqrt3*b**2+96*b-12*sqrt3))
pstar = (-sp.Integer(7102049903018285349)+sp.Integer(93113590594547204800)*sqrt3)/sp.Integer(23376442270682068725300)
subs={q:1,L4:1,Z:1,c1:g,c2:-g+p}
c=sp.sqrt(1-eps**2); s=eps; r=sp.simplify(2*a/(a+b))
n=sp.Matrix([c,s,0]); ex=sp.Matrix([1,0,0]); ey=sp.Matrix([0,1,0])
def V3(data):
    return vertex3([Wave(k,w,e) for k,w,e in data]).subs(subs)
def channel(eout):
    data=[(ex,a,ex),(-ex,a,-ex),(-r*n,-b*r,eout),(r*n,-a*r,-n)]
    ka,wa,_=data[0]; kb,wb,_=data[2]
    Q=sp.simplify(-(ka+kb)); Om=sp.simplify(-(wa+wb))
    Q2=sp.factor(Q.dot(Q)); eL=sp.simplify(Q/sp.sqrt(Q2))
    left=V3([data[0],data[2],(Q,Om,eL)])
    right=V3([data[1],data[3],(-Q,-Om,eL)])
    den=sp.factor(Om**2-a**2*Q2)
    return left,right,den,Q,Q2,eL
Lx,Rx,DL,Q,Q2,eL=channel(ex)
Ly,Ry,DLy,_,_,_=channel(ey)
Nx=sp.factor(-Lx*Rx); Ny=sp.factor(-Ly*Ry)
Nphys=sp.factor(-eps*Nx+c*Ny)
left0=sp.simplify(sp.limit(Ly.subs(p,pstar),eps,0))
right0=sp.simplify(sp.limit(Ry.subs(p,pstar),eps,0))
N0=sp.simplify(sp.limit(Nphys.subs(p,pstar),eps,0))
d2=sp.simplify(sp.limit(DL/eps**2,eps,0))
n1=sp.simplify(sp.limit(Nphys.subs(p,pstar)/eps,eps,0))
C=sp.factor(n1/d2)
eT1=sp.simplify(sp.Matrix([-Q[1],Q[0],0])/sp.sqrt(Q2))
assert sp.simplify(DL-2*a**2*r*(sp.sqrt(1-eps**2)-1))==0
assert left0==0 and right0!=0 and N0==0
assert sp.simplify(d2+a**2*r)==0
assert sp.simplify(sp.limit(DL*Nphys.subs(p,pstar)/DL,eps,0))==0
assert sp.simplify(sp.Matrix([sp.limit(x,eps,0) for x in eL])+ex)==sp.zeros(3,1)
assert sp.simplify(sp.Matrix([sp.limit(x,eps,0) for x in eT1])+ey)==sp.zeros(3,1)
print("PASS: D_L has an exact quadratic zero.")
print("PASS: internal polarization basis is regular at eps=0.")
print("V_left(on shell) =",left0)
print("V_right(on shell) =",right0)
print("PASS: factorization numerator vanishes exactly.")
print("R_L = lim D_L M_L =",N0)
print("D_L/eps^2 ->",d2)
print("N_L/eps ->",n1)
print("Coefficient of 1/eps along this path =",C)
print("Numerical coefficient =",sp.N(C,24))
print("Scope: b=4/5, p=p*, longitudinal exchange in channel (0,2)|(1,3).")
