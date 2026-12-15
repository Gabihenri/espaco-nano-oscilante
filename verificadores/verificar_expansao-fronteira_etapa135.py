"""Etapa 135 — teste de escala na fronteira t=-1.

Requer mpmath. Reutiliza o avaliador de vértices da Etapa 133.
A estabilidade numérica não é prova analítica do limite.
"""
import runpy
import mpmath as mp

mp.mp.dps = 90
ns = runpy.run_path("verificadores/verificar_derivada_transversal_etapa133.py")
evaluate = ns["evaluate"]

S_star = (400*mp.sqrt(3)-569)/230
Sdot_coefficient = (8*mp.sqrt(3)/5)*S_star
assert abs(S_star-mp.mpf("0.5383492305545692061346892895754302033788")) < mp.mpf("1e-40")
assert abs(Sdot_coefficient-mp.mpf("1.49191715125780048683744717692632085711")) < mp.mpf("1e-38")

print("S_star =", mp.nstr(S_star, 50))
print("coefficient of sqrt(epsilon) in S0' =",
      mp.nstr(Sdot_coefficient, 50))
print("epsilon | x | sin(delta)/sqrt(epsilon) | S0' / sqrt(epsilon) | N_L'/epsilon^2")
for eps_text in ["1e-5", "1e-10", "1e-15", "1e-20", "1e-25", "1e-30", "1e-35"]:
    eps = mp.mpf(eps_text)
    t = -1-eps
    x = -(t+2)/(7*t+6)
    y = mp.sqrt(1-x*x)
    lam, sdot, vlp, vr0, np = evaluate(t)
    quotient = mp.re(np)/(eps**2)
    assert abs(mp.im(np)) < mp.mpf("1e-65")
    print(eps_text,
          mp.nstr(x, 24),
          mp.nstr(y/mp.sqrt(eps), 24),
          mp.nstr(sdot/mp.sqrt(eps), 24),
          mp.nstr(quotient, 35))
print("Numeric limit candidate C* = -13.003441130162024242189481455...")
print("PASS: boundary scaling data reproduced; not an analytic certificate.")
