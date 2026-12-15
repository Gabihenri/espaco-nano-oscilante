"""Etapa 130 — expansão transversal no zero angular de V_L.

Executar:
    python verificadores/verificar_expansao_transversal_etapa130.py

Calcula os vértices cúbicos diretamente em pontos on-shell fora da curva
D_L=0. Usa mpmath em alta precisão; resultados numéricos, não prova
formal por aritmética intervalar.
"""
import mpmath as mp

mp.mp.dps = 70
a, b = 1/mp.sqrt(3), mp.mpf(4)/5
P, Q = mp.mpf(1), mp.mpf(7)/10
c1, c2 = mp.mpf(-1), mp.mpf(11)/10

# Raiz angular algébrica da Etapa 129: cos(delta*)=9/17.
delta = mp.acos(mp.mpf(9)/17)

def dot(x, z):
    return sum(x[i]*z[i] for i in range(3))

def outer(x, z):
    return mp.matrix([[x[i]*z[j] for j in range(3)] for i in range(3)])

def trace(M):
    return sum(M[i, i] for i in range(3))

def vertex3(waves):
    total = 0
    for i in range(3):
        j, k = [n for n in range(3) if n != i]
        ki, wi, ei = waves[i]
        kj, wj, ej = waves[j]
        kk, wk, ek = waves[k]
        A = 1j*(outer(ki, ei)+outer(ei, ki))
        D = (wj*wk-dot(kj, kk))*(outer(ej, ek)+outer(ek, ej))
        total += 2*c1*trace(A)*trace(D)+2*c2*trace(A*D)
    return total

def on_shell_data(theta):
    q = mp.matrix([Q*mp.cos(delta), Q*mp.sin(delta), 0])
    angle_s = delta+theta

    def energy_residual(S):
        s = mp.matrix([S*mp.cos(angle_s), S*mp.sin(angle_s), 0])
        r = mp.matrix([-P+q[0]-s[0], q[1]-s[1], 0])
        return b*mp.sqrt(dot(r,r))+a*S-a*(P+Q)

    S = mp.findroot(energy_residual, (mp.mpf("0.4"), mp.mpf("0.6")))
    s = mp.matrix([S*mp.cos(angle_s), S*mp.sin(angle_s), 0])
    p = mp.matrix([-P, 0, 0])
    r = mp.matrix([p[i]+q[i]-s[i] for i in range(3)])
    qint = mp.matrix([q[i]-s[i] for i in range(3)])

    nr, ns, nq = mp.sqrt(dot(r,r)), mp.sqrt(dot(s,s)), mp.sqrt(dot(qint,qint))
    e_p = mp.matrix([-1,0,0])
    e_q = mp.matrix([q[i]/Q for i in range(3)])

    # All momenta enter the cubic vertices.
    minus_r = mp.matrix([-r[i] for i in range(3)])
    e_minus_r = mp.matrix([-minus_r[1]/nr, minus_r[0]/nr, 0])
    minus_s = mp.matrix([-s[i] for i in range(3)])
    e_minus_s = mp.matrix([s[i]/ns for i in range(3)])
    e_int = mp.matrix([qint[i]/nq for i in range(3)])

    omega_int = b*nr-a*P
    VL = vertex3([
        (p, a*P, e_p),
        (minus_r, -b*nr, e_minus_r),
        (qint, omega_int, e_int),
    ])
    VR = vertex3([
        (q, a*Q, e_q),
        (minus_s, -a*ns, e_minus_s),
        (mp.matrix([-qint[i] for i in range(3)]), -omega_int, e_int),
    ])
    D = omega_int**2-a**2*nq**2
    return S, VL, VR, D, VL*VR, nr, nq

# The on-pole root is physically admissible.
S0, VL0, VR0, D0, N0, rnorm0, qintnorm0 = on_shell_data(mp.mpf(0))
lam0 = S0/Q
assert 0 < lam0 < 1
assert rnorm0 > 0 and qintnorm0 > 0
assert abs(D0) < mp.mpf("1e-55")
assert abs(VL0) < mp.mpf("1e-55")
assert abs(VR0-(-1j*mp.mpf(
    "0.1239948345247661173932720192372650321944"
))) < mp.mpf("1e-35")

VLp = mp.diff(lambda th: on_shell_data(th)[1], mp.mpf(0))
Np = mp.diff(lambda th: on_shell_data(th)[4], mp.mpf(0))
D2 = mp.diff(lambda th: on_shell_data(th)[3], mp.mpf(0), 2)/2
Mcoef = -Np/D2

assert abs(VLp-(-1j*mp.mpf(
    "0.7863669100620438008686885512532113592579"
))) < mp.mpf("1e-30")
assert abs(Np-mp.mpf(
    "-0.09750543488889476102924514975759410344811"
)) < mp.mpf("1e-30")
assert abs(D2-mp.mpf(
    "-0.1070027627778911152625566085077429799909"
)) < mp.mpf("1e-30")
assert abs(Mcoef-(-mp.mpf(
    "0.9112422180284237501531860529341715237837"
))) < mp.mpf("1e-30")

# Two-sided convergence of N/theta and D/theta^2.
for h in (mp.mpf("1e-3"), mp.mpf("5e-4"), mp.mpf("1e-4"), -mp.mpf("1e-4")):
    _, _, _, D, N, _, _ = on_shell_data(h)
    assert abs(N/h-Np) < mp.mpf("7e-5")
    assert abs(D/h**2-D2) < mp.mpf("1e-4")

print("delta* =", mp.nstr(delta, 45))
print("S0 =", mp.nstr(S0, 45))
print("lambda* =", mp.nstr(lam0, 45))
print("V_L'(0) =", mp.nstr(VLp, 45))
print("V_R(0) =", mp.nstr(VR0, 45))
print("N_L'(0) =", mp.nstr(Np, 45))
print("D_L(theta)/theta^2 ->", mp.nstr(D2, 45))
print("M_L(theta)*theta ->", mp.nstr(Mcoef, 45))
print("PASS: admissible angular zero, linear numerator, quadratic denominator.")
