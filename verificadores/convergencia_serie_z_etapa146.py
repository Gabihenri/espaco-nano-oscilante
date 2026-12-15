"""Etapa 146 — teste numérico de convergência das séries em z.

Requer mpmath. Executar da raiz do repositório:
    python verificadores/convergencia_serie_z_etapa146.py

A função de referência é a derivada angular do vértice matricial 3x3.
mp.taylor calcula coeficientes numéricos em z=0; não se trata de uma
prova simbólica dos coeficientes de ordem superior.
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

def reference_derivative(z):
    t = -1-z*z
    x = -(t+2)/(7*t+6)
    y = mp.sqrt(1-x*x)
    S0 = (426-143*t-80*mp.sqrt(3)*mp.sqrt(-51*t*t-160*t-84))/(230*(7*t+6))
    R0 = (17-10*S0)/(8*mp.sqrt(3))
    Sdot = b*P*S0*y/(a*R0-b*(Q-S0-x))

    def along_theta(theta):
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

    return mp.diff(along_theta, mp.mpf(0))

if __name__ == "__main__":
    coeff = mp.taylor(reference_derivative, mp.mpf(0), 6)
    A = mp.mpf("13.341307688620180051472688580714924611355137786688359770709635239441354259930778414")
    assert abs(mp.im(coeff[2])-A) < mp.mpf("1e-70")
    assert abs(coeff[0]) < mp.mpf("1e-70")
    assert abs(coeff[1]) < mp.mpf("1e-70")
    assert abs(coeff[3]) < mp.mpf("1e-70")
    assert abs(coeff[5]) < mp.mpf("1e-70")

    print("Taylor coefficients of d_theta V_L(z) at z=0:")
    for k, ck in enumerate(coeff):
        print(f"c[{k}] =", mp.nstr(ck, 35))
    print("\nz | exact reference | error N=4 | error N=5 | error N=6 | error N=7")
    for zs in ("0.015", "0.04", "0.09", "0.17"):
        z = mp.mpf(zs)
        exact = reference_derivative(z)
        errors = []
        for N in (4,5,6,7):
            approx = sum(coeff[k]*z**k for k in range(min(N,len(coeff))))
            errors.append(abs(exact-approx))
        print(zs, mp.nstr(exact,22), *(mp.nstr(e,9) for e in errors))

    # N=5 and N=6 include the same nonzero terms through z^4;
    # the z^5 coefficient is numerically zero. N=7 adds z^6.
    assert abs(coeff[5]) < mp.mpf("1e-70")
    assert abs(coeff[6]) > mp.mpf("1")
    print("\nPASS: coefficient A and numerical truncation-convergence checks.")
