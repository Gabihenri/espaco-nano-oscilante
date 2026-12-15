"""Etapa 131: varredura da família t=c2/c1 na raiz angular.

Requer mpmath. Resultados numéricos de alta precisão; não constitui
certificado intervalar nem prova global de ausência de raízes.
"""
import mpmath as mp
mp.mp.dps = 60
a, b = 1/mp.sqrt(3), mp.mpf(4)/5
P, Q = mp.mpf(1), mp.mpf(7)/10

def dot(x, z):
    return sum(x[i]*z[i] for i in range(3))

def outer(x, z):
    return mp.matrix([[x[i]*z[j] for j in range(3)] for i in range(3)])

def vertex3(waves, c1, c2):
    total = 0
    for i in range(3):
        j, k = [n for n in range(3) if n != i]
        ki, wi, ei = waves[i]
        kj, wj, ej = waves[j]
        kk, wk, ek = waves[k]
        A = 1j*(outer(ki, ei)+outer(ei, ki))
        D = (wj*wk-dot(kj, kk))*(outer(ej, ek)+outer(ek, ej))
        tr = lambda M: sum(M[n,n] for n in range(3))
        total += 2*c1*tr(A)*tr(D)+2*c2*tr(A*D)
    return total

def evaluate(t):
    c1, c2 = mp.mpf(1), mp.mpf(t)
    x = -(2*c1+c2)/(6*c1+7*c2)
    if not (-1 < x < 1):
        raise ValueError("raiz angular fora do intervalo aberto")
    delta = mp.acos(x)

    def data(theta):
        q = mp.matrix([Q*mp.cos(delta), Q*mp.sin(delta), 0])
        ang = delta+theta
        def energy(S):
            s = mp.matrix([S*mp.cos(ang), S*mp.sin(ang), 0])
            r = mp.matrix([-P+q[0]-s[0], q[1]-s[1], 0])
            return b*mp.sqrt(dot(r,r))+a*S-a*(P+Q)
        S = mp.findroot(energy, (mp.mpf("0.4"), mp.mpf("0.6")))
        s = mp.matrix([S*mp.cos(ang), S*mp.sin(ang), 0])
        p = mp.matrix([-P,0,0])
        r = mp.matrix([p[i]+q[i]-s[i] for i in range(3)])
        qi = mp.matrix([q[i]-s[i] for i in range(3)])
        nr, ns, ni = mp.sqrt(dot(r,r)), mp.sqrt(dot(s,s)), mp.sqrt(dot(qi,qi))
        ep, eq = mp.matrix([-1,0,0]), mp.matrix([q[i]/Q for i in range(3)])
        mr = mp.matrix([-r[i] for i in range(3)])
        emr = mp.matrix([-mr[1]/nr,mr[0]/nr,0])
        ms = mp.matrix([-s[i] for i in range(3)])
        ems = mp.matrix([s[i]/ns for i in range(3)])
        eint = mp.matrix([qi[i]/ni for i in range(3)])
        omega = b*nr-a*P
        vl = vertex3([(p,a*P,ep),(mr,-b*nr,emr),(qi,omega,eint)],c1,c2)
        vr = vertex3([(q,a*Q,eq),(ms,-a*ns,ems),
                      (mp.matrix([-qi[i] for i in range(3)]),-omega,eint)],c1,c2)
        return S, vl, vr

    S0, vl0, vr0 = data(mp.mpf(0))
    assert abs(vl0) < mp.mpf("1e-45")
    assert 0 < S0/Q < 1
    vlp = mp.diff(lambda th: data(th)[1], mp.mpf(0))
    np = vlp*vr0
    return x, mp.acos(x), S0/Q, vlp, vr0, np

# Amostra no ramo on-shell admissível identificado numericamente.
samples = ["-2","-1.8","-1.6","-1.5","-1.4","-1.3",
           "-1.2","-1.1","-1.05","-1.02","-1.01"]
rows = []
for t in samples:
    x, delta, lam, vlp, vr0, np = evaluate(t)
    assert mp.re(np) < 0 and abs(mp.im(np)) < mp.mpf("1e-45")
    rows.append((mp.mpf(t), x, delta, lam, mp.re(np), mp.im(vr0)))

# Conferência do ponto da Etapa 130, t=-1.1.
ref = rows[7]
assert abs(ref[4]-mp.mpf("-0.09750543488889476102924514975759410344811")) < mp.mpf("1e-35")

print("t | cos(delta*) | delta* | lambda* | N_L'(0) | Im V_R(0)")
for row in rows:
    print(" | ".join(mp.nstr(v, 22) for v in row))
print("PASS: N_L'(0) permaneceu negativo em todos os pontos amostrados.")
print("Limite t -> -1-: delta* -> 0 e c1+c2 -> 0; V_R(0) e N_L'(0) tendem a zero.")
print("AVISO: a varredura não prova ausência de zeros interiores entre os pontos.")
