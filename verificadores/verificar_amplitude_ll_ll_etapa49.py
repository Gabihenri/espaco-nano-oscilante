"""Verificação exata do canal LL -> LL a 90 graus (etapa 49).

Convenções: ondas externas todas entrando; pernas 3,4 representam estados
de saída com energia e momento invertidos. O sinal da amplitude de troca
segue iV1 * iV2 * i/D = -i(V1 V2/D).
"""
import sympy as sp

I = sp.I
c1, c2 = sp.Rational(1,2), sp.Integer(1)
Z = sp.Rational(9,10)
Lambda4_over_b = sp.Integer(100)
cT2, cL2 = sp.Rational(43,45), sp.Rational(13,15)

# Set b=1 and k=1; amplitudes scale as k^4/b.
# Embed the scattering plane in R^3; all vectors have zero z component.
momenta = [
    sp.Matrix([1,0,0]),    # incoming +x
    sp.Matrix([-1,0,0]),  # incoming -x
    sp.Matrix([0,-1,0]),  # outgoing physical +y, crossed to all-incoming
    sp.Matrix([0,1,0]),    # outgoing physical -y, crossed to all-incoming
]
# Longitudinal polarization axes are defined by physical external momenta.
pols = [
    sp.Matrix([1,0,0]),
    sp.Matrix([-1,0,0]),
    sp.Matrix([0,1,0]),
    sp.Matrix([0,-1,0]),
]
energies = [
    sp.sqrt(cL2), sp.sqrt(cL2),
    -sp.sqrt(cL2), -sp.sqrt(cL2)
]

def trace(M):
    return sp.trace(M)

def deltaB1(momentum, polarization):
    # q_phys = sqrt(b) = 1 in the chosen units.
    return I*(momentum*polarization.T + polarization*momentum.T)

def deltaB2(ka, ea, wa, kb, eb, wb):
    # Cross term bilinear in two distinct external waves.
    spatial = -(ka*kb.T + kb*ka.T)*(ea.dot(eb))
    temporal = wa*wb*(ea*eb.T + eb*ea.T)
    return spatial + temporal

def cubic_vertex(a, b, q_internal, e_internal, omega_internal):
    legs = [
        (momenta[a], pols[a], energies[a]),
        (momenta[b], pols[b], energies[b]),
        (q_internal, e_internal, omega_internal),
    ]
    coefficient = 0
    for i in range(3):
        j, ell = [n for n in range(3) if n != i]
        ka, ea, wa = legs[i]
        kb, eb, wb = legs[j]
        kc, ec, wc = legs[ell]
        A = deltaB1(ka, ea)
        D = deltaB2(kb, eb, wb, kc, ec, wc)
        coefficient += c1*trace(A)*trace(D) + c2*trace(A*D)
    return sp.simplify(2*coefficient/(Lambda4_over_b*Z**sp.Rational(3,2)))

def quartic_contact():
    pairings = [
        ((0,1),(2,3)),
        ((0,2),(1,3)),
        ((0,3),(1,2)),
    ]
    coefficient = 0
    for (a,b),(c,d) in pairings:
        Dab = deltaB2(momenta[a],pols[a],energies[a],
                      momenta[b],pols[b],energies[b])
        Dcd = deltaB2(momenta[c],pols[c],energies[c],
                      momenta[d],pols[d],energies[d])
        coefficient += 2*(
            c1*trace(Dab)*trace(Dcd) + c2*trace(Dab*Dcd)
        )/(Lambda4_over_b*Z**2)
    return sp.simplify(coefficient)

def exchange_channel(pair_left, pair_right):
    a,b = pair_left
    c,d = pair_right
    Q = -(momenta[a] + momenta[b])
    Omega = -(energies[a] + energies[b])
    Q2 = sp.simplify(Q.dot(Q))
    if Q2 == 0:
        return sp.Integer(0), {"Q2":Q2, "Omega":Omega}

    qhat = Q/sp.sqrt(Q2)
    # One transverse basis vector in the scattering plane.
    that = sp.Matrix([-qhat[1], qhat[0], 0])
    # The second transverse vector is z-hat; its vertex vanishes by planarity.
    JL = cubic_vertex(a,b,Q,qhat,Omega)
    JL2 = cubic_vertex(c,d,-Q,qhat,-Omega)
    JT = cubic_vertex(a,b,Q,that,Omega)
    JT2 = cubic_vertex(c,d,-Q,that,-Omega)
    JTz = cubic_vertex(a,b,Q,sp.Matrix([0,0,1]),Omega)
    JTz2 = cubic_vertex(c,d,-Q,sp.Matrix([0,0,1]),-Omega)

    DL = sp.simplify(Omega**2 - cL2*Q2)
    DT = sp.simplify(Omega**2 - cT2*Q2)

    # M_exchange = - V_left V_right / inverse_propagator.
    raw = JL*JL2/DL + JT*JT2/DT + JTz*JTz2/DT
    amplitude = sp.simplify(-raw)
    return amplitude, {
        "Q2":Q2, "Omega":Omega, "JL":sp.simplify(JL),
        "JL2":sp.simplify(JL2), "JT":sp.simplify(JT),
        "JT2":sp.simplify(JT2), "JTz":sp.simplify(JTz),
        "JTz2":sp.simplify(JTz2), "DL":DL, "DT":DT,
        "raw_VV_over_D":sp.simplify(raw)
    }

M_contact = quartic_contact()
channels = [
    exchange_channel((0,1),(2,3)), # s
    exchange_channel((0,2),(1,3)), # t
    exchange_channel((0,3),(1,2)), # u
]
M_s, M_t, M_u = [x[0] for x in channels]
M_exchange = sp.simplify(M_s+M_t+M_u)
M_total = sp.simplify(M_contact+M_exchange)

assert M_contact == sp.Rational(1496,6075)
assert M_s == 0
assert M_t == sp.Rational(6272,710775)
assert M_u == sp.Rational(6272,710775)
assert M_exchange == sp.Rational(12544,710775)
assert M_total == sp.Rational(187576,710775)

for name, value in [
    ("contact",M_contact),("s",M_s),("t",M_t),("u",M_u),
    ("exchange",M_exchange),("total",M_total)
]:
    print(f"{name} = {value} = {sp.N(value,12)}")

print("t-channel internal details:", channels[1][1])
print("u-channel internal details:", channels[2][1])
