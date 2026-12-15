"""Verificador SymPy da conversão TT <-> LL a 90 graus (etapa 50).

EFT local no limite de fundo congelado, gravidade desligada durante o
espalhamento. A cinemática respeita energia e momento para cT != cL:
p_L/p_T = cT/cL. Todas as pernas entram; pernas de saída são cruzadas.
"""
import sympy as sp

I = sp.I
c1, c2 = sp.Rational(1,2), sp.Integer(1)
Z = sp.Rational(9,10)
L4 = sp.Integer(100)  # Lambda_EFT^4 / b
cT2, cL2 = sp.Rational(43,45), sp.Rational(13,15)
r = sp.sqrt(cT2/cL2)

def tr(M):
    return sp.trace(M)

def A1(kv, ev):
    return I*(kv*ev.T + ev*kv.T)

def D2(ka, ea, wa, kb, eb, wb):
    return -(ka*kb.T + kb*ka.T)*(ea.dot(eb)) + wa*wb*(ea*eb.T + eb*eb.T*0 + eb*ea.T)

def make_process(kind):
    # Incoming momenta are +/- x. Outgoing physical momenta are +/- y.
    # All outgoing legs are crossed in momenta and energies.
    if kind == "TT_to_LL":
        momenta = [
            sp.Matrix([1,0,0]), sp.Matrix([-1,0,0]),
            sp.Matrix([0,-r,0]), sp.Matrix([0,r,0])
        ]
        pols = [
            sp.Matrix([0,0,1]), sp.Matrix([0,0,1]),
            sp.Matrix([0,1,0]), sp.Matrix([0,-1,0])
        ]
        energies = [
            sp.sqrt(cT2), sp.sqrt(cT2),
            -sp.sqrt(cL2)*r, -sp.sqrt(cL2)*r
        ]
    elif kind == "LL_to_TT":
        momenta = [
            sp.Matrix([r,0,0]), sp.Matrix([-r,0,0]),
            sp.Matrix([0,-1,0]), sp.Matrix([0,1,0])
        ]
        pols = [
            sp.Matrix([1,0,0]), sp.Matrix([-1,0,0]),
            sp.Matrix([0,0,1]), sp.Matrix([0,0,1])
        ]
        energies = [
            sp.sqrt(cL2)*r, sp.sqrt(cL2)*r,
            -sp.sqrt(cT2), -sp.sqrt(cT2)
        ]
    else:
        raise ValueError(kind)
    return momenta, pols, energies

def cubic_vertex(momenta, pols, energies, a, b, q_internal, e_internal, omega_internal):
    legs = [
        (momenta[a], pols[a], energies[a]),
        (momenta[b], pols[b], energies[b]),
        (q_internal, e_internal, omega_internal)
    ]
    coefficient = 0
    for i in range(3):
        j, ell = [n for n in range(3) if n != i]
        ka, ea, wa = legs[i]
        kb, eb, wb = legs[j]
        kc, ec, wc = legs[ell]
        coefficient += (
            c1*tr(A1(ka,ea))*tr(D2(kb,eb,wb,kc,ec,wc))
            + c2*tr(A1(ka,ea)*D2(kb,eb,wb,kc,ec,wc))
        )
    return sp.simplify(2*coefficient/(L4*Z**sp.Rational(3,2)))

def contact(momenta, pols, energies):
    coefficient = 0
    pairings = [
        ((0,1),(2,3)), ((0,2),(1,3)), ((0,3),(1,2))
    ]
    for (a,b),(c,d) in pairings:
        Dab = D2(momenta[a],pols[a],energies[a],
                 momenta[b],pols[b],energies[b])
        Dcd = D2(momenta[c],pols[c],energies[c],
                 momenta[d],pols[d],energies[d])
        coefficient += 2*(
            c1*tr(Dab)*tr(Dcd) + c2*tr(Dab*Dcd)
        )/(L4*Z**2)
    return sp.simplify(coefficient)

def exchange(momenta, pols, energies, pair_left, pair_right):
    a,b = pair_left
    c,d = pair_right
    Q = -(momenta[a] + momenta[b])
    Omega = -(energies[a] + energies[b])
    Q2 = sp.simplify(Q.dot(Q))

    if Q2 == 0:
        # At Q=0, the spatial propagator has three degenerate components.
        basis = [
            sp.Matrix([1,0,0]), sp.Matrix([0,1,0]), sp.Matrix([0,0,1])
        ]
        products = []
        for e in basis:
            vl = cubic_vertex(momenta,pols,energies,a,b,Q,e,Omega)
            vr = cubic_vertex(momenta,pols,energies,c,d,-Q,e,-Omega)
            products.append(vl*vr)
        return sp.simplify(-sum(products)/Omega**2)

    qhat = Q/sp.sqrt(Q2)
    that = sp.Matrix([-qhat[1], qhat[0], 0])
    zhat = sp.Matrix([0,0,1])

    vL1 = cubic_vertex(momenta,pols,energies,a,b,Q,qhat,Omega)
    vL2 = cubic_vertex(momenta,pols,energies,c,d,-Q,qhat,-Omega)
    vT1 = cubic_vertex(momenta,pols,energies,a,b,Q,that,Omega)
    vT2 = cubic_vertex(momenta,pols,energies,c,d,-Q,that,-Omega)
    vZ1 = cubic_vertex(momenta,pols,energies,a,b,Q,zhat,Omega)
    vZ2 = cubic_vertex(momenta,pols,energies,c,d,-Q,zhat,-Omega)

    DL = sp.simplify(Omega**2-cL2*Q2)
    DT = sp.simplify(Omega**2-cT2*Q2)
    return sp.simplify(-(
        vL1*vL2/DL + vT1*vT2/DT + vZ1*vZ2/DT
    ))

def calculate(kind):
    momenta, pols, energies = make_process(kind)
    Mc = contact(momenta,pols,energies)
    Ms = exchange(momenta,pols,energies,(0,1),(2,3))
    Mt = exchange(momenta,pols,energies,(0,2),(1,3))
    Mu = exchange(momenta,pols,energies,(0,3),(1,2))
    Me = sp.simplify(Ms+Mt+Mu)
    M = sp.simplify(Mc+Me)
    return Mc, Ms, Mt, Mu, Me, M

forward = calculate("TT_to_LL")
reverse = calculate("LL_to_TT")

expected = (
    -sp.Rational(68456,236925),
    sp.Integer(0),
    -sp.Rational(30976,6725025),
    -sp.Rational(30976,6725025),
    -sp.Rational(61952,6725025),
    -sp.Rational(5213128,17485065)
)
assert tuple(map(sp.simplify,forward)) == expected
assert tuple(map(sp.simplify,reverse)) == expected
assert sp.simplify(r-sp.sqrt(1677)/39) == 0

labels = ["contact","s","t","u","exchange","total"]
print("p_L/p_T =", r, float(r))
for label, value in zip(labels, forward):
    print(f"{label} = {value} = {sp.N(value,14)}")
print("reciprocity TT->LL = LL->TT:", all(
    sp.simplify(a-b)==0 for a,b in zip(forward,reverse)
))
