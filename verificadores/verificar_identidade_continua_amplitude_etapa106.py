"""Etapa 106 — identidade simbólica em b para a amplitude transversal.

Reconstrói a árvore completa com b indeterminado no ramo:
cL=1/sqrt(3), c2=-c1, g=g*(b), q=Lambda4=Z=1.
Verifica exatamente:
  Mt(s,b)=s^3 sqrt(1-s^2) R(s^2,b),
com R racional e numerador/denominador de grau <=2 em x=s^2.
Também verifica o denominador frontal e a coincidência do coeficiente
de s^3 com C3(b) da etapa 100.

Executar no diretório verificadores.
"""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, vertex4, q, L4, c1, c2, Z

eps,b,x,t=sp.symbols("eps b x t", positive=True)
sqrt3=sp.sqrt(3)
a=1/sqrt3
g=sp.factor(sqrt3*(3*b**2-1)**2/(36*sqrt3*b**2+96*b-12*sqrt3))
subs={q:1,L4:1,Z:1,c1:g,c2:-g}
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

# Exact factorization, with x=s^2.
R=sp.factor(sp.cancel(Mt/(eps**3*sp.sqrt(1-eps**2))))
num,den=sp.fraction(R)
numx=sp.Poly(sp.expand(num.subs(eps**2,x)),x)
denx=sp.Poly(sp.expand(den.subs(eps**2,x)),x)
assert numx.degree()<=2 and denx.degree()<=2
assert sp.simplify(R.subs(eps**2,x)-numx.as_expr()/denx.as_expr())==0

# Exact frontal denominator factorization.
D0=sp.factor(den.subs(eps,0))
H=sp.factor(D0/(9*(3*b**2-1)**5))
Ht=sp.Poly(sp.expand(H.subs(b,t+1/sqrt3)),t)
assert all(coef.is_positive for coef in Ht.all_coeffs())
assert sp.simplify(D0-9*(3*b**2-1)**5*H)==0

# Coefficient of s^3 agrees identically with etapa 100.
P=(243*sqrt3*b**12+2430*b**11+2565*sqrt3*b**10+2511*b**9
   +918*sqrt3*b**8+5274*b**7+2160*sqrt3*b**6-504*b**5
   +89*sqrt3*b**4+744*b**3-13*sqrt3*b**2-87*b+6*sqrt3)
D=((3*b+sqrt3)**2*(sqrt3*b+1)*(b**2+2*sqrt3*b+3)
   *(3*b**2-2*sqrt3*b+1)**2*(3*sqrt3*b**2+8*b-sqrt3)**2
   *(9*b**4+18*sqrt3*b**3+24*b**2+2*sqrt3*b-1))
C3=sp.factor(32*b*(3*b**2-1)**3*P/D)
assert sp.simplify(sp.limit(Mt/eps**3,eps,0)-C3)==0

print("PASS: complete tree amplitude reconstructed with symbolic b.")
print("PASS: exact identity Mt=s^3*sqrt(1-s^2)*R(s^2,b).")
print("PASS: numerator and denominator of R have degree <=2 in x=s^2.")
print("PASS: frontal denominator is positive for 1/sqrt(3)<b<1.")
print("PASS: cubic coefficient agrees identically with etapa 100.")
print("R numerator coefficients (ascending x):", numx.all_coeffs()[::-1])
print("R denominator coefficients (ascending x):", denx.all_coeffs()[::-1])
print("D(0) factor:", D0)
print("H(b=t+1/sqrt(3)) coefficients:", Ht.all_coeffs()[::-1])
