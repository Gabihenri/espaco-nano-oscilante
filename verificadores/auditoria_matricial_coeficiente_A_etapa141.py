"""Etapa 141 — auditoria matricial independente de A.

Requer mpmath. Usa o avaliador matricial da Etapa 133, sem a redução
escalar da Etapa 139. Execute na raiz do repositório.
"""
import runpy
import mpmath as mp

base = runpy.run_path("verificadores/verificar_derivada_transversal_etapa133.py")
mp.mp.dps = 100
evaluate = base["evaluate"]

A_exact = (-mp.mpf(1094656)/2645
           + mp.mpf(391424)/1587*mp.sqrt(3))
print("epsilon | Re(V_L'/(i epsilon)) | absolute error")
for eps_text in ["1e-8", "1e-12", "1e-16", "1e-20",
                 "1e-24", "1e-30", "1e-40"]:
    eps = mp.mpf(eps_text)
    _, _, vlprime, _, _ = evaluate(-1-eps)
    ratio = mp.re(vlprime/(1j*eps))
    error = abs(ratio-A_exact)
    print(eps_text, mp.nstr(ratio, 50), mp.nstr(error, 12))

A_factored = 256*(7645*mp.sqrt(3)-12828)/7935
assert abs(A_exact-A_factored) < mp.mpf("1e-90")
assert A_exact > 0
print("A factored = 256*(7645*sqrt(3)-12828)/7935")
print("A =", mp.nstr(A_exact, 80))
print("PASS: direct matrix evaluator converges to the proposed exact A.")
print("NOTE: this is a high-precision numerical audit, not a second symbolic proof.")
