"""Etapa 143 — segunda implementação por séries duais e traços matriciais.

Requer SymPy. Executar na raiz do repositório:
    python verificadores/serie_dual_matricial_etapa143.py

A aritmética em z é implementada por convoluções e recorrências de
coeficientes, não por sp.series após cada operação. O vértice é montado
com matrizes 3x3 e traços, sem a identidade escalar da Etapa 139.
"""
import sympy as sp

N = 4                         # coeficientes z^0,...,z^3
z = sp.symbols("z", positive=True)
I = sp.I
sqrt3 = sp.sqrt(3)
a, b = 1/sqrt3, sp.Rational(4, 5)
P, Q = sp.Integer(1), sp.Rational(7, 10)
t_expr = -1-z**2

def trim_expr(expr):
    return sp.expand(sp.series(expr, z, 0, N).removeO())

def coeffs(expr):
    e = trim_expr(expr)
    return tuple(sp.simplify(e.coeff(z, k)) for k in range(N))

def addc(x, y):
    return tuple(sp.expand(x[k]+y[k]) for k in range(N))

def negc(x):
    return tuple(-v for v in x)

def mulc(x, y):
    return tuple(sp.expand(sum(x[j]*y[k-j] for j in range(k+1)))
                 for k in range(N))

def invc(x):
    assert sp.simplify(x[0]) != 0
    out = [1/x[0]]
    for k in range(1, N):
        out.append(sp.expand(-sum(x[j]*out[k-j]
                                    for j in range(1, k+1))/x[0]))
    return tuple(out)

def divc(x, y):
    return mulc(x, invc(y))

def sqrtc(x):
    assert sp.simplify(x[0]) > 0
    out = [sp.sqrt(x[0])]
    for k in range(1, N):
        known = sum(out[j]*out[k-j] for j in range(1, k))
        out.append(sp.expand((x[k]-known)/(2*out[0])))
    return tuple(out)

class DualSeries:
    """(f(z,0), partial_theta f(z,0)) with truncated coefficient arrays."""
    __slots__ = ("v", "d")

    def __init__(self, value=0, derivative=0):
        self.v = coeffs(value) if not isinstance(value, tuple) else value
        self.d = coeffs(derivative) if not isinstance(derivative, tuple) else derivative

    @staticmethod
    def coerce(x):
        return x if isinstance(x, DualSeries) else DualSeries(x)

    def __add__(self, other):
        o = self.coerce(other)
        return DualSeries(addc(self.v,o.v), addc(self.d,o.d))
    __radd__ = __add__

    def __neg__(self):
        return DualSeries(negc(self.v),negc(self.d))

    def __sub__(self, other):
        return self + (-self.coerce(other))

    def __rsub__(self, other):
        return self.coerce(other)-self

    def __mul__(self, other):
        o = self.coerce(other)
        return DualSeries(mulc(self.v,o.v),
                          addc(mulc(self.d,o.v),mulc(self.v,o.d)))
    __rmul__ = __mul__

    def reciprocal(self):
        iv = invc(self.v)
        der = negc(mulc(mulc(iv,self.d),iv))
        return DualSeries(iv,der)

    def __truediv__(self, other):
        return self*self.coerce(other).reciprocal()

    def __rtruediv__(self, other):
        return self.coerce(other)*self.reciprocal()

    def sqrt(self):
        sv = sqrtc(self.v)
        sd = divc(self.d,tuple(2*x for x in sv))
        return DualSeries(sv,sd)

    def simplify(self):
        return DualSeries(tuple(sp.simplify(x) for x in self.v),
                          tuple(sp.simplify(x) for x in self.d))

def dsqrt(x):
    return DualSeries.coerce(x).sqrt()

def vec_add(u,v):
    return [u[i]+v[i] for i in range(3)]

def vec_sub(u,v):
    return [u[i]-v[i] for i in range(3)]

def vec_scale(c,u):
    return [c*x for x in u]

def dot(u,v):
    return sum((u[i]*v[i] for i in range(3)),DualSeries(0))

def outer(u,v):
    return [[u[i]*v[j] for j in range(3)] for i in range(3)]

def mat_add(A,B):
    return [[A[i][j]+B[i][j] for j in range(3)] for i in range(3)]

def mat_scale(c,A):
    return [[c*A[i][j] for j in range(3)] for i in range(3)]

def mat_mul(A,B):
    return [[sum((A[i][k]*B[k][j] for k in range(3)),DualSeries(0))
             for j in range(3)] for i in range(3)]

def trace(A):
    return sum((A[i][i] for i in range(3)),DualSeries(0))

# Exact closed-form on-shell quantities, converted once to coefficient arrays.
x = DualSeries(coeffs(-(t_expr+2)/(7*t_expr+6)))
y = DualSeries(coeffs(sp.sqrt(1-(-(t_expr+2)/(7*t_expr+6))**2)))
S_expr = ((426-143*t_expr-80*sqrt3*
          sp.sqrt(-51*t_expr**2-160*t_expr-84)) /
         (230*(7*t_expr+6)))
S = DualSeries(coeffs(S_expr))
R = (17-10*S)/(8*sqrt3)
den = a*R-b*(Q-S-x)
Sdot = b*S*y/den

zero = DualSeries(0)
one = DualSeries(1)
p = [DualSeries(-1),zero,zero]
q = [Q*x,Q*y,zero]
s = [DualSeries((S*x).v,(Sdot*x-S*y).v),
     DualSeries((S*y).v,(Sdot*y+S*x).v),zero]

r = vec_sub(vec_add(p,q),s)
qi = vec_sub(q,s)

nr = dsqrt(dot(r,r))
ni = dsqrt(dot(qi,qi))
mr = vec_scale(DualSeries(-1),r)

# Polarizations: derivatives are propagated by dual arithmetic.
ep = [DualSeries(-1),zero,zero]
emr = [-mr[1]/nr,mr[0]/nr,zero]
eint = [qi[k]/ni for k in range(3)]

# Verify the geometric and normalization conditions coefficientwise.
assert all(sp.simplify(v.v[k]) == 0 for v in vec_add(vec_sub(p,r),qi)
           for k in range(N))
assert sp.simplify(nr.v[0]-(40*sqrt3-50)/23) == 0
assert sp.simplify(ni.v[0]-(73-40*sqrt3)/23) == 0
assert sp.simplify(den.v[0]-2*sqrt3/3) == 0

waves = [
    (p,DualSeries(a*P),ep),
    (mr,-b*nr,emr),
    (qi,b*nr-a*P,eint),
]

total = DualSeries(0)
for i in range(3):
    j,k = [m for m in range(3) if m != i]
    ki,wi,ei = waves[i]
    kj,wj,ej = waves[j]
    kk,wk,ek = waves[k]
    Ai = mat_scale(I,mat_add(outer(ki,ei),outer(ei,ki)))
    Cjk = wj*wk-dot(kj,kk)
    Djk = mat_scale(Cjk,mat_add(outer(ej,ek),outer(ek,ej)))
    term = 2*trace(Ai)*trace(Djk)+2*DualSeries(coeffs(t_expr))*trace(mat_mul(Ai,Djk))
    total = total+term

c0 = sp.simplify(sp.sqrtdenest(sp.expand(total.d[0])))
c1 = sp.simplify(sp.expand(total.d[1]))
c2 = sp.simplify(sp.sqrtdenest(sp.expand(total.d[2]/I)))
A_exact = -sp.Rational(1094656,2645)+sp.Rational(391424,1587)*sqrt3

assert c0 == 0
assert c1 == 0
assert sp.simplify(c2-A_exact) == 0

print("PASS: independent matrix/dual-series implementation.")
print("The angular derivative of s is explicitly propagated into r and q_i.")
print("c0 =",c0)
print("c1 =",c1)
print("c2/i =",A_exact)
print("A decimal =",sp.N(A_exact,50))
print("The calculation uses coefficient recurrences and explicit 3x3 traces.")
