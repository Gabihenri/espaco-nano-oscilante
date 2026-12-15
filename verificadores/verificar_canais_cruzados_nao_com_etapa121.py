"""Etapa 121 — auditoria dos canais cruzados no ponto não-COM.

Executar com:
    python verificadores/verificar_canais_cruzados_nao_com_etapa121.py

O vértice é calculado diretamente da expressão tensorial cúbica da Etapa 54.
A curva local t(y)=t0+t2*y**2+O(y**4) determina os jatos em y=0.
Uma segunda checagem resolve numericamente a conservação de energia em y != 0.
"""
import mpmath as mp

mp.mp.dps = 50
I = 1j
a = 1/mp.sqrt(3)
b = mp.mpf(4)/5
P = mp.mpf(1)
Q0 = mp.mpf(7)/10
rt3 = mp.sqrt(3)
g = rt3*(3*b*b-1)**2/(36*rt3*b*b+96*b-12*rt3)
p_star = (-mp.mpf(7102049903018285349)
          + mp.mpf(93113590594547204800)*rt3) / mp.mpf(23376442270682068725300)
c1, c2 = g, -g+p_star

t0 = (a*(P+Q0)-b*(P-Q0))/(a+b)
t2 = -(b/(2*(P-Q0+t0))+a/(2*t0))/(a+b)

def dot(x, z):
    return sum(x[i]*z[i] for i in range(3))

def outer(x, z):
    return mp.matrix([[x[i]*z[j] for j in range(3)] for i in range(3)])

def trace(M):
    return sum(M[i, i] for i in range(3))

def vertex(waves):
    """Coeficiente de três amplitudes distintas em F^(3), Etapa 54."""
    result = 0
    for i in range(3):
        j, k = [n for n in range(3) if n != i]
        ki, wi, ei = waves[i]
        kj, wj, ej = waves[j]
        kk, wk, ek = waves[k]
        A = 1j*(outer(ki, ei)+outer(ei, ki))
        B = (wj*wk-dot(kj, kk))*(outer(ej, ek)+outer(ek, ej))
        result += 2*c1*trace(A)*trace(B) + 2*c2*trace(A*B)
    return result

def external_waves(y, external):
    # Jato local on-shell até y^2, suficiente para primeira derivada.
    t = t0+t2*y*y
    R = P-Q0+t
    sn = mp.sqrt(t*t+y*y)
    rn = mp.sqrt(R*R+y*y)
    pvec = mp.matrix([-P, 0, 0])
    qvec = mp.matrix([Q0, 0, 0])
    minus_r = mp.matrix([R, y, 0])
    minus_s = mp.matrix([-t, -y, 0])
    e_p = mp.matrix([-1, 0, 0])
    e_q = mp.matrix([1, 0, 0])
    e_s = mp.matrix([t/sn, y/sn, 0])
    e_r = (mp.matrix([-y/rn, R/rn, 0]) if external == "in"
           else mp.matrix([0, 0, 1]))
    # Todas as pernas entram: (p,q,-r,-s).
    return [
        (pvec, a*P, e_p),
        (qvec, a*Q0, e_q),
        (minus_r, -b*rn, e_r),
        (minus_s, -a*sn, e_s),
    ]

def channel(y, pair, mode, external):
    waves = external_waves(y, external)
    i, j = pair
    complement = [k for k in range(4) if k not in pair]
    # A perna interna fecha cada vértice: Q=-(k_i+k_j), Omega=-(w_i+w_j).
    qv = -(waves[i][0]+waves[j][0])
    omega = -(waves[i][1]+waves[j][1])
    qnorm = mp.sqrt(dot(qv, qv))
    e_long = qv/qnorm
    e_tplane = mp.matrix([-qv[1]/qnorm, qv[0]/qnorm, 0])
    e_tout = mp.matrix([0, 0, 1])
    e_internal = {"L": e_long, "Tplane": e_tplane, "Tout": e_tout}[mode]
    left = [waves[i], waves[j], (qv, omega, e_internal)]
    right = [waves[complement[0]], waves[complement[1]],
             (-qv, -omega, e_internal)]
    vl, vr = vertex(left), vertex(right)
    speed = a if mode == "L" else b
    denominator = omega**2-speed**2*qnorm**2
    return vl, vr, denominator

def exact_t(y):
    """Resolve a equação on-shell sem truncar a série local."""
    def residual(t):
        return (b*mp.sqrt((P-Q0+t)**2+y*y)
                +a*mp.sqrt(t*t+y*y)-a*(P+Q0))
    guess = t0+t2*y*y
    return mp.findroot(residual, (guess, guess+mp.mpf("1e-8")))

def exact_channel(y, pair, mode, external):
    t = exact_t(y)
    R = P-Q0+t
    sn, rn = mp.sqrt(t*t+y*y), mp.sqrt(R*R+y*y)
    waves = [
        (mp.matrix([-P, 0, 0]), a*P, mp.matrix([-1, 0, 0])),
        (mp.matrix([Q0, 0, 0]), a*Q0, mp.matrix([1, 0, 0])),
        (mp.matrix([R, y, 0]), -b*rn,
         mp.matrix([-y/rn, R/rn, 0]) if external == "in"
         else mp.matrix([0, 0, 1])),
        (mp.matrix([-t, -y, 0]), -a*sn,
         mp.matrix([t/sn, y/sn, 0])),
    ]
    i, j = pair
    complement = [k for k in range(4) if k not in pair]
    qv = -(waves[i][0]+waves[j][0])
    omega = -(waves[i][1]+waves[j][1])
    qnorm = mp.sqrt(dot(qv, qv))
    basis = {"L": qv/qnorm,
             "Tplane": mp.matrix([-qv[1]/qnorm, qv[0]/qnorm, 0]),
             "Tout": mp.matrix([0, 0, 1])}
    ei = basis[mode]
    vl = vertex([waves[i], waves[j], (qv, omega, ei)])
    vr = vertex([waves[complement[0]], waves[complement[1]],
                 (-qv, -omega, ei)])
    speed = a if mode == "L" else b
    den = omega**2-speed**2*qnorm**2
    return -vl*vr/den

pairs = {
    "(0,3)|(1,2)": (0, 3),
    "(0,1)|(2,3)": (0, 1),
}
expected = {
    ("(0,3)|(1,2)", "L"): (mp.mpf("0.01418906108999610973188"),
                              mp.mpf("-0.717798974072758942")),
    ("(0,3)|(1,2)", "Tplane"): (mp.mpf("-0.0003308230108265824855122"),
                                   mp.mpf("-1.44353126965142838")),
    ("(0,1)|(2,3)", "L"): (mp.mpf("0.003234177420775133754053"),
                              mp.mpf("0.933333333333333333")),
    ("(0,1)|(2,3)", "Tplane"): (mp.mpf("0"), mp.mpf("0.905733333333333333")),
}

def close(x, target, tol="1e-22"):
    return abs(x-target) < mp.mpf(tol)

for channel_name, pair in pairs.items():
    for external in ("in", "out"):
        for mode in ("L", "Tplane", "Tout"):
            f = lambda y: channel(y, pair, mode, external)
            vl0, vr0, den0 = f(mp.mpf(0))
            vl1 = mp.diff(lambda y: f(y)[0], mp.mpf(0))
            vr1 = mp.diff(lambda y: f(y)[1], mp.mpf(0))
            numerator1 = -(vl1*vr0+vl0*vr1)
            slope = numerator1/den0
            assert abs(den0) > mp.mpf("1e-8")
            if external == "out":
                # Um vértice contém exatamente uma polarização z e zera.
                assert abs(vl0*vr0) < mp.mpf("1e-35")
                assert abs(numerator1) < mp.mpf("1e-35")
            elif mode == "Tout":
                assert abs(vl0*vr0) < mp.mpf("1e-35")
                assert abs(numerator1) < mp.mpf("1e-35")
            else:
                target_slope, target_den = expected[(channel_name, mode)]
                assert close(slope, target_slope)
                assert close(den0, target_den)

# Checagem com solução on-shell não truncada em dois valores pequenos de y.
for channel_name, pair in pairs.items():
    for mode in ("L", "Tplane", "Tout"):
        for yy in (mp.mpf("1e-4"), mp.mpf("5e-5")):
            ratio = exact_channel(yy, pair, mode, "in")/yy
            if mode == "Tout" or (channel_name == "(0,1)|(2,3)" and mode == "Tplane"):
                assert abs(ratio) < mp.mpf("1e-30")
            else:
                target = expected[(channel_name, mode)][0]
                assert close(ratio, target, "2e-8")

print("PASS: os seis denominadores cruzados (dois canais x três modos) são não nulos.")
print("PASS: canal (0,3)|(1,2), externa T no plano:")
print("  M_L/y ->", mp.nstr(expected[("(0,3)|(1,2)", "L")][0], 24))
print("  M_Tplane/y ->", mp.nstr(expected[("(0,3)|(1,2)", "Tplane")][0], 24))
print("PASS: canal (0,1)|(2,3), externa T no plano:")
print("  M_L/y ->", mp.nstr(expected[("(0,1)|(2,3)", "L")][0], 24))
print("  modos T internos têm produto nulo neste canal.")
print("PASS: externa T fora do plano: produtos nulos nos dois canais.")
print("PASS: confirmação em y != 0 com solução on-shell não truncada.")
print("Escopo: ponto não-COM, parâmetros da Etapa 113, canais cruzados;")
print("não inclui contato quártico nem soma total da amplitude.")
