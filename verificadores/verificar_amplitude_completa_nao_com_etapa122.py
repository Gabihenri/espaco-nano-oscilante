"""Etapa 122 — contato quártico e amplitude de árvore no ponto não-COM.

Executar com:
    python verificadores/verificar_amplitude_completa_nao_com_etapa122.py

Convenções:
- todas as pernas externas entram: (p,q,-r,-s);
- q_phys = Lambda4 = Z = 1;
- vértices extraídos das expressões F^(3), F^(4) da Etapa 54;
- M_contato = V4 e M_troca = -V_L V_R / D, conforme Etapas 46/113.
"""
import mpmath as mp

mp.mp.dps = 50
a, b = 1/mp.sqrt(3), mp.mpf(4)/5
P, Q = mp.mpf(1), mp.mpf(7)/10
rt3 = mp.sqrt(3)
g = rt3*(3*b*b-1)**2/(36*rt3*b*b+96*b-12*rt3)
pstar = (-mp.mpf(7102049903018285349)
         + mp.mpf(93113590594547204800)*rt3) / mp.mpf(23376442270682068725300)
c1, c2 = g, -g+pstar
t0 = (a*(P+Q)-b*(P-Q))/(a+b)
t2 = -(b/(2*(P-Q+t0))+a/(2*t0))/(a+b)

def dot(x, z):
    return sum(x[i]*z[i] for i in range(3))

def outer(x, z):
    return mp.matrix([[x[i]*z[j] for j in range(3)] for i in range(3)])

def trace(M):
    return sum(M[i, i] for i in range(3))

def vertex3(waves):
    """Coeficiente cúbico derivado de F^(3), com q_phys=Lambda4=Z=1."""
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

def vertex4(waves):
    """Coeficiente quártico de F^(4), Etapas 46 e 54."""
    pairs = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
    D = {}
    for i, j in [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]:
        ki, wi, ei = waves[i]
        kj, wj, ej = waves[j]
        scalar = wi*wj-dot(ki, kj)
        D[(i,j)] = scalar*(outer(ei,ej)+outer(ej,ei))
    return 2*sum(c1*trace(D[ab])*trace(D[cd])
                 +c2*trace(D[ab]*D[cd]) for ab,cd in pairs)

def exact_t(y):
    """Solução local não truncada da conservação de energia."""
    def residual(t):
        return (b*mp.sqrt((P-Q+t)**2+y*y)
                +a*mp.sqrt(t*t+y*y)-a*(P+Q))
    guess = t0+t2*y*y
    return mp.findroot(residual, (guess, guess+mp.mpf("1e-8")))

def external_waves(y):
    t = exact_t(y)
    R = P-Q+t
    sn, rn = mp.sqrt(t*t+y*y), mp.sqrt(R*R+y*y)
    return [
        (mp.matrix([-P,0,0]), a*P, mp.matrix([-1,0,0])),
        (mp.matrix([Q,0,0]), a*Q, mp.matrix([1,0,0])),
        (mp.matrix([R,y,0]), -b*rn, mp.matrix([-y/rn,R/rn,0])),
        (mp.matrix([-t,-y,0]), -a*sn, mp.matrix([t/sn,y/sn,0])),
    ]

def contact(y):
    return vertex4(external_waves(y))

def exchange(y, pair):
    waves = external_waves(y)
    i, j = pair
    other = [k for k in range(4) if k not in pair]
    Qv = -(waves[i][0]+waves[j][0])
    Om = -(waves[i][1]+waves[j][1])
    Qnorm = mp.sqrt(dot(Qv,Qv))
    basis = (Qv/Qnorm,
             mp.matrix([-Qv[1]/Qnorm,Qv[0]/Qnorm,0]),
             mp.matrix([0,0,1]))
    contributions = []
    denominators = []
    for mode, e in enumerate(basis):
        vl = vertex3([waves[i],waves[j],(Qv,Om,e)])
        vr = vertex3([waves[other[0]],waves[other[1]],(-Qv,-Om,e)])
        speed = a if mode == 0 else b
        D = Om**2-speed**2*Qnorm**2
        denominators.append(D)
        contributions.append(-vl*vr/D)
    return contributions, denominators

def close(x, target, tol="1e-20"):
    return abs(x-target) < mp.mpf(tol)

# Coeficiente singular da troca longitudinal do canal (0,2)|(1,3),
# previamente calculado e verificado nas Etapas 119-120.
C = mp.mpf("0.001212062358228488")

# Contato e canais cruzados têm denominadores regulares e começam em O(y).
contact_slope = mp.diff(contact, mp.mpf(0))
cross_slope = mp.diff(
    lambda y: sum(sum(exchange(y,p)[0]) for p in ((0,3),(0,1))),
    mp.mpf(0))
assert close(contact_slope, "-0.00814333757327723022659285121651")
assert close(cross_slope, "0.0170924154999446610004171687249")

# No ponto y=0, todos os vértices de contato e produtos de troca
# se anulam; isso não elimina o limite não uniforme do canal singular.
assert abs(contact(mp.mpf(0))) < mp.mpf("1e-40")
for pair in ((0,3),(0,1)):
    vals, dens = exchange(mp.mpf(0),pair)
    assert all(abs(v) < mp.mpf("1e-35") for v in vals)
    assert all(abs(d) > mp.mpf("1e-8") for d in dens)
# O canal (0,2)|(1,3) é deliberadamente avaliado apenas em y != 0,
# pois seu denominador longitudinal se anula em y=0 e o quociente tem
# limite direcional C/y, não um valor pontual finito definido por substituição.

# Checagem de convergência do limite y*M_total = C.
for yy in (mp.mpf("1e-4"),mp.mpf("5e-5"),mp.mpf("1e-5")):
    m_contact = contact(yy)
    by_channel = {pair: exchange(yy,pair)[0]
                  for pair in ((0,2),(0,3),(0,1))}
    m_total = m_contact+sum(sum(v) for v in by_channel.values())
    assert abs(yy*m_total-C) < mp.mpf("4e-10")

print("PASS: vértice quártico calculado diretamente de F^(4).")
print("d M_contato/dy (0) =", mp.nstr(contact_slope, 25))
print("PASS: dois canais cruzados regulares e O(y).")
print("d (M_03+M_01)/dy (0) =", mp.nstr(cross_slope, 25))
print("PASS: canal (0,2)|(1,3) mantém coeficiente 1/y =", mp.nstr(C, 25))
print("PASS: y*M_total converge para", mp.nstr(C, 25))
print("Escopo: árvore 2->2, ponto não-COM e polarização externa T no plano.")
print("Não generalizar para outras cinemáticas, parâmetros ou polarizações.")
