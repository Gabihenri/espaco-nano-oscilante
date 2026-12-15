"""Etapa 147 — auditoria da dependência em z e teste dos termos ímpares.

Requer sympy e mpmath. Executar da raiz:
    python verificadores/auditoria_paridade_z_etapa147.py

A identidade algébrica de y é exata. Os coeficientes de Taylor são
calculados numericamente e não constituem prova de paridade.
"""
import sympy as sp
import mpmath as mp

u, z = sp.symbols("u z", nonnegative=True)
x = (1-u)/(1+7*u)
y2 = sp.factor(1-x**2)
y_exact = 4*z*sp.sqrt(1+3*z**2)/(1+7*z**2)
assert sp.simplify(y2 - y_exact.subs(z**2, u)**2) == 0
print("Identidade exata:")
print("x =", x)
print("1-x^2 =", y2)
print("y(z) =", y_exact, " para z>0")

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

def reference_derivative(zv):
    t = -1-zv*zv
    xv = -(t+2)/(7*t+6)
    yv = mp.sqrt(1-xv*xv)
    S0 = (426-143*t-80*mp.sqrt(3)*mp.sqrt(-51*t*t-160*t-84))/(230*(7*t+6))
    R0 = (17-10*S0)/(8*mp.sqrt(3))
    Sdot = b*P*S0*yv/(a*R0-b*(Q-S0-xv))

    def along_theta(theta):
        S = S0+Sdot*theta
        ct, st = mp.cos(theta), mp.sin(theta)
        p = mp.matrix([-P, 0, 0])
        q = mp.matrix([Q*xv, Q*yv, 0])
        s = mp.matrix([S*(ct*xv-st*yv), S*(ct*yv+st*xv), 0])
        r, qi = p+q-s, q-s
        nr, ni = mp.sqrt(dot(r,r)), mp.sqrt(dot(qi,qi))
        mr = -r
        ep = mp.matrix([-1,0,0])
        emr = mp.matrix([-mr[1]/nr,mr[0]/nr,0])
        eint = qi/ni
        waves = [(p,a*P,ep),(mr,-b*nr,emr),(qi,b*nr-a*P,eint)]
        return vertex(waves,t)
    return mp.diff(along_theta, mp.mpf(0))

coeff = mp.taylor(reference_derivative, mp.mpf(0), 6)
print("\nCoeficientes numéricos em z=0:")
for k, ck in enumerate(coeff):
    print(f"c[{k}] =", mp.nstr(ck, 45))

tol = mp.mpf("1e-70")
assert abs(coeff[0]) < tol and abs(coeff[1]) < tol
assert abs(coeff[3]) < tol and abs(coeff[5]) < tol
assert abs(mp.im(coeff[2])-mp.mpf(
    "13.341307688620180051472688580714924611355137786688359770709635239441354259930778414"
)) < tol
print("\nPASS: identidade de y e reprodução numérica dos coeficientes.")
print("ATENÇÃO: os zeros ímpares são numéricos, não prova simbólica.")
