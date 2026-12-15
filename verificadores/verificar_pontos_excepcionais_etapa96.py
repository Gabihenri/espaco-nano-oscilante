"""Etapa 96 — testes racionais em superfícies excepcionais.

Monta a árvore completa com o gerador da etapa 54. Em cada ponto,
calcula exatamente lim_{c->1-} M_t/s. A tabela testa pontos, não
substitui uma prova simbólica uniforme nas superfícies.
"""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, vertex4, q, L4, c1, c2, Z

c = sp.symbols("c", real=True)
s = sp.sqrt(1-c**2)
ex = sp.Matrix([1,0,0])
pairs = [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]

def coefficient(cLv,cTv,c1v,c2v):
    cLv,cTv,c1v,c2v=map(sp.Rational,(cLv,cTv,c1v,c2v))
    r=sp.factor(2*cLv/(cTv+cLv))
    subs={q:1,L4:10,c1:c1v,c2:c2v,Z:1}
    n=sp.Matrix([c,s,0])
    def legs(e):
        return [(ex,cLv,ex),(-ex,cLv,-ex),(-r*n,-cTv*r,e),(r*n,-cLv*r,-n)]
    def v3(d):
        return vertex3([Wave(k,w,e) for k,w,e in d]).subs(subs)
    def v4(d):
        return vertex4([Wave(k,w,e) for k,w,e in d]).subs(subs)
    def amp(e):
        d=legs(e); out=v4(d)
        for (ia,ib),(ic_,id_) in pairs:
            ka,wa,_=d[ia]; kb,wb,_=d[ib]
            Q=sp.simplify(-(ka+kb)); O=sp.simplify(-(wa+wb))
            Q2=sp.factor(Q.dot(Q))
            if Q2==0:
                for ei in [sp.eye(3)[:,j] for j in range(3)]:
                    out += -v3([d[ia],d[ib],(Q,O,ei)])*v3([d[ic_],d[id_],(-Q,-O,ei)])/O**2
            else:
                eL=sp.simplify(Q/sp.sqrt(Q2))
                eT1=sp.simplify(sp.Matrix([-Q[1],Q[0],0])/sp.sqrt(Q2))
                eT2=sp.Matrix([0,0,1])
                for speed,pols in [(cLv,[eL]),(cTv,[eT1,eT2])]:
                    den=sp.factor(O**2-speed**2*Q2)
                    for ei in pols:
                        out += -v3([d[ia],d[ib],(Q,O,ei)])*v3([d[ic_],d[id_],(-Q,-O,ei)])/den
        return sp.factor(out)
    Mx=amp(ex)
    My=amp(sp.Matrix([0,1,0]))
    Mt=sp.factor(-s*Mx+c*My)
    return sp.factor(sp.limit(Mt/s,c,1,dir="-"))

tests=[
    # B=0: c2=-2*c1*(cL^2+1)/(3-cL^2)
    (sp.Rational(1,2),sp.Rational(3,4),1,-sp.Rational(10,11),
     -sp.Rational(450292,378125)),
    (sp.Rational(2,3),1,1,-sp.Rational(26,23),
     -sp.Rational(1329536,991875)),
    (sp.Rational(1,3),sp.Rational(2,3),1,-sp.Rational(10,13),
     sp.Rational(12224,78975)),
    # c1+c2=0
    (sp.Rational(1,2),sp.Rational(3,4),1,-1,
     -sp.Rational(58472,90625)),
]
for cLv,cTv,a,b,expected in tests:
    got=coefficient(cLv,cTv,a,b)
    assert sp.simplify(got-expected)==0, (cLv,cTv,got,expected)
    if (a+b)==0:
        assert a+b==0
    else:
        B=sp.simplify(2*a*(cLv**2+1)+b*(3-cLv**2))
        assert B==0
    print((cLv,cTv,a,b),"lim M_t/s =",got)
print("PASS: four exact rational benchmark points.")
print("Interpretation: M_t=O(s) and lim M_t=0 at these tested points.")
print("Not proved: uniform statement over either full exceptional surface.")
