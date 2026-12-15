"""Etapa 156 — avaliador numérico independente na variável assinada z.

Reimplementa a expressão matricial da Etapa 133 em mpmath, mas usa
y=z*ybar(z²), permitindo derivadas bilaterais em z=0. Compara os
11 valores publicados pela Etapa 133 e extrai coeficientes de Taylor
por diferenciação de alta precisão.

Executar da raiz:
    python verificadores/comparacao_numerica_assinada_etapa156.py

Requer mpmath. Não certifica identidades exatas de c4/c6.
"""
import mpmath as mp

mp.mp.dps = 80
a, b = 1/mp.sqrt(3), mp.mpf(4)/5
P, Q = mp.mpf(1), mp.mpf(7)/10

def dot(u, v):
    return sum(u[i]*v[i] for i in range(3))

def outer(u, v):
    return mp.matrix([[u[i]*v[j] for j in range(3)] for i in range(3)])

def trace(M):
    return sum(M[i, i] for i in range(3))

def vertex3(waves, t):
    total = 0
    for i in range(3):
        j, k = [n for n in range(3) if n != i]
        ki, wi, ei = waves[i]
        kj, wj, ej = waves[j]
        kk, wk, ek = waves[k]
        A = 1j*(outer(ki, ei)+outer(ei, ki))
        D = (wj*wk-dot(kj, kk))*(outer(ej, ek)+outer(ek, ej))
        total += 2*trace(A)*trace(D)+2*t*trace(A*D)
    return total

def vertices(z, theta=0):
    u = z*z
    t = -1-u
    x = (1-u)/(1+7*u)
    # Signed analytic continuation, unlike sqrt(1-x²) on both sides.
    y = 4*z*mp.sqrt(1+3*u)/(1+7*u)
    rad = 25+58*u-51*u*u
    S0 = (569+143*u-80*mp.sqrt(3)*mp.sqrt(rad))/(-230*(1+7*u))
    R0 = (17-10*S0)/(8*mp.sqrt(3))
    ybar = 4*mp.sqrt(1+3*u)/(1+7*u)
    denominator = a*R0-b*(Q-S0-x)
    Sdot = z*b*P*S0*ybar/denominator
    S = S0+Sdot*theta

    p = mp.matrix([-P, 0, 0])
    q = mp.matrix([Q*x, Q*y, 0])
    s = mp.matrix([
        S*(mp.cos(theta)*x-mp.sin(theta)*y),
        S*(mp.cos(theta)*y+mp.sin(theta)*x), 0])
    r = p+q-s
    qi = q-s
    nr = mp.sqrt(dot(r, r))
    ns = mp.sqrt(dot(s, s))
    ni = mp.sqrt(dot(qi, qi))

    ep = mp.matrix([-1, 0, 0])
    eq = mp.matrix([x, y, 0])
    mr = -r
    emr = mp.matrix([-mr[1]/nr, mr[0]/nr, 0])
    ems = mp.matrix([s[0]/ns, s[1]/ns, 0])
    eint = qi/ni
    omega = b*nr-a*P

    vl = vertex3([
        (p, a*P, ep),
        (mr, -b*nr, emr),
        (qi, omega, eint)], t)
    vr = vertex3([
        (q, a*Q, eq),
        (-s, -a*ns, ems),
        (-qi, -omega, eint)], t)
    return vl, vr

def F(z):
    vl0, vr0 = vertices(z, mp.mpf(0))
    vlprime = mp.diff(lambda th: vertices(z, th)[0], mp.mpf(0))
    return vlprime*vr0

# Reference values N_L'(0) from the Etapa 133 independent evaluator.
samples = [
    ("-2", "-0.0565433909649551051"),
    ("-1.8", "-0.370356037953001079"),
    ("-1.6", "-0.631035540176313454"),
    ("-1.5", "-0.663236442128578737"),
    ("-1.4", "-0.611336631618484612"),
    ("-1.3", "-0.479098925185503540"),
    ("-1.2", "-0.290191161828383975"),
    ("-1.1", "-0.0975054348888947610"),
    ("-1.05", "-0.0281692421774937341"),
    ("-1.02", "-0.00491232562146791589"),
    ("-1.01", "-0.0012637225209197141"),
]

if __name__ == "__main__":
    print("Comparação com a Etapa 133:")
    for ts, expected in samples:
        t = mp.mpf(ts)
        z = mp.sqrt(-1-t)
        value = F(z)
        target = mp.mpf(expected)
        error = abs(mp.re(value)-target)
        assert error < mp.mpf("3e-15"), (ts, value, target, error)
        assert abs(mp.im(value)) < mp.mpf("1e-65")
        print(ts, mp.nstr(value, 30), "erro", mp.nstr(error, 5))

    # Bilateral parity check on the analytic signed branch.
    for z in (mp.mpf("0.01"), mp.mpf("0.1"), mp.mpf("0.3")):
        assert abs(F(z)-F(-z)) < mp.mpf("1e-65")

    coeffs = {}
    for n in range(8):
        coeffs[n] = mp.diff(F, mp.mpf(0), n)/mp.factorial(n)
    for n in (0, 1, 2, 3, 5, 7):
        assert abs(coeffs[n]) < mp.mpf("1e-60"), (n, coeffs[n])

    print("\nCoeficientes de Taylor de F(z)=V_L'(0,z)V_R(0,z):")
    for n in (0, 2, 4, 6):
        print(f"c{n} =", mp.nstr(coeffs[n], 65))
    print("\nPASS: 11 pontos da Etapa 133, paridade bilateral e coeficientes numéricos.")
    print("Limite: c4 e c6 são aproximações numéricas; não são identidades exatas.")
