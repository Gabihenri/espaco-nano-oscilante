"""Etapa 120 — soma das polarizações internas no ponto não-COM.

Execute:
    python verificadores/verificar_polarizacoes_nao_com_etapa120.py

Usa mpmath em 50 dígitos e a expressão tensorial do vértice cúbico
derivada na Etapa 54. A curva on-shell é truncada em y^2, suficiente
para os valores e primeiras derivadas no ponto y=0.
"""
import mpmath as mp

mp.mp.dps = 50
a = 1/mp.sqrt(3)
b = mp.mpf(4)/5
P = mp.mpf(1)
Q = mp.mpf(7)/10
rt3 = mp.sqrt(3)
g = rt3*(3*b*b-1)**2/(36*rt3*b*b+96*b-12*rt3)
p_star = (-mp.mpf(7102049903018285349)
          + mp.mpf(93113590594547204800)*rt3) / mp.mpf(23376442270682068725300)
c1, c2 = g, -g+p_star

t0 = (a*(P+Q)-b*(P-Q))/(a+b)
t2 = -(b/(2*(P-Q+t0))+a/(2*t0))/(a+b)

def dot(x, z):
    return sum(x[i]*z[i] for i in range(3))

def outer(x, z):
    return mp.matrix([[x[i]*z[j] for j in range(3)] for i in range(3)])

def trace(M):
    return sum(M[i,i] for i in range(3))

def vertex(waves):
    # Coefficient of three distinct wave amplitudes in F^(3), Etapa 54.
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

def amplitudes(y, external, internal):
    # Local on-shell curve t(y)=t0+t2*y^2+O(y^4).
    t = t0+t2*y*y
    R = P-Q+t
    sn = mp.sqrt(t*t+y*y)
    rn = mp.sqrt(R*R+y*y)
    qn = mp.sqrt((Q-t)**2+y*y)

    def vec(x, z=0):
        return mp.matrix([x, z, mp.mpf(0)])

    pvec, qvec = vec(-P), vec(Q)
    minus_r, minus_s = vec(R, y), vec(-t, -y)
    Qvec = vec(Q-t, -y)
    Omega = b*rn-a*P

    e_p, e_q = vec(-1), vec(1)
    e_sL = vec(t/sn, y/sn)
    e_r = (vec(-y/rn, R/rn) if external == "in"
           else mp.matrix([0, 0, 1]))
    e_QL = Qvec/qn
    e_QTplane = vec(y/qn, (Q-t)/qn)
    e_QTout = mp.matrix([0, 0, 1])
    e_Q = {"L": e_QL, "Tplane": e_QTplane,
           "Tout": e_QTout}[internal]

    left = [(pvec, a*P, e_p), (minus_r, -b*rn, e_r),
            (Qvec, Omega, e_Q)]
    right = [(qvec, a*Q, e_q), (minus_s, -a*sn, e_sL),
             (-Qvec, -Omega, e_Q)]
    VL, VR = vertex(left), vertex(right)

    speed = a if internal == "L" else b
    D = Omega**2-speed**2*qn**2
    return VL, VR, D

def d0(fun):
    return mp.diff(fun, mp.mpf(0))

def close(x, target, tol="1e-25"):
    return abs(x-target) < mp.mpf(tol)

modes = ("L", "Tplane", "Tout")
results = {}
for external in ("in", "out"):
    for mode in modes:
        vl0, vr0, D0 = amplitudes(mp.mpf(0), external, mode)
        vl1 = d0(lambda yy: amplitudes(yy, external, mode)[0])
        vr1 = d0(lambda yy: amplitudes(yy, external, mode)[1])
        results[(external, mode)] = (vl0, vr0, vl1, vr1, D0)

# Longitudinal singular coefficient for the in-plane external polarization.
vl0, vr0, vl1, vr1, _ = results[("in", "L")]
D_L2 = -a*a*Q/t0
N_L1 = -vl1*vr0
M_L_minus1 = N_L1/D_L2
assert abs(vl0) < mp.mpf("1e-35") and abs(vr1) < mp.mpf("1e-35")
assert abs(vl1-1j*mp.mpf("0.081722384982996157256")) < mp.mpf("1e-20")
assert abs(vr0+1j*mp.mpf("0.0064283071574732673697")) < mp.mpf("1e-20")
assert close(M_L_minus1, mp.mpf("0.001212062358228488"))

# In-plane external polarization: transverse in-plane state is regular O(y).
vl0, vr0, vl1, vr1, DT0 = results[("in", "Tplane")]
M_T1 = -vl0*vr1/DT0
assert abs(vl0+1j*mp.mpf("0.015408950938996721493")) < mp.mpf("1e-20")
assert abs(vr0) < mp.mpf("1e-35")
assert abs(vr1+1j*mp.mpf("0.010408238814875451861")) < mp.mpf("1e-20")
assert abs(DT0+mp.mpf("0.0080134978537719453911")) < mp.mpf("1e-20")
assert close(M_T1, -mp.mpf("0.020013737344958106"))

# In-plane external polarization: out-of-plane internal state vanishes.
vl0, vr0, vl1, vr1, _ = results[("in", "Tout")]
assert all(abs(z) < mp.mpf("1e-35") for z in (vl0, vr0, vl1, vr1))

# Out-of-plane external polarization: at least one vertex vanishes
# for each internal polarization, so the channel contribution is zero.
for mode in modes:
    vl0, vr0, vl1, vr1, _ = results[("out", mode)]
    assert abs(vl0*vr0) < mp.mpf("1e-35")
    assert abs(vl1*vr0+vl0*vr1) < mp.mpf("1e-35")

print("PASS: longitudinal internal state retains the 1/y term for in-plane external T.")
print("M_L*y ->", mp.nstr(M_L_minus1, 24))
print("PASS: in-plane internal T contributes only O(y).")
print("M_Tplane/y ->", mp.nstr(M_T1, 24))
print("PASS: out-of-plane internal T has zero product through first order.")
print("PASS: out-of-plane external T gives zero products through first order for all internal states.")
print("D_T(0) =", mp.nstr(DT0, 24))
print("Scope: one non-COM point, one exchange channel, three internal polarizations.")
