"""Etapa 97 — coeficiente subdominante geral na superfície B=0.

Executar no diretório verificadores:
    python verificar_coeficiente_geral_superficie_B_etapa97.py

Reconstrói contato + trocas s,t,u a partir do gerador etapa54 e
compara os limites exatos com as fórmulas fechadas.
"""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, vertex4, q, L4, c1, c2, Z

c = sp.symbols("c", real=True)
s = sp.sqrt(1-c**2)
a, b = sp.symbols("a b", positive=True, real=True)
r = 2*a/(a+b)
n = sp.Matrix([c,s,0])
ex = sp.Matrix([1,0,0])
pairs = [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
surface = {c2: -2*c1*(a**2+1)/(3-a**2)}

def make_legs(eout):
    return [(ex,a,ex),(-ex,a,-ex),(-r*n,-b*r,eout),(r*n,-a*r,-n)]

def V3(data):
    return vertex3([Wave(k,w,e) for k,w,e in data]).subs(surface)

def V4(data):
    return vertex4([Wave(k,w,e) for k,w,e in data]).subs(surface)

def tree_parts(eout):
    data = make_legs(eout)
    contact = V4(data)
    exchange = 0
    for (ia,ib),(ic,id_) in pairs:
        ka,wa,_ = data[ia]
        kb,wb,_ = data[ib]
        Q = sp.simplify(-(ka+kb))
        Omega = sp.simplify(-(wa+wb))
        Q2 = sp.factor(Q.dot(Q))
        if Q2 == 0:
            for ei in [sp.eye(3)[:,j] for j in range(3)]:
                left = V3([data[ia],data[ib],(Q,Omega,ei)])
                right = V3([data[ic],data[id_],(-Q,-Omega,ei)])
                exchange += -left*right/Omega**2
        else:
            eL = sp.simplify(Q/sp.sqrt(Q2))
            eT1 = sp.simplify(sp.Matrix([-Q[1],Q[0],0])/sp.sqrt(Q2))
            eT2 = sp.Matrix([0,0,1])
            for speed,pols in [(a,[eL]),(b,[eT1,eT2])]:
                den = sp.factor(Omega**2-speed**2*Q2)
                for ei in pols:
                    left = V3([data[ia],data[ib],(Q,Omega,ei)])
                    right = V3([data[ic],data[id_],(-Q,-Omega,ei)])
                    exchange += -left*right/den
    return sp.factor(contact), sp.factor(exchange)

cx, exx = tree_parts(ex)
cy, ey = tree_parts(sp.Matrix([0,1,0]))
Ccontact = sp.factor(sp.limit((-s*cx+c*cy)/s,c,1,dir="-"))
Cexchange = sp.factor(sp.limit((-s*exx+c*ey)/s,c,1,dir="-"))

R = (3*a**9+26*a**8*b-30*a**7*b**2+16*a**7-38*a**6*b
     +9*a**5*b**4+32*a**5*b**2+7*a**5-12*a**4*b**3-18*a**4*b
     -6*a**3*b**4-38*a**3*b**2-6*a**3+40*a**2*b**3
     +14*a**2*b+a*b**4+12*a*b**2-12*b**3)
Ccontact_expected = -64*a**2*c1*(3*a**5*b+a**4+4*a**2+a*b-1)/(
    L4*Z**2*(a+b)**2*(a**2-3))
Cexchange_expected = -512*a**2*c1**2*q**2*R/(
    L4**2*Z**3*(a-b)**2*(a+b)**3*(a**2-3)**2)

assert sp.simplify(Ccontact-Ccontact_expected) == 0
assert sp.simplify(Cexchange-Cexchange_expected) == 0

regressions = [
    (sp.Rational(1,2),sp.Rational(3,4),-sp.Rational(450292,378125)),
    (sp.Rational(2,3),sp.Integer(1),-sp.Rational(1329536,991875)),
    (sp.Rational(1,3),sp.Rational(2,3),sp.Rational(12224,78975)),
]
for av,bv,expected in regressions:
    got = sp.simplify((Ccontact+Cexchange).subs({
        a:av,b:bv,q:1,L4:10,c1:1,Z:1}))
    assert sp.simplify(got-expected) == 0

print("PASS: exact general contact coefficient on B=0.")
print("PASS: exact general s,t,u exchange coefficient on B=0.")
print("PASS: three independent rational regressions from stage 96.")
print("Conclusion: M_t = (Ccontact+Cexchange)*s + o(s).")
print("Scope: tree-level local EFT amplitude; no loop/unitarity conclusion.")
