"""Etapa 158 — identidade escalar exata para a contração matricial do vértice.

Executar:
    python verificadores/reducao_escalar_vertice_etapa158.py

Requer SymPy. Prova por identidade simbólica a redução de cada parcela
matricial a produtos escalares. Não calcula ainda os coeficientes físicos.
"""
import sympy as sp

I = sp.I
t, C = sp.symbols("t C")
kx, ky, kz = sp.symbols("kx ky kz")
ex, ey, ez = sp.symbols("ex ey ez")
jx, jy, jz = sp.symbols("jx jy jz")
lx, ly, lz = sp.symbols("lx ly lz")

k = sp.Matrix([kx, ky, kz])
e = sp.Matrix([ex, ey, ez])
ej = sp.Matrix([jx, jy, jz])
ek = sp.Matrix([lx, ly, lz])

def outer(a, b):
    return a * b.T

A = I * (outer(k, e) + outer(e, k))
D = C * (outer(ej, ek) + outer(ek, ej))

matrix_expression = sp.expand(
    2 * sp.trace(A) * sp.trace(D) + 2 * t * sp.trace(A * D)
)
scalar_expression = sp.expand(
    4 * I * C * (
        2 * k.dot(e) * ej.dot(ek)
        + t * (
            e.dot(ej) * k.dot(ek)
            + e.dot(ek) * k.dot(ej)
        )
    )
)

difference = sp.simplify(matrix_expression - scalar_expression)

if __name__ == "__main__":
    assert difference == 0, difference
    print("PASS: identidade matricial = identidade escalar, simbolicamente.")
    print("V_i = 4 i C_i [2 (k_i.e_i)(e_j.e_k)")
    print("       + t ((e_i.e_j)(k_i.e_k) + (e_i.e_k)(k_i.e_j))].")
    print("A identidade vale para vetores arbitrários e C_i,t escalares.")
