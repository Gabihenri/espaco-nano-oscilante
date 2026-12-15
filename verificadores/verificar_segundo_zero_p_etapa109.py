"""Etapa 109 — segundo zero de M1 e auditoria Laurentiana.

Reconstrói a amplitude completa no corte da etapa 108, determina
exatamente o segundo zero p_* de M1(p), e calcula M0..M7 nesse ponto.

CORRIGENDUM ETAPA 111:
A configuração eps=0 contém um polo longitudinal interno. Portanto,
os coeficientes de potências não negativas não podem ser interpretados
como uma série de Taylor antes de testar os termos Laurentianos.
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

series_p=sp.series(Mt,eps,0,2).removeO()
M1=sp.factor(series_p.coeff(eps,1))
assert sp.simplify(M1.subs(p,0))==0
pstar=sp.factor(sp.solve(sp.factor(M1/p),p)[0])
assert pstar != 0
assert sp.simplify(M1.subs(p,pstar))==0

# Mandatory Laurent check: the leading singular coefficient is nonzero.
laurent_minus1=sp.factor(sp.limit(eps*Mt.subs(p,pstar),eps,0))
assert laurent_minus1 != 0
assert sp.N(laurent_minus1,20) < 0

# Retain nonnegative-power coefficients only as subleading data.
series_star=sp.series(Mt.subs(p,pstar),eps,0,8).removeO()
M=[sp.factor(series_star.coeff(eps,j)) for j in range(8)]

print("PASS: p_* is the exact nonzero second root of M1(p).")
print("p_* =",pstar)
print("PASS: complete amplitude has a nonzero eps^(-1) Laurent coefficient.")
print("C[-1] =",laurent_minus1)
print("C[-1] numerical =",sp.N(laurent_minus1,24))
for j in range(8):
    print(f"Laurent coefficient C[{j}] =",M[j])
print("CORRECTED CONCLUSION: at p=p_*, Mt(eps)=C[-1]/eps+O(1).")
print("The previous cubic Taylor interpretation is invalid unless the pole is removed.")
print("Scope: one exact parameter slice, one tree-level transverse channel.")
