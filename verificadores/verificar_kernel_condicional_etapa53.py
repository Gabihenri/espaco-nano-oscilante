"""Etapa 53: auditoria condicional do kernel angular da etapa 52.

Importante: os coeficientes de amplitude abaixo são dados provisórios da
etapa 52. Este script NÃO deriva vértices, contatos ou trocas e, portanto,
NÃO valida as amplitudes físicas. Ele verifica somente:
- a cinemática de energia comum;
- o fator relativo c^(-3) da densidade de estados;
- a simetria e os autovalores da matriz construída a partir dos dados.
"""
import sympy as sp

cT2, cL2 = sp.Rational(43,45), sp.Rational(13,15)
cT, cL = sp.sqrt(cT2), sp.sqrt(cL2)
r = sp.simplify(cT/cL)
assert sp.simplify(r-sp.sqrt(1677)/39) == 0

# Provisional, not independently derived tree amplitudes; all in k^4/b.
M_TT_zz = sp.Rational(1095752,1279395)
M_TT_yy = sp.Rational(1908856,6396975)
M_TT_zy = sp.Rational(2029976,7053075)
M_TL_zz = -sp.Rational(5213128,17485065)
M_TL_yy = -sp.Rational(1155047336,1194812775)
M_LL_p = sp.Rational(187576,710775)  # originally in p^4/b
M_LL = sp.simplify(M_LL_p*r**4)      # transport to common energy

rhoT, rhoL = cT**-3, cL**-3
K = sp.Matrix([
    [rhoT*M_TT_zz, rhoT*M_TT_zy, sp.sqrt(rhoT*rhoL)*M_TL_zz],
    [rhoT*M_TT_zy, rhoT*M_TT_yy, sp.sqrt(rhoT*rhoL)*M_TL_yy],
    [sp.sqrt(rhoT*rhoL)*M_TL_zz,
     sp.sqrt(rhoT*rhoL)*M_TL_yy, rhoL*M_LL]
])
assert sp.simplify(K-K.T) == sp.zeros(3)

eigs = sorted([sp.N(v,15) for v in K.eigenvals().keys()],
              key=lambda x: float(sp.re(x)))
print("p/k =", sp.N(r,14))
print("K (conditional on provisional amplitudes) =")
sp.pprint(K.evalf(12))
print("eigenvalues (conditional) =", eigs)
print("PASS: phase-space and spectral algebra only.")
print("NOT TESTED: cubic vertices, quartic contact, exchange diagrams,")
print("polarization completeness, angular dependence, partial waves, unitarity.")
