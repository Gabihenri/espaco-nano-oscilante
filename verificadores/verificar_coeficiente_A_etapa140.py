"""Etapa 140 — derivação simbólica truncada do coeficiente A.

Requer sympy. Executar na raiz do repositório.
A truncagem em z é aplicada após cada operação dual; as normas têm
limites estritamente positivos em z=0, logo suas séries locais são regulares.
"""
import sympy as sp

z = sp.symbols("z", positive=True)
sqrt3 = sp.sqrt(3)
t = -1-z**2
a, b = 1/sqrt3, sp.Rational(4, 5)
P, Q = sp.Integer(1), sp.Rational(7, 10)

def tr(e, n=4):
    return sp.series(e, z, 0, n).removeO().expand()

def add(A, B): return (tr(A[0]+B[0]), tr(A[1]+B[1]))
def sub(A, B): return (tr(A[0]-B[0]), tr(A[1]-B[1]))
def mul(A, B):
    return (tr(A[0]*B[0]), tr(A[1]*B[0]+A[0]*B[1]))

def dot(A, B):
    return (tr(sum(A[0][i]*B[0][i] for i in range(2))),
            tr(sum(A[1][i]*B[0][i]+A[0][i]*B[1][i]
                   for i in range(2))))

def norm(A):
    n = tr(sp.sqrt(sum(v*v for v in A[0])))
    nd = tr(sum(A[0][i]*A[1][i] for i in range(2))/n)
    return n, nd

def divide_vector(A, n):
    return ([tr(v/n[0]) for v in A[0]],
            [tr(A[1][i]/n[0]-A[0][i]*n[1]/n[0]**2)
             for i in range(2)])

x = -(t+2)/(7*t+6)
y = sp.sqrt(1-x**2)
S = (426-143*t-80*sqrt3*sp.sqrt(-51*t**2-160*t-84))/(230*(7*t+6))
R = (17-10*S)/(8*sqrt3)
Sdot = b*S*y/(a*R-b*(Q-S-x))

q = ([tr(Q*x), tr(Q*y)], [0, 0])
s = ([tr(S*x), tr(S*y)],
     [tr(Sdot*x-S*y), tr(Sdot*y+S*x)])
r = ([tr(-1+Q*x-S*x), tr(Q*y-S*y)],
     [tr(-s[1][0]), tr(-s[1][1])])
qi = ([tr(Q*x-S*x), tr(Q*y-S*y)],
      [tr(-s[1][0]), tr(-s[1][1])])

nr, ni = norm(r), norm(qi)
assert sp.simplify(nr[0].subs(z, 0)-(40*sqrt3-50)/23) == 0
assert sp.simplify(ni[0].subs(z, 0)-(73-40*sqrt3)/23) == 0
assert sp.simplify(nr[0].subs(z, 0)) > 0
assert sp.simplify(ni[0].subs(z, 0)) > 0

ep = ([-1, 0], [0, 0])
emr = ([tr(r[0][1]/nr[0]), tr(-r[0][0]/nr[0])],
       [tr(r[1][1]/nr[0]-r[0][1]*nr[1]/nr[0]**2),
        tr(-r[1][0]/nr[0]+r[0][0]*nr[1]/nr[0]**2)])
eint = divide_vector(qi, ni)
mr = ([tr(-r[0][0]), tr(-r[0][1])],
      [tr(-r[1][0]), tr(-r[1][1])])

waves = [
    (([-1, 0], [0, 0]), (a*P, 0), ep),
    (mr, (-b*nr[0], -b*nr[1]), emr),
    (qi, (tr(b*nr[0]-a*P), tr(b*nr[1])), eint),
]

total = 0
for i in range(3):
    j, k = [n for n in range(3) if n != i]
    ki, wi, ei = waves[i]
    kj, wj, ej = waves[j]
    kk, wk, ek = waves[k]
    C = sub(mul(wj, wk), dot(kj, kk))
    first = mul(C, mul(dot(ki, ei), dot(ej, ek)))
    four = (0, 0)
    for U, V, W, X in (
        (ei, ej, ek, ki), (ki, ej, ek, ei),
        (ei, ek, ej, ki), (ki, ek, ej, ei)
    ):
        four = add(four, mul(dot(U, V), dot(W, X)))
    second = mul(C, four)
    total = tr(total+8*sp.I*first[1]+2*sp.I*t*second[1])

c0 = sp.simplify(sp.expand(total).coeff(z, 0))
c1 = sp.simplify(sp.expand(total).coeff(z, 1))
c2 = sp.simplify(sp.expand(total).coeff(z, 2)/sp.I)
A_exact = -sp.Rational(1094656, 2645)+sp.Rational(391424, 1587)*sqrt3

assert c0 == 0
assert c1 == 0
assert sp.simplify(c2-A_exact) == 0

B_exact = -sp.Rational(2507036, 13225)+sp.Rational(290976, 2645)*sqrt3
C_exact = sp.simplify(-A_exact*B_exact)
C_expected = (-sp.Rational(5591716745216, 34980125)
              + sp.Rational(1936869932032, 20988075)*sqrt3)
assert sp.simplify(C_exact-C_expected) == 0

print("PASS: constant and linear coefficients vanish exactly.")
print("A =", A_exact)
print("A decimal =", sp.N(A_exact, 50))
print("-A*B =", C_exact)
print("product decimal =", sp.N(C_exact, 50))
