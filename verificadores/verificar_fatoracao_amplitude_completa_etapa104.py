"""Etapa 104 — amplitude angular completa no ponto ajustado b=4/5.

Reconstrói contato + trocas s,t,u com polarização externa aberta,
projeta no estado transversal físico e verifica uma fatoração exata
M_t(s)=s^3 sqrt(1-s^2) R(s^2) no ponto:
cL=1/sqrt(3), cT=4/5, c2=-c1, g=g*(4/5), q=Lambda4=Z=1.

Executar no diretório verificadores.
"""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, vertex4, q, L4, c1, c2, Z

eps=sp.symbols("eps", positive=True)
sqrt3=sp.sqrt(3)
a=1/sqrt3
b=sp.Rational(4,5)
g=sqrt3*(3*b**2-1)**2/(36*sqrt3*b**2+96*b-12*sqrt3)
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
        Om=sp.simplify(-(wa+wb))
        Q2=sp.factor(Q.dot(Q))
        if Q2==0:
            pols=[sp.eye(3)[:,j] for j in range(3)]
            for ei in pols:
                vl=V3([data[ia],data[ib],(Q,Om,ei)])
                vr=V3([data[ic],data[id_],(-Q,-Om,ei)])
                result += -vl*vr/Om**2
        else:
            eL=sp.simplify(Q/sp.sqrt(Q2))
            eT1=sp.simplify(sp.Matrix([-Q[1],Q[0],0])/sp.sqrt(Q2))
            eT2=sp.Matrix([0,0,1])
            for speed,pols in [(a,[eL]),(b,[eT1,eT2])]:
                den=sp.factor(Om**2-speed**2*Q2)
                for ei in pols:
                    vl=V3([data[ia],data[ib],(Q,Om,ei)])
                    vr=V3([data[ic],data[id_],(-Q,-Om,ei)])
                    result += -vl*vr/den
    return sp.factor(result)

Mx=full_tree(ex)
My=full_tree(sp.Matrix([0,1,0]))
Mt=sp.factor(sp.cancel(-s*Mx+c*My))

x=sp.symbols("x")
N=(-31736513958727680000+18324936587059200000*sqrt3)*x**2 \
 +(-184857232699679810400+106728878651161522000*sqrt3)*x \
 +(80895831140333736594-46705184418083934435*sqrt3)
Q=(-28555381284986880000+16424304191078400000*sqrt3)*x**2 \
 +(-165968334996461681200+95818978768720240000*sqrt3)*x \
 +(72904030829891656053-42091191093025760160*sqrt3)
expected=sp.factor(-sp.Rational(256,75)*eps**3*sp.sqrt(1-eps**2)
                   *N.subs(x,eps**2)/Q.subs(x,eps**2))
assert sp.simplify(Mt-expected)==0
assert sp.simplify(Q.subs(x,0))!=0

# Check the leading coefficient against the closed form of etapa 100.
P=(243*sqrt3*b**12+2430*b**11+2565*sqrt3*b**10+2511*b**9
   +918*sqrt3*b**8+5274*b**7+2160*sqrt3*b**6-504*b**5
   +89*sqrt3*b**4+744*b**3-13*sqrt3*b**2-87*b+6*sqrt3)
D=((3*b+sqrt3)**2*(sqrt3*b+1)*(b**2+2*sqrt3*b+3)
   *(3*b**2-2*sqrt3*b+1)**2*(3*sqrt3*b**2+8*b-sqrt3)**2
   *(9*b**4+18*sqrt3*b**3+24*b**2+2*sqrt3*b-1))
C3=sp.factor(32*b*(3*b**2-1)**3*P/D)
assert sp.simplify(sp.limit(Mt/eps**3,eps,0)-C3)==0

print("PASS: full tree amplitude reconstructed (contact + s,t,u; L/T internal modes).")
print("PASS: exact all-angle factorization M_t = s^3 sqrt(1-s^2) N(s^2)/Q(s^2).")
print("PASS: Q(0) != 0; the amplitude is locally analytic after extracting s^3.")
print("PASS: leading coefficient agrees exactly with etapa 100.")
print("Scope: one tuned parameter point; no general all-parameter factorization or loop result.")
