"""Etapa 148 — prova estrutural da paridade e teste da extensão analítica.

Requer mpmath. Executar da raiz:
    python verificadores/simetria_paridade_etapa148.py

IMPORTANTE: usa y(z)=4*z*sqrt(1+3*z^2)/(1+7*z^2), a extensão
analítica assinada. Não substitua por sqrt(1-x(z)^2)=|y(z)| ao
calcular Taylor bilateral em z=0.
"""
import mpmath as mp

mp.mp.dps = 80
a, b = 1/mp.sqrt(3), mp.mpf(4)/5
P, Q = mp.mpf(1), mp.mpf(7)/10

def dot(v, w):
    return sum(v[i]*w[i] for i in range(3))

def outer(v, w):
    return mp.matrix([[v[i]*w[j] for j in range(3)] for i in range(3)])

def trace(M):
    return sum(M[i, i] for i in range(3))

def vertex(waves, t):
    total = mp.mpc(0)
    for i in range(3):
        j, k = [n for n in range(3) if n != i]
        ki, wi, ei = waves[i]
        kj, wj, ej = waves[j]
        kk, wk, ek = waves[k]
        A = 1j*(outer(ki, ei)+outer(ei, ki))
        C = wj*wk-dot(kj, kk)
        D = C*(outer(ej, ek)+outer(ek, ej))
        total += 2*trace(A)*trace(D)+2*t*trace(A*D)
    return total

def geometry(theta, z):
    t = -1-z*z
    x = -(t+2)/(7*t+6)
    # Signed analytic branch: equals sqrt(1-x^2) for z>0.
    y = 4*z*mp.sqrt(1+3*z*z)/(1+7*z*z)
    S0 = (426-143*t-80*mp.sqrt(3)*mp.sqrt(-51*t*t-160*t-84))/(230*(7*t+6))
    R0 = (17-10*S0)/(8*mp.sqrt(3))
    Sdot = b*P*S0*y/(a*R0-b*(Q-S0-x))
    S = S0+Sdot*theta
    ct, st = mp.cos(theta), mp.sin(theta)

    p = mp.matrix([-P, 0, 0])
    q = mp.matrix([Q*x, Q*y, 0])
    s = mp.matrix([S*(ct*x-st*y), S*(ct*y+st*x), 0])
    r, qi = p+q-s, q-s
    nr, ni = mp.sqrt(dot(r,r)), mp.sqrt(dot(qi,qi))
    mr = -r
    ep = mp.matrix([-1,0,0])
    emr = mp.matrix([-mr[1]/nr,mr[0]/nr,0])
    eint = qi/ni
    waves = [(p,a*P,ep),(mr,-b*nr,emr),(qi,b*nr-a*P,eint)]
    return t, waves

def V(theta, z):
    t, waves = geometry(theta, z)
    return vertex(waves, t)

def dthetaV(z):
    return mp.diff(lambda th: V(th,z), mp.mpf(0))

if __name__ == "__main__":
    # Directly test V(theta,-z) = -V(-theta,z).
    for zs in ("0.01", "0.07", "0.2"):
        z = mp.mpf(zs)
        for ths in ("0.03", "-0.08"):
            th = mp.mpf(ths)
            lhs, rhs = V(th,-z), -V(-th,z)
            err = abs(lhs-rhs)
            assert err < mp.mpf("1e-70"), (zs, ths, err)

    # Its theta derivative is even in z.
    for zs in ("0.01", "0.07", "0.2"):
        z = mp.mpf(zs)
        assert abs(dthetaV(-z)-dthetaV(z)) < mp.mpf("1e-70")

    coeff = mp.taylor(dthetaV, mp.mpf(0), 8)
    A = mp.mpf("13.341307688620180051472688580714924611355137786688359770709635239441354259930778414")
    assert abs(mp.im(coeff[2])-A) < mp.mpf("1e-70")
    for k in (1,3,5,7):
        assert abs(coeff[k]) < mp.mpf("1e-70")

    print("Taylor coefficients of d_theta V(0,z), signed analytic branch:")
    for k, ck in enumerate(coeff):
        print(f"c[{k}] =", mp.nstr(ck, 40))
    print("\nPASS: V(theta,-z)=-V(-theta,z), even derivative, and odd coefficients.")
