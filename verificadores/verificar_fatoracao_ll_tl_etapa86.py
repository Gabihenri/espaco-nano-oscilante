"""Etapa 86 — auditoria corrigida da fatoração da amplitude LL->TL_t.
Coeficientes copiados literalmente do documento publicado na etapa 84.
"""
import sympy as sp

c=sp.symbols("c", real=True)
R=sp.sqrt(1677)
P=(
 (237147505554960000*R+9711472670934606000)*c**10
 +(19428874029508086000+474439789806840000*R)*c**9
 +(84630306722740272*R+3465711816426729792)*c**8
 -(305417992013248608*R+12507164989331393628)*c**7
 -(45793157479088160843+1118221481089996920*R)*c**6
 -(1931539410806140668*R+79098721887472004016)*c**5
 +(19421785907686701084+474294947775120381*R)*c**4
 +(118003518081546011148+2881572073948911408*R)*c**3
 +(881833013738685980*R+36114996182715204183)*c**2
 -(1119054597290258772*R+45826499651903007024)*c
 -22920865070866352616-559682925935758913*R
)
Q=(
 (120805099603344*R+4947112642262544)*c**6
 +(9897245455887504+241683949722384*R)*c**5
 -(4947393592426896+120811960213776*R)*c**4
 -(483529193669652*R+19801096082431092)*c**3
 -(4953155850894849+120952665750969*R)*c**2
 +(9903850970638404+241845252305764*R)*c
 +120959534962801*R+4953437135206841
)
p=sp.Poly(P,c,extension=R)
q=sp.Poly(Q,c,extension=R)
g=sp.gcd(p,q)
assert g.degree()==4
expected=(c-sp.Rational(19,2)+10*R/39)**3*(c-10*R/39+sp.Rational(19,2))
assert sp.simplify(g.as_expr()/expected).is_number
p6=p.exquo(g)
q2=q.exquo(g)
assert p6.degree()==6 and q2.degree()==2
assert g.count_roots(-1,1)==0
assert p6.count_roots(-1,1)==0
assert q2.count_roots(-1,1)==0
assert sp.simplify(P-g.as_expr()*p6.as_expr())==0
assert sp.simplify(Q-g.as_expr()*q2.as_expr())==0
# Confirm that cancellation removes the shared quartic factor, not the
# explicit collinear factor 1/sqrt(1-c**2).
assert sp.gcd(p6,q2).degree()==0
for x in (-1,1):
    assert sp.simplify(p6.as_expr().subs(c,x))!=0
    assert sp.simplify(q2.as_expr().subs(c,x))!=0
print("gcd degree:",g.degree())
print("gcd factorization:",sp.factor(g.as_expr(),extension=R))
print("reduced numerator degree:",p6.degree())
print("reduced denominator degree:",q2.degree())
print("roots in [-1,1]: gcd, reduced P, reduced Q =",
      g.count_roots(-1,1),p6.count_roots(-1,1),q2.count_roots(-1,1))
print("reduced P monic:",sp.factor(p6.monic().as_expr(),extension=R))
print("reduced Q monic:",sp.factor(q2.monic().as_expr(),extension=R))
print("PASS: exact common factor identified and canceled; reduced factors have no roots in [-1,1].")
print("OPEN: endpoint divergence from 1/sqrt(1-c**2) remains; its physical status is unresolved.")
