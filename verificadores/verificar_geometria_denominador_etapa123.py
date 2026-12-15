"""Etapa 123 — geometria local do denominador no subespaço on-shell 2D.

Coordenadas independentes:
  y = componente transversal do momento final s;
  delta = ângulo do momento incidente q em relação a -p.
A energia final t(y,delta) é resolvida exatamente por mpmath.
"""
import mpmath as mp
mp.mp.dps = 60
a, b = 1/mp.sqrt(3), mp.mpf(4)/5
P, Q = mp.mpf(1), mp.mpf('0.7')
t00 = (a*(P+Q)-b*(P-Q))/(a+b)

def on_shell(y, delta):
    qx, qy = Q*mp.cos(delta), Q*mp.sin(delta)
    def energy(t):
        rx, ry = P-qx+t, -qy+y
        return (b*mp.sqrt(rx*rx+ry*ry)
                + a*mp.sqrt(t*t+y*y) - a*(P+Q))
    guess = (a*(P+Q)-b*(P-qx))/(a+b)
    t = mp.findroot(energy, (guess, guess+mp.mpf('1e-12')))
    rx, ry = P-qx+t, -qy+y
    qix, qiy = qx-t, qy-y
    omega = b*mp.sqrt(rx*rx+ry*ry)-a*P
    D = omega**2-a**2*(qix*qix+qiy*qiy)
    return t, D

def D(y, delta):
    return on_shell(y, delta)[1]

# Hessian at the collinear reference point.
Hyy = mp.diff(lambda yy: D(yy, mp.mpf(0)), mp.mpf(0), 2)
Hdd = mp.diff(lambda dd: D(mp.mpf(0), dd), mp.mpf(0), 2)
Hyd = mp.diff(lambda yy: mp.diff(
    lambda dd: D(yy, dd), mp.mpf(0)), mp.mpf(0))
A = -Hyy/2
det_h = Hyy*Hdd-Hyd**2
slope = Hyd/(2*A)

assert abs(Hyy-mp.mpf('-0.866847466626709497215452157242')) < mp.mpf('1e-25')
assert abs(Hyd-mp.mpf('0.466666666666666666666666666667')) < mp.mpf('1e-25')
assert abs(Hdd-mp.mpf('-0.251229640925465629529521668469')) < mp.mpf('1e-25')
assert abs(slope-t00) < mp.mpf('1e-25')
assert abs(det_h) < mp.mpf('1e-40')

# The quadratic form is rank one:
# D_2 = -A (y - t00*delta)^2.
for yy, dd in [(mp.mpf('1e-3'),mp.mpf('1e-3')),
               (mp.mpf('1e-3'),mp.mpf('2e-3')),
               (mp.mpf('2e-3'),mp.mpf('1e-3'))]:
    approx = -A*(yy-t00*dd)**2
    assert abs(D(yy,dd)-approx) < mp.mpf('2e-12')

# Along the Hessian-null direction y=t00*delta, the quadratic term
# vanishes; record the observed higher-order scaling, not a claimed
# exact zero locus.
vals=[]
for dd in (mp.mpf('1e-2'),mp.mpf('5e-3'),mp.mpf('2.5e-3')):
    yy=t00*dd
    val=D(yy,dd)
    vals.append(val)
    assert val < 0
ratios=[vals[i]/(mp.mpf(['1e-2','5e-3','2.5e-3'][i])**6) for i in range(3)]
# Ratios approach a finite nonzero coefficient near -0.045829.
assert abs(ratios[-1]-mp.mpf('-0.0458289')) < mp.mpf('2e-5')

print("Hyy =", mp.nstr(Hyy, 35))
print("Hyd =", mp.nstr(Hyd, 35))
print("Hdd =", mp.nstr(Hdd, 35))
print("det(H) =", mp.nstr(det_h, 12))
print("Quadratic form: D2 = -A*(y-t00*delta)^2")
print("A =", mp.nstr(A, 35))
print("null direction slope =", mp.nstr(slope, 35))
for dd, val, ratio in zip((mp.mpf('1e-2'),mp.mpf('5e-3'),mp.mpf('2.5e-3')), vals, ratios):
    print("delta =", mp.nstr(dd, 8),
          "D(t00*delta,delta) =", mp.nstr(val, 20),
          "D/delta^6 =", mp.nstr(ratio, 20))
print("PASS: two independent on-shell coordinates and rank-one Hessian.")
print("Scope: denominator only; no claim yet about numerator or full-amplitude singular set.")
