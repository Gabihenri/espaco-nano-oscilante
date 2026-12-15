"""Etapa 133 — derivada transversal usando a curva tangente on-shell.

Requer mpmath. A derivada radial S0' é obtida implicitamente de
d[b R(theta)+a S(theta)]/dtheta=0. A curva S0+S0'*theta possui
o mesmo jato de primeira ordem da solução on-shell exata em theta=0.
"""
import mpmath as mp
mp.mp.dps = 70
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

def closed_S0(t):
    disc = -51*t*t-160*t-84
    return (426-143*t-80*mp.sqrt(3)*mp.sqrt(disc))/(230*(7*t+6))

def evaluate(t_value):
    t = mp.mpf(t_value)
    x = -(t+2)/(7*t+6)
    y = mp.sqrt(1-x*x)
    S0 = closed_S0(t)
    R0 = (17-10*S0)/(8*mp.sqrt(3))
    denominator = a*R0-b*(Q-S0-x)
    Sdot = b*P*S0*y/denominator
    assert denominator != 0

    def vertices(theta):
        S = S0+Sdot*theta
        q = mp.matrix([Q*x,Q*y,0])
        s = mp.matrix([
            S*(mp.cos(theta)*x-mp.sin(theta)*y),
            S*(mp.cos(theta)*y+mp.sin(theta)*x), 0])
        p = mp.matrix([-P,0,0])
        r = p+q-s
        qi = q-s
        nr, ns, ni = mp.sqrt(dot(r,r)), mp.sqrt(dot(s,s)), mp.sqrt(dot(qi,qi))
        ep, eq = mp.matrix([-1,0,0]), mp.matrix([x,y,0])
        mr = -r
        emr = mp.matrix([-mr[1]/nr,mr[0]/nr,0])
        ms = -s
        ems = mp.matrix([s[0]/ns,s[1]/ns,0])
        eint = qi/ni
        omega = b*nr-a*P
        vl = vertex3([(p,a*P,ep),(mr,-b*nr,emr),(qi,omega,eint)],t)
        vr = vertex3([(q,a*Q,eq),(ms,-a*ns,ems),(-qi,-omega,eint)],t)
        return vl, vr

    vl0, vr0 = vertices(mp.mpf(0))
    assert abs(vl0) < mp.mpf("1e-45")
    vlprime = mp.diff(lambda th: vertices(th)[0], mp.mpf(0))
    np = vlprime*vr0
    return S0/Q, Sdot, vlprime, vr0, np

samples = ["-2","-1.8","-1.6","-1.5","-1.4","-1.3",
           "-1.2","-1.1","-1.05","-1.02","-1.01"]
expected = [
 "-0.0565433909649551051","-0.370356037953001079",
 "-0.631035540176313454","-0.663236442128578737",
 "-0.611336631618484612","-0.479098925185503540",
 "-0.290191161828383975","-0.0975054348888947610",
 "-0.0281692421774937341","-0.00491232562146791589",
 "-0.0012637225209197141"
]
print("t | lambda | S0' | N_L'(0)")
for ts, target in zip(samples, expected):
    lam, sd, vlp, vr0, np = evaluate(ts)
    assert abs(mp.re(np)-mp.mpf(target)) < mp.mpf("2e-15")
    assert abs(mp.im(np)) < mp.mpf("1e-45")
    print(ts, mp.nstr(lam,18), mp.nstr(sd,18), mp.nstr(np,24))
print("PASS: 11 valores reproduzidos pela derivada implícita e curva tangente.")
