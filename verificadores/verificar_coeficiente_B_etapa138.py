"""Etapa 138 — verifica o coeficiente B exato e compara com o limite numérico.

Requer sympy e mpmath. O avaliador da Etapa 133 é importado primeiro;
a precisão é redefinida em seguida para evitar sobrescrita global.
"""
import runpy
import sympy as sp
import mpmath as mp

sqrt3 = sp.sqrt(3)
S_star = (400*sqrt3-sp.Integer(569))/230
Q = sp.Rational(7, 10)
B_exact = sp.simplify(16*S_star*(Q-S_star)*Q)
B_expected = -sp.Rational(2507036, 13225) + sp.Rational(290976, 2645)*sqrt3
assert sp.simplify(B_exact-B_expected) == 0

ns = runpy.run_path("verificadores/verificar_derivada_transversal_etapa133.py")
mp.mp.dps = 100
evaluate = ns["evaluate"]
B_mp = mp.mpf(str(sp.N(B_exact, 95)))

print("B exact =", B_exact)
print("B decimal =", mp.nstr(B_mp, 80))
for eps_text in ["1e-12", "1e-20", "1e-30", "1e-40"]:
    eps = mp.mpf(eps_text)
    _, _, vlprime, vr0, _ = evaluate(-1-eps)
    ratio = mp.re(vr0/(1j*eps))
    print(eps_text, mp.nstr(ratio, 55),
          "error =", mp.nstr(abs(ratio-B_mp), 8))
    assert abs(ratio-B_mp) < mp.mpf("1e-10")

print("PASS: B is exact and agrees with the independent vertex evaluator.")
print("A remains a numerical candidate; this script does not certify A.")
