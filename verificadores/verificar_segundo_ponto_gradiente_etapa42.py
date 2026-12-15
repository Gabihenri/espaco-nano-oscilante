"""Exact SymPy audit of a second accelerated/sub-luminal EFT point.

Units: M_Pl=b=q=1, Lambda=0; x=c1*b/Lambda_EFT**4=1/200,
y=c2*b/Lambda_EFT**4=1/100. r=k**2/(a**2*b)=k**2/q**2.
"""
import sympy as sp

r = sp.symbols("r", positive=True)
x = sp.Rational(1, 200)
y = sp.Rational(1, 100)
f = -sp.Rational(1, 2) + 6*x + 2*y
F0 = -sp.Rational(3, 2) + 9*x + 3*y
H2 = -F0/3
H = sp.sqrt(H2)
CE = -F0/2 + f + 4*(x+y)
D = r - 3*f

K = sp.factor(-f/D)
B = sp.factor(2*f**2/(H*D))
log_B_dot = (
    -2*H
    - 4*H*(f+sp.Rational(1, 2))/f
    - f/H
    - 6*H*(f+sp.Rational(1, 2))/D
)
B_dot = sp.factor(B*log_B_dot)
V = sp.factor(CE - f**3/(H2*D))
G = sp.factor(V-B_dot/2)

assert f == -sp.Rational(9, 20)
assert F0 == -sp.Rational(57, 40)
assert H2 == sp.Rational(19, 40)
assert CE == sp.Rational(129, 400)
assert sp.simplify(K - sp.Rational(9, 1)/(20*r+27)) == 0
expected_G = 3*(17200*r**2+63240*r+57267)/(400*(20*r+27)**2)
assert sp.simplify(G-expected_G) == 0
assert sp.limit(G/K/r, r, sp.oo) == sp.Rational(43, 60)
assert sp.simplify(G.subs(r,0)) == sp.Rational(707,1200)
assert sp.simplify(K.subs(r,0)) == sp.Rational(1,3)

print("f =", f, "F0 =", F0, "H^2 =", H2, "C_E =", CE)
print("K(r) =", K)
print("G(r) =", G)
print("G(0) =", G.subs(r,0), "K(0) =", K.subs(r,0))
print("lim G/(K*r) =", sp.limit(G/K/r,r,sp.oo))
print("For r>=0, G>0: all numerator and denominator coefficients are positive.")
