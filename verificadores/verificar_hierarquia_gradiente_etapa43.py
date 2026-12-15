"""Exact audit of the second accelerated EFT point and its scale hierarchy.

Point: x=1/200, y=1/100, c1=c2=1, Lambda=0.
Definitions use M_Pl explicitly. The scale Lambda_EFT inferred from
x_max=b/Lambda_EFT**4 is only a provisional coefficient scale, not a
complete UV/strong-coupling determination.
"""
import sympy as sp

r = sp.symbols("r", positive=True)
f = -sp.Rational(9, 20)
H2_over_b = sp.Rational(19, 40)  # H^2 = (19/40) b/M_Pl^2
Hbar = sp.sqrt(H2_over_b)
CE_over_b = sp.Rational(129, 400)
Dbar = r - 3*f

K = sp.factor(-f/Dbar)
Bbar = sp.factor(2*f**2/(Hbar*Dbar))
log_B_dot_over_H = (
    -2
    - 4*(f+sp.Rational(1, 2))/f
    - f/H2_over_b
    - 6*(f+sp.Rational(1, 2))/Dbar
)
# dot(B)/B = H * log_B_dot_over_H
G = sp.factor(CE_over_b - f**3/(H2_over_b*Dbar)
              - sp.Rational(1, 2)*Bbar*Hbar*log_B_dot_over_H)

expected_K = sp.Rational(9, 1)/(20*r+27)
expected_G = 3*(17200*r**2+63240*r+57267)/(400*(20*r+27)**2)
assert sp.simplify(K-expected_K) == 0
assert sp.simplify(G-expected_G) == 0
assert sp.limit(G/K/r, r, sp.oo) == sp.Rational(43, 60)

# For c1=c2=1 and max(x,y)=1/100:
# Lambda_EFT = (100 b)**(1/4) = sqrt(10) b**(1/4).
# Choose b**(1/4)/M_Pl = 10^-6 as an illustrative sub-Planckian scale.
eps = sp.Rational(1, 10**6)
H_over_Lambda = sp.sqrt(H2_over_b)/sp.sqrt(10) * eps
p_over_H = 1/sp.sqrt(H_over_Lambda)  # p = sqrt(H Lambda)
p_over_Lambda = sp.sqrt(H_over_Lambda)
growth_over_H = sp.sqrt(sp.Rational(43, 60))*p_over_H

assert sp.simplify(H_over_Lambda**2-sp.Rational(19,4000)*eps**2) == 0

print("K(r) =", K)
print("G(r) =", G)
print("c_eff^2 =", -sp.limit(G/K/r, r, sp.oo))
print("H/Lambda_EFT =", H_over_Lambda, "≈", float(H_over_Lambda))
print("p/H for p=sqrt(H Lambda) =", float(p_over_H))
print("p/Lambda for p=sqrt(H Lambda) =", float(p_over_Lambda))
print("gradient growth rate / H =", float(growth_over_H))
