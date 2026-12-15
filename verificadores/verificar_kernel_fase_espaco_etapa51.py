"""Etapa 51: fator de fase-espaco e kernel TT/LL em energia comum.

Este script NÃO calcula ondas parciais nem testa unitariedade. Ele:
1) deriva a dependência c^{-3} da densidade de estados de dois modos
   idênticos com dispersão omega=c p em 3D;
2) transporta LL->LL para a mesma energia total do canal TT;
3) monta o kernel angular 2x2 de uma polarização TT (zz) e LL a theta=90;
4) verifica seus autovalores numericamente e por expressões exatas.
"""
import sympy as sp

cT2 = sp.Rational(43,45)
cL2 = sp.Rational(13,15)
cT = sp.sqrt(cT2)
cL = sp.sqrt(cL2)
r = sp.simplify(cT/cL)

# Amplitudes de etapas 48, 49 e 50; coefficients multiply k^4/b.
M_TT = sp.Rational(8*136969,1279395)  # theta = 90 deg, z-polarized
M_LL = sp.Rational(187576,710775)     # expressed in p^4/b
M_TL = -sp.Rational(5213128,17485065) # TT(k) -> LL(p), same total energy

# At common center-of-mass energy E=2 cT k=2 cL p, p=r*k.
M_LL_common = sp.simplify(M_LL*r**4)

# Two-body phase-space density for identical modes:
# integral d^3p/(2 omega)^2 delta(E-2 omega)
# proportional to c^{-3}; common numerical/symmetry constants cancel.
rho_T = sp.simplify(cT**-3)
rho_L = sp.simplify(cL**-3)

# Phase-space-normalized angular kernel in the selected {TT_zz, LL} subspace.
K_TT = sp.simplify(rho_T*M_TT)
K_LL = sp.simplify(rho_L*M_LL_common)
K_TL = sp.simplify(sp.sqrt(rho_T*rho_L)*M_TL)
K = sp.Matrix([[K_TT,K_TL],[K_TL,K_LL]])

expected = [
    sp.Rational(8*136969,1279395)*sp.sqrt(sp.Rational(45,43))**3,
    sp.Rational(346828024,1081088775)*sp.sqrt(sp.Rational(15,13))**3,
]
assert sp.simplify(M_LL_common-sp.Rational(346828024,1081088775)) == 0
assert sp.simplify(K_TT-expected[0]) == 0
assert sp.simplify(K_LL-expected[1]) == 0
assert sp.simplify(K_TL + sp.Rational(5213128,17485065)
                   * (cT*cL)**sp.Rational(-3,2)) == 0
assert sp.simplify(K-K.T) == sp.zeros(2)

eigs = [sp.N(ev,16) for ev in K.eigenvals().keys()]
assert all(sp.im(ev)==0 for ev in eigs)
assert all(float(sp.re(ev)) > 0 for ev in eigs)

print("cT, cL, p/k =", sp.N(cT,12), sp.N(cL,12), sp.N(r,12))
print("M_TT =", sp.N(M_TT,14))
print("M_LL at common E =", sp.N(M_LL_common,14))
print("M_TL =", sp.N(M_TL,14))
print("rho_T, rho_L =", sp.N(rho_T,14), sp.N(rho_L,14))
print("K =")
sp.pprint(K.applyfunc(lambda x: sp.N(x,14)))
print("eigenvalues =", eigs)
print("Kernel is symmetric and positive definite in this 2-state subspace.")
print("Not a partial-wave unitarity test; angular projection and full polarization space remain.")
