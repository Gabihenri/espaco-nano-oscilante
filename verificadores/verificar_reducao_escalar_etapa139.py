"""Etapa 139 — derivada dual escalar do vértice esquerdo.

Requer mpmath. Compara uma contração escalar independente com a
diferenciação matricial direta do avaliador da Etapa 133.
Execute na raiz do repositório.
"""
import mpmath as mp
import runpy

base = runpy.run_path("verificadores/verificar_derivada_transversal_etapa133.py")
mp.mp.dps = 80
a, b = 1/mp.sqrt(3), mp.mpf(4)/5
P, Q = mp.mpf(1), mp.mpf(7)/10

def add(A, B):
    return (A[0]+B[0], A[1]+B[1])

def sub(A, B):
    return (A[0]-B[0], A[1]-B[1])

def mul(A, B):
    return (A[0]*B[0], A[1]*B[0]+A[0]*B[1])

def dot(A, B):
    return (sum(A[0][i]*B[0][i] for i in range(2)),
            sum(A[1][i]*B[0][i]+A[0][i]*B[1][i] for i in range(2)))

def norm(A):
    n = mp.sqrt(sum(v*v for v in A[0]))
    nd = sum(A[0][i]*A[1][i] for i in range(2))/n
    return (n, nd)

def divide_vector(A, n):
    return ([v/n[0] for v in A[0]],
            [A[1][i]/n[0]-A[0][i]*n[1]/n[0]**2 for i in range(2)))

def scalar_vertex_derivative(waves, t):
    total = mp.mpc(0)
    for i in range(3):
        j, k = [n for n in range(3) if n != i]
        ki, wi, ei = waves[i]
        kj, wj, ej = waves[j]
        kk, wk, ek = waves[k]
        C = sub(mul(wj, wk), dot(kj, kk))
        first = mul(C, mul(dot(ki, ei), dot(ej, ek)))
        four = (mp.mpc(0), mp.mpc(0))
        for A, B, Cc, D in (
            (ei, ej, ek, ki), (ki, ej, ek, ei),
            (ei, ek, ej, ki), (ki, ek, ej, ei)
        ):
            four = add(four, mul(dot(A, B), dot(Cc, D)))
        second = mul(C, four)
        total += 8j*first[1] + 2j*t*second[1]
    return total

def scalar_dual_vlp(epsilon):
    t = -1-epsilon
    x = -(t+2)/(7*t+6)
    y = mp.sqrt(1-x*x)
    disc = -51*t*t-160*t-84
    S = (426-143*t-80*mp.sqrt(3)*mp.sqrt(disc))/(230*(7*t+6))
    R = (17-10*S)/(8*mp.sqrt(3))
    Sdot = b*S*y/(a*R-b*(Q-S-x))

    u, up = [x, y], [-y, x]
    q = ([Q*x, Q*y], [0, 0])
    s = ([S*x, S*y],
         [Sdot*x-S*y, Sdot*y+S*x])
    r = ([-1+Q*x-S*x, Q*y-S*y], [-s[1][0], -s[1][1]])
    qi = ([Q*x-S*x, Q*y-S*y], [-s[1][0], -s[1][1]])

    nr, ni = norm(r), norm(qi)
    ep = ([-1, 0], [0, 0])
    emr = ([r[0][1]/nr[0], -r[0][0]/nr[0]],
           [r[1][1]/nr[0]-r[0][1]*nr[1]/nr[0]**2,
            -r[1][0]/nr[0]+r[0][0]*nr[1]/nr[0]**2])
    eint = divide_vector(qi, ni)
    mr = ([-r[0][0], -r[0][1]], [-r[1][0], -r[1][1]])
    waves = [
        (([-1, 0], [0, 0]), (a*P, 0), ep),
        (mr, (-b*nr[0], -b*nr[1]), emr),
        (qi, (b*nr[0]-a*P, b*nr[1]), eint),
    ]
    return scalar_vertex_derivative(waves, t)

print("epsilon | scalar-dual | matrix-diff | absolute difference")
for es in ["1e-8", "1e-16", "1e-24"]:
    eps = mp.mpf(es)
    scalar = scalar_dual_vlp(eps)
    matrix = base["evaluate"](-1-eps)[2]
    # evaluate() uses the same physical tangent and vertex definition.
    error = abs(scalar-matrix)
    print(es, mp.nstr(scalar, 35), mp.nstr(matrix, 35), mp.nstr(error, 8))
    assert error < mp.mpf("1e-65")

print("PASS: scalar dual contraction matches the matrix evaluator.")
print("The limit A is not symbolically certified by this test.")
