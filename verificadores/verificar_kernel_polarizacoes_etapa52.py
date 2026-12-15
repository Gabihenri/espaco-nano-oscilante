"""Etapa 52 — auditoria do tensor quadrático B^(IJ) e kernel angular 3x3."""
import sympy as sp
cT2,cL2=sp.Rational(43,45),sp.Rational(13,15)
cT,cL=sp.sqrt(cT2),sp.sqrt(cL2)
r=sp.simplify(cT/cL)
rhoT,rhoL=cT**-3,cL**-3
M_TT_zz=sp.Rational(1095752,1279395)
M_TT_yy=sp.Rational(1908856,6396975)
M_TT_zy=sp.Rational(2029976,7053075)
M_TL_zz=-sp.Rational(5213128,17485065)
M_TL_yy=-sp.Rational(1155047336,1194812775)
M_LL=sp.Rational(346828024,1081088775)
assert sp.simplify(r-sp.sqrt(1677)/39)==0
assert sp.simplify(sp.Rational(187576,710775)*r**4-M_LL)==0
K=sp.Matrix([
[rhoT*M_TT_zz,rhoT*M_TT_zy,sp.sqrt(rhoT*rhoL)*M_TL_zz],
[rhoT*M_TT_zy,rhoT*M_TT_yy,sp.sqrt(rhoT*rhoL)*M_TL_yy],
[sp.sqrt(rhoT*rhoL)*M_TL_zz,sp.sqrt(rhoT*rhoL)*M_TL_yy,rhoL*M_LL]])
assert sp.simplify(K-K.T)==sp.zeros(3)
eigs=sorted([sp.N(v,16) for v in K.eigenvals().keys()],key=lambda z:float(sp.re(z)))
expected=[sp.Float("-0.755897664912",12),sp.Float("0.656616519246",12),sp.Float("1.73326934345",12)]
for got,want in zip(eigs,expected): assert abs(float(got-want))<1e-10
# Correct quadratic field-space tensor: D_ab^{IJ}=(wa*wb-ka.kb)(ea^I eb^J+eb^I ea^J)
ka=sp.Matrix([1,0,0]);kb=sp.Matrix([0,1,0]);ea=sp.Matrix([0,0,1]);eb=sp.Matrix([0,1,0])
D=(sp.sqrt(cT2)*-sp.sqrt(cT2)-ka.dot(kb))*(ea*eb.T+eb*ea.T)
assert D==D.T and D.shape==(3,3)
print("p/k =",sp.N(r,14))
print("amplitudes =",*[sp.N(v,14) for v in [M_TT_zz,M_TT_yy,M_TT_zy,M_TL_zz,M_TL_yy,M_LL]])
print("K =");sp.pprint(K.evalf(14))
print("eigenvalues =",eigs)
print("Restricted angular kernel is indefinite; this is not a stability or unitarity test.")
