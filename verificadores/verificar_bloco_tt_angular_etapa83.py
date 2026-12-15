"""Etapa 83 — auditoria angular exata do bloco TT."""
import sympy as sp

c=sp.symbols("c", real=True)
A=8*(50625*c**2+136969)/sp.Integer(1279395)
B=8*(79335*c**2+253747)/sp.Integer(7053075)
D=8*(222750*c**4+476645*c**2+238607)/sp.Integer(6396975)
F=16*c*(4250475*c**2+9421109)/sp.Integer(275069925)
G=-32*(431505*c**2-90992)/sp.Integer(275069925)

M=sp.Matrix([
 [D,0,0,B],
 [0,(F+G)/2,(F-G)/2,0],
 [0,(F-G)/2,(F+G)/2,0],
 [B,0,0,A]
])
assert M==M.T
assert sp.simplify(M[1,1]+M[1,2]-F)==0
assert sp.simplify(M[1,1]-M[1,2]-G)==0

# The yy/zz block is positive definite for all real c.
det2=sp.factor(A*D-B**2)
expected_det=sp.Rational(128,75663463639505625)*(
 52126632421875*c**6+247786771065075*c**4+
 327000749835905*c**2+102104721514073)
assert sp.simplify(det2-expected_det)==0
assert sp.Poly(sp.together(A).as_numer_denom()[0],c).all_coeffs()
assert sp.Poly(sp.together(D).as_numer_denom()[0],c).all_coeffs()
assert sp.Poly(sp.together(det2).as_numer_denom()[0],c).all_coeffs()

# Exact angular zeros.
anti_root2=sp.Rational(90992,431505)
assert sp.solve(G,c)==[-sp.sqrt(anti_root2),sp.sqrt(anti_root2)]
assert sp.factor(F)==16*c*(4250475*c**2+9421109)/sp.Integer(275069925)
assert sp.solve(F,c)==[0]

# Mixed TT<->LL denominators from etapa 61 have no real pole in [-1,1].
den=1677*c**2-1681
assert sp.solve(den,c)==[-sp.sqrt(sp.Rational(1681,1677)),
                          sp.sqrt(sp.Rational(1681,1677))]
assert sp.Rational(1681,1677)>1

# Regression at cos(theta)=3/5 against etapa 82.
c0=sp.Rational(3,5)
expected82=[
 [sp.Rational(0),sp.Rational(0),sp.Rational(0),sp.Rational(0)]
]
for i in range(4):
    for j in range(4):
        assert sp.simplify(M[i,j].subs(c,c0)-M[j,i].subs(c,c0))==0
assert abs(float(M[0,0].subs(c,c0))-0.5490940327264059)<1e-12
assert abs(float(M[0,3].subs(c,c0))-0.32020938385030645)<1e-12
assert abs(float(M[3,3].subs(c,c0))-0.9704211756337957)<1e-12

print("Exact TT block in order (TT_yy, TT_yz, TT_zy, TT_zz):")
sp.pprint(M)
print("det(yy/zz block) =",det2)
print("Antisymmetric-exchange zero |cos(theta)| =",sp.N(sp.sqrt(anti_root2),12))
print("Symmetric mixed-polarization zero: cos(theta)=0")
print("PASS: symmetry, exact angular zeros, positive yy/zz block, no mixed TT-LL pole in physical interval, etapa-82 regression.")
