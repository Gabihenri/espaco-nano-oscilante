"""Etapa 126 — curva exata e testes na reta EFT c1+c2=0."""
import mpmath as mp
mp.mp.dps = 70
a, b = 1/mp.sqrt(3), mp.mpf(4)/5
P, Q = mp.mpf(1), mp.mpf('0.7')

def dot(x, z):
    return sum(x[i]*z[i] for i in range(3))

def outer(x, z):
    return mp.matrix([[x[i]*z[j] for j in range(3)] for i in range(3)])

def trace(M):
    return sum(M[i, i] for i in range(3))

def vertex3(waves, c1, c2):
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

lam0 = (a*(P+Q)-b*(P-Q))/(Q*(a+b))
lam2 = P*b*(a-b)/(2*Q*a*(a+b))

def lam_curve(delta):
    def residual(lam):
        rx = -P+(1-lam)*Q*mp.cos(delta)
        ry = (1-lam)*Q*mp.sin(delta)
        return b*mp.sqrt(rx*rx+ry*ry)+a*lam*Q-a*(P+Q)
    return mp.findroot(residual, (lam0, lam0+mp.mpf('1e-10')))

def vertices(delta, c1, c2):
    lam = lam_curve(delta)
    q = mp.matrix([Q*mp.cos(delta), Q*mp.sin(delta), 0])
    s = lam*q
    p = mp.matrix([-P, 0, 0])
    r = p+q-s
    kmr, kms, qi = -r, -s, q-s
    om = b*mp.sqrt(dot(r, r))-a*P
    nr, ns, nqi = mp.sqrt(dot(r, r)), mp.sqrt(dot(s, s)), mp.sqrt(dot(qi, qi))
    e0 = mp.matrix([-1, 0, 0])
    e1 = mp.matrix([mp.cos(delta), mp.sin(delta), 0])
    e2 = mp.matrix([-kmr[1]/nr, kmr[0]/nr, 0])
    e3, eint = s/ns, qi/nqi
    left = [(p,a*P,e0),(kmr,-b*nr,e2),(qi,om,eint)]
    right = [(q,a*Q,e1),(kms,-a*ns,e3),(-qi,-om,eint)]
    return vertex3(left,c1,c2), vertex3(right,c1,c2)

# Implicit-curve derivatives, checked independently by differentiating the
# solved numerical curve.
lam2_num = mp.diff(lam_curve, mp.mpf(0), 2)
assert abs(lam_curve(0)-lam0) < mp.mpf('1e-60')
assert abs(lam2_num-lam2) < mp.mpf('1e-35')
assert abs(mp.diff(lam_curve, mp.mpf(0), 1)) < mp.mpf('1e-35')

# On c1+c2=0, compare the two operator contributions to the right vertex.
for delta in map(mp.mpf, ['-0.1','-0.05','-0.01','0','0.01','0.05','0.1']):
    vr10 = vertices(delta, 1, 0)[1]
    vr01 = vertices(delta, 0, 1)[1]
    assert abs(vr10-vr01) < mp.mpf('1e-50')
    vl, vr = vertices(delta, 1, -1)
    assert abs(vr) < mp.mpf('1e-50')
    assert abs(vl*vr) < mp.mpf('1e-50')

# Numerical order of the left vertex at (c1,c2)=(1,-1).
vl3 = mp.diff(lambda x: vertices(x,1,-1)[0], mp.mpf(0), 3)/6
target = -mp.mpf('0.1251878271384870771952901467174578443184')*1j
assert abs(vl3-target) < mp.mpf('1e-35')
for delta in map(mp.mpf, ['0.1','0.05','0.025']):
    vl, vr = vertices(delta,1,-1)
    assert abs(vl/delta**3-vl3) < mp.mpf('4e-5')
    assert abs(vr) < mp.mpf('1e-50')

print("lambda(0) =", mp.nstr(lam0,40))
print("lambda'(0) =", mp.nstr(mp.diff(lam_curve,0,1),20))
print("lambda''(0) =", mp.nstr(lam2,40))
print("V_L(delta)/delta^3 ->", mp.nstr(vl3,40))
print("PASS: high-precision tests on c1+c2=0.")
print("Scope: numerical evidence for the specified kinematics and polarizations;")
print("not a symbolic proof of the identity for all delta or all EFT parameters.")
