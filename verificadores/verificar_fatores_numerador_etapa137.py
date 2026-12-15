"""Etapa 137 — limites numéricos separados dos fatores do numerador.

Requer mpmath. O módulo da Etapa 133 define precisão durante importação;
por isso, a precisão é redefinida depois do runpy.
Este é um teste numérico, não uma prova simbólica dos limites.
"""
import runpy
import mpmath as mp

ns = runpy.run_path("verificadores/verificar_derivada_transversal_etapa133.py")
mp.mp.dps = 100
evaluate = ns["evaluate"]

print("epsilon | V_L'(0)/(i epsilon) | V_R(0)/(i epsilon) | product")
for eps_text in ["1e-8", "1e-12", "1e-20", "1e-30", "1e-40"]:
    eps = mp.mpf(eps_text)
    lam, sdot, vlprime, vr0, numerator = evaluate(-1-eps)
    A = mp.re(vlprime/(1j*eps))
    B = mp.re(vr0/(1j*eps))
    C = mp.re(numerator/(eps**2))
    assert abs(mp.im(vlprime/(1j*eps))) < mp.mpf("1e-70")
    assert abs(mp.im(vr0/(1j*eps))) < mp.mpf("1e-70")
    assert abs(C+A*B) < mp.mpf("1e-65")
    print(eps_text, mp.nstr(A, 45), mp.nstr(B, 45), mp.nstr(C, 45))

print("Candidate A = 13.3413076886201800514726885807149...")
print("Candidate B = 0.9746751543144194183146414616305...")
print("Candidate -A*B = -13.003441130162024242189481455...")
print("PASS: independent factor scaling and product consistency.")
