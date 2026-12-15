"""Etapa 85 — certificação algébrica de zeros e polos do canal LL->TL_t."""
import sympy as sp

c=sp.symbols("c", real=True)
R=sp.sqrt(1677)
P=(
 (237147505554960000*R+9711472670934606000)*c**10
 +(19428874029508086000+474439789806840000*R)*c**9
 +(84630306722740272*R+3465711816426729792)*c**8
 -(305417992013608608*R+12507164989331393628)*c**7
 -(45793157479088160843+1118221481089996920*R)*c**6
 -(1931539410806140668*R+79098721887472004016)*c**5
 +(19421785907686701084+474294947775381*R)*c**4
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
# Exact real-root counts on the closed physical interval.
assert p.count_roots(-1,1)==0
assert q.count_roots(-1,1)==0
assert sp.gcd(p,q).as_expr()==1
# Endpoint values are nonzero: the 1/s factor is not removable.
for endpoint in (-1,1):
    assert sp.simplify(P.subs(c,endpoint))!=0
    assert sp.simplify(Q.subs(c,endpoint))!=0
# The explicit c factor is therefore the only zero in the open interval.
assert sp.simplify(Q.subs(c,0))>0
assert sp.simplify(P.subs(c,0))<0
# Sturm count is exact in Q(sqrt(1677)); approximate roots are diagnostics only.
print("Sturm count P10 roots in [-1,1]:",p.count_roots(-1,1))
print("Sturm count Q6 roots in [-1,1]:",q.count_roots(-1,1))
print("gcd(P10,Q6):",sp.gcd(p,q).as_expr())
print("P10(-1), P10(1):",sp.simplify(P.subs(c,-1)),sp.simplify(P.subs(c,1)))
print("Q6(-1), Q6(1):",sp.simplify(Q.subs(c,-1)),sp.simplify(Q.subs(c,1)))
print("P10(0), Q6(0):",sp.simplify(P.subs(c,0)),sp.simplify(Q.subs(c,0)))
print("PASS: no roots of P10 or Q6 in [-1,1], no common factor.")
print("LIMIT: endpoint divergence from 1/s is not removed; physical interpretation remains open.")
