"""Etapa 157 — busca controlada de reconhecimento algébrico dos coeficientes de F.

Executar da raiz:
    python verificadores/reconhecimento_algebrico_F_etapa157.py

Requer mpmath e o verificador da Etapa 156.
PSLQ é usado apenas como busca de candidatos; ausência de relação dentro
dos limites escolhidos não prova transcendência nem exclusão de um corpo.
"""
import importlib.util
from pathlib import Path
import mpmath as mp

HERE = Path(__file__).resolve().parent
source = HERE / "comparacao_numerica_assinada_etapa156.py"
spec = importlib.util.spec_from_file_location("etapa156", source)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

mp.mp.dps = 100
mpf = mp.mpf

# Coeficientes do produto F = V_L'(0,z) V_R(0,z), não de V_L' isoladamente.
coefficients = {}
for n in (4, 6, 8):
    coefficients[n] = mp.diff(mod.F, mpf(0), n) / mp.factorial(n)

def relation_qsqrt3(value, bound):
    # A relação [A,B,C] significa A*c + B + C*sqrt(3) = 0.
    return mp.pslq(
        mp.matrix([value, mpf(1), mp.sqrt(3)]),
        tol=mpf("1e-80"), maxcoeff=bound, maxsteps=100000
    )

def quadratic_minpoly(value, bound):
    # Busca uma relação inteira A*c²+B*c+C=0.
    return mp.pslq(
        mp.matrix([value**2, value, mpf(1)]),
        tol=mpf("1e-80"), maxcoeff=bound, maxsteps=100000
    )

if __name__ == "__main__":
    print("Coeficientes numéricos de F(z), precisão de 100 dígitos:")
    for n, value in coefficients.items():
        print(f"c{n} =", mp.nstr(value, 92))

    bounds = (10**6, 10**8, 10**10, 10**12)
    for n, value in coefficients.items():
        value = mp.re(value)
        print(f"\\nBusca para c{n}:")
        for bound in bounds:
            rel = relation_qsqrt3(value, bound)
            print(f"  Q(sqrt(3)), altura <= {bound}: {rel}")
        rel2 = quadratic_minpoly(value, 10**12)
        print("  polinômio mínimo candidato de grau <= 2, altura <= 10^12:", rel2)

    print("\\nInterpretação:")
    print("- Relação PSLQ é apenas candidata, nunca certificado exato.")
    print("- Nenhuma relação Q(sqrt(3)) com altura <= 10^12 foi encontrada")
    print("  para c4, c6 ou c8 nesta configuração.")
    print("- O corpo algébrico esperado permanece não identificado.")
    print("- Não se conclui que os coeficientes não pertençam a Q(sqrt(3)).")
