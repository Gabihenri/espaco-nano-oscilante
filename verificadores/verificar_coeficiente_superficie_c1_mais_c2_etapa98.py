"""Etapa 98 — coeficiente geral na superfície c1+c2=0.

Reconstrói contato e trocas s,t,u com os vértices da etapa 54.
A variável c é cos(theta), s=sqrt(1-c**2), e a projeção física é
M_t=-s M_x+c M_y. O cálculo simbólico testa as expressões fechadas
e a regressão racional da etapa 96.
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
surface = {c2: -c1}

def legs(eout):
    return [(ex,a,ex),(-ex,a,-ex),(-r*n,-b*r,eout),(r*n,-a*r,-n)]

def V3(data):
    return vertex3([Wave(k,w,e) for k,w,e in data]).subs(surface)

def V4(data):
    return vertex4([Wave(k,w,e) for k,w,e in data]).subs(surface)

def tree_parts(eout):
    data = legs(eout)
    contact = V4(data)
    exchange = 0
    for (ia,ib),(ic,id_) in pairs:
        ka,wa,_ = data[ia]
        kb,wb,_ = data[ib]
        Q = sp.simplify(-(ka+kb))
        Om = sp.simplify(-(wa+wb))
        Q2 = sp.factor(Q.dot(Q))
        if Q2 == 0:
            for ei in [sp.eye(3)[:,j] for j in range(3)]:
                vl = V3([data[ia],data[ib],(Q,Om,ei)])
                vr = V3([data[ic],data[id_],(-Q,-Om,ei)])
                exchange += -vl*vr/Om**2
        else:
            eL = sp.simplify(Q/sp.sqrt(Q2))
            eT1 = sp.simplify(sp.Matrix([-Q[1],Q[0],0])/sp.sqrt(Q2))
            eT2 = sp.Matrix([0,0,1])
            for speed,pols in [(a,[eL]),(b,[eT1,eT2])]:
                den = sp.factor(Om**2-speed**2*Q2)
                for ei in pols:
                    vl = V3([data[ia],data[ib],(Q,Om,ei)])
                    vr = V3([data[ic],data[id_],(-Q,-Om,ei)])
                    exchange += -vl*vr/den
    return sp.factor(contact),sp.factor(exchange)

cx, exx = tree_parts(ex)
cy, ey = tree_parts(sp.Matrix([0,1,0]))
Ccontact = sp.factor(sp.limit((-s*cx+c*cy)/s,c,1,dir="-"))
Cexchange = sp.factor(sp.limit((-s*exx+c*ey)/s,c,1,dir="-"))

S = (8*a**9*b-50*a**8*b**2-a**8+55*a**7*b**3-5*a**7*b
     -9*a**6*b**4+53*a**6*b**2+9*a**5*b**5-55*a**5*b**3+3*a**5*b
     +3*a**4*b**6+8*a**4*b**4-15*a**4*b**2-12*a**3*b**5
     +10*a**3*b**3-4*a**2*b**6-2*a**2*b**4+3*a*b**5+b**6)
Ccontact_expected = 32*a**3*c1/(L4*Z**2*(a+b))
Cexchange_expected = -128*c1**2*q**2*S/(
    L4**2*Z**3*a*(a-b)**2*(a+b)**3*(a**2-4*a*b-b**2))

assert sp.simplify(Ccontact-Ccontact_expected) == 0
assert sp.simplify(Cexchange-Cexchange_expected) == 0

regression = sp.simplify((Ccontact+Cexchange).subs({
    a:sp.Rational(1,2), b:sp.Rational(3,4),
    c1:1, q:1, L4:10, Z:1}))
assert regression == -sp.Rational(58472,90625)

# Denominators are nonzero throughout 0<a<b.
# a^2-4ab-b^2 = b^2[(a/b)^2-4(a/b)-1] < 0 for 0<a/b<1.
x = sp.symbols("x", positive=True)
assert sp.solve(sp.Eq(x**2-4*x-1,0),x)[1] > 1

print("PASS: general contact coefficient on c1+c2=0.")
print("PASS: general s,t,u exchange coefficient on c1+c2=0.")
print("PASS: exact stage-96 rational regression =", regression)
print("Conclusion: M_t = (Ccontact+Cexchange)*s + o(s).")
print("Scope: tree-level amplitude; no loop/unitarity claim.")
