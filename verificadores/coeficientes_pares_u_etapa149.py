"""Etapa 149 — coeficientes pares em u=z^2 e reconhecimento PSLQ.

Requer mpmath. Executar da raiz:
    python verificadores/coeficientes_pares_u_etapa149.py

Os valores numéricos são obtidos por Taylor de alta precisão.
Relações PSLQ são conjecturas experimentais, nunca provas de identidade.
"""
import mpmath as mp

mp.mp.dps = 100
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

def F(z):
    t = -1-z*z
    x = -(t+2)/(7*t+6)
    # Signed analytic continuation; essential for Taylor at z=0.
    y = 4*z*mp.sqrt(1+3*z*z)/(1+7*z*z)
    S0 = (426-143*t-80*mp.sqrt(3)*mp.sqrt(-51*t*t-160*t-84))/(230*(7*t+6))
    R0 = (17-10*S0)/(8*mp.sqrt(3))
    Sdot = b*P*S0*y/(a*R0-b*(Q-S0-x))

    def V(theta):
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
        return vertex(waves,t)

    return mp.diff(V, mp.mpf(0))

if __name__ == "__main__":
    coeff = mp.taylor(F, mp.mpf(0), 12)
    print("F(z)=sum c_k z^k; only even k survive by Etapa 148.")
    for k in (2,4,6,8,10,12):
        print(f"c[{k}] =", mp.nstr(coeff[k], 75))

    print("\nPSLQ relations [c_k, 1, sqrt(3)] (candidate only):")
    for k in (2,4,6,8,10,12):
        v = mp.im(coeff[k])
        rel = mp.pslq(mp.matrix([v, mp.mpf(1), mp.sqrt(3)]),
                      tol=mp.mpf("1e-80"),
                      maxcoeff=10**12, maxsteps=10000)
        print(k, rel)

    # Numerical sanity checks on the known leading coefficient.
    A = mp.mpf("13.341307688620180051472688580714924611355137786688359770709635239441354259930778414")
    assert abs(mp.im(coeff[2])-A) < mp.mpf("1e-90")
    for k in (1,3,5,7,9,11):
        assert abs(coeff[k]) < mp.mpf("1e-85")
    print("\nPASS: high-precision series and exact-parity consistency checks.")
