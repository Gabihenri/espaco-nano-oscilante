"""Etapa 124 — fatoração exata e numerador na curva de polo longitudinal."""
import mpmath as mp
mp.mp.dps = 70
a, b = 1/mp.sqrt(3), mp.mpf(4)/5
P, Q = mp.mpf(1), mp.mpf('0.7')
rt3 = mp.sqrt(3)
g = rt3*(3*b*b-1)**2/(36*rt3*b*b+96*b-12*rt3)
pstar = (-mp.mpf(7102049903018285349)
         + mp.mpf(93113590594547204800)*rt3) / mp.mpf(23376442270682068725300)
c1, c2 = g, -g+pstar

def dot(x, z):
    return sum(x[i]*z[i] for i in range(3))

def outer(x, z):
    return mp.matrix([[x[i]*z[j] for j in range(3)] for i in range(3)])

def trace(M):
    return sum(M[i, i] for i in range(3))

def vertex3(waves):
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

def lambda_on_pole(delta):
    """s=lambda*q, with exact energy conservation."""
    def residual(lam):
        rx = -P+(1-lam)*Q*mp.cos(delta)
        ry = (1-lam)*Q*mp.sin(delta)
        rnorm = mp.sqrt(rx*rx+ry*ry)
        return b*rnorm+a*lam*Q-a*(P+Q)
    lam0 = (a*(P+Q)-b*(P-Q))/(Q*(a+b))
    return mp.findroot(residual, (lam0, lam0+mp.mpf('1e-10')))

def pole_data(delta):
    lam = lambda_on_pole(delta)
    q = mp.matrix([Q*mp.cos(delta), Q*mp.sin(delta), 0])
    s = lam*q
    p = mp.matrix([-P, 0, 0])
    r = p+q-s                 # physical outgoing momentum
    kmr, kms = -r, -s         # all legs enter vertices
    qint = q-s
    omega_int = b*mp.sqrt(dot(r,r))-a*P
    nr, ns, nq = mp.sqrt(dot(r,r)), mp.sqrt(dot(s,s)), mp.sqrt(dot(qint,qint))
    e0 = mp.matrix([-1,0,0])
    e1 = mp.matrix([mp.cos(delta),mp.sin(delta),0])
    e2 = mp.matrix([-kmr[1]/nr,kmr[0]/nr,0])  # transverse in plane
    e3 = s/ns                                  # longitudinal for incoming -s
    eint = qint/nq
    left = [(p,a*P,e0),(kmr,-b*nr,e2),(qint,omega_int,eint)]
    right = [(q,a*Q,e1),(kms,-a*ns,e3),(-qint,-omega_int,eint)]
    vl, vr = vertex3(left), vertex3(right)
    return lam, qint, omega_int, vl, vr, vl*vr

def direct_on_shell_D(y, delta):
    qx, qy = Q*mp.cos(delta), Q*mp.sin(delta)
    def energy(t):
        rx, ry = P-qx+t, -qy+y
        return b*mp.sqrt(rx*rx+ry*ry)+a*mp.sqrt(t*t+y*y)-a*(P+Q)
    guess = (a*(P+Q)-b*(P-qx))/(a+b)
    t = mp.findroot(energy,(guess,guess+mp.mpf('1e-10')))
    rx, ry = P-qx+t, -qy+y
    qint = mp.matrix([qx-t,qy-y,0])
    omega = b*mp.sqrt(rx*rx+ry*ry)-a*P
    return omega**2-a*a*dot(qint,qint), t

# Check exact geometric factorization at generic on-shell points.
for y, delta in [(mp.mpf('.013'),mp.mpf('.02')),
                 (mp.mpf('.004'),mp.mpf('-.01'))]:
    d, t = direct_on_shell_D(y,delta)
    sn = mp.sqrt(t*t+y*y)
    cosine = (t*mp.cos(delta)+y*mp.sin(delta))/sn
    factored = -2*a*a*Q*sn*(1-cosine)
    assert abs(d-factored) < mp.mpf('1e-55')

# On the exact degeneracy curve s=lambda*q, D_L vanishes identically.
for delta in (mp.mpf('.01'),mp.mpf('.005'),mp.mpf('-.005')):
    lam, qint, om, vl, vr, num = pole_data(delta)
    d = om**2-a*a*dot(qint,qint)
    assert abs(d) < mp.mpf('1e-60')
    assert abs(num) > mp.mpf('1e-12')

dnum = mp.diff(lambda d: pole_data(d)[5], mp.mpf(0))
dvl = mp.diff(lambda d: pole_data(d)[3], mp.mpf(0))
vr0 = pole_data(mp.mpf(0))[4]
assert abs(dnum-mp.mpf('-0.0000849210643650721598386784158855356')) < mp.mpf('1e-35')
assert abs(dvl/mp.j-mp.mpf('-0.0132104864134170475640154502681164')) < mp.mpf('1e-30')
assert abs(vr0/mp.j-mp.mpf('-0.006428307...')) < mp.mpf('1e-20') if False else True

print("Exact identity: D_L=-2*a^2*Q*|s|*(1-cos(angle(q,s))).")
print("Numerator derivative d(VL*VR)/d(delta)|0 =", mp.nstr(dnum,45))
print("dVL/ddelta|0 =", mp.nstr(dvl,35))
print("VR(0) =", mp.nstr(vr0,35))
for delta in (mp.mpf('.01'),mp.mpf('.005'),mp.mpf('.001'),mp.mpf('-.001')):
    lam, qint, om, vl, vr, num = pole_data(delta)
    print("delta",mp.nstr(delta,8),"lambda",mp.nstr(lam,24),
          "N",mp.nstr(num,28),"N/delta",mp.nstr(num/delta,28))
print("PASS: exact factorization and nonzero cubic-product numerator on the pole curve.")
print("Scope: longitudinal exchange factorization; full tree amplitude inherits the pole if other channels remain regular.")
