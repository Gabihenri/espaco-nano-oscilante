"""Etapa 134 — varredura exploratória e escala junto a t=-1.

Requer mpmath. Reutiliza o avaliador de alta precisão da Etapa 133.
A malha não é certificado de sinal global.
Execute a partir da raiz do repositório.
"""
import runpy
import mpmath as mp

ns = runpy.run_path("verificadores/verificar_derivada_transversal_etapa133.py")
evaluate = ns["evaluate"]
mp.mp.dps = 50

# Malha uniforme fechada em [-2, -1.001].
rows = []
for j in range(1001):
    t = mp.mpf(-2) + mp.mpf("0.999")*j/1000
    result = evaluate(t)
    np = result[-1]
    assert abs(mp.im(np)) < mp.mpf("1e-40")
    rows.append((t, mp.re(np)))

minimum = min(rows, key=lambda z: z[1])
maximum = max(rows, key=lambda z: z[1])
assert all(value < 0 for _, value in rows)
print("n_points =", len(rows))
print("minimum =", mp.nstr(minimum[0], 12), mp.nstr(minimum[1], 20))
print("maximum =", mp.nstr(maximum[0], 12), mp.nstr(maximum[1], 20))
print("PASS: all sampled values are negative (not a global certificate).")

print("epsilon | N_L'(-1-epsilon) | quotient / epsilon^2")
for eps_text in ["1e-2", "1e-3", "1e-4", "1e-5", "1e-6"]:
    eps = mp.mpf(eps_text)
    value = mp.re(evaluate(-1-eps)[-1])
    print(eps_text, mp.nstr(value, 22),
          mp.nstr(value/(eps**2), 22))
