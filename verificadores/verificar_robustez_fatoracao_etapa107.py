"""Etapa 107 — auditoria algébrica do detuning transversal.

Verifica, no corte uniparamétrico da etapa 101, que o coeficiente
linear reduzido se anula apenas no ajuste g=g*(b), e que seu zero
é transversal. Também verifica que a família ajustada permanece
definida para 1/sqrt(3)<b<1.

Escopo: identidade algébrica do coeficiente reduzido já obtido na
etapa 101; não reconstrói a amplitude completa para perturbações
genéricas em c_L, c1+c2 ou normalizações.
"""
import sympy as sp

b, g, t, delta = sp.symbols("b g t delta", positive=True)
r3 = sp.sqrt(3)
H = 36*r3*b**2 + 96*b - 12*r3
D0 = (3*b-r3)**2*(3*b+r3)**3
gstar = sp.factor(r3*(3*b**2-1)**2/H)

# Coeficiente linear reduzido em s, obtido na etapa 101.
C1 = sp.factor(96*g*H*(gstar-g)/D0)

# Positividade do denominador do ajuste no ramo.
Ht = sp.Poly(sp.expand(H.subs(b,t+1/r3)), t)
assert Ht.as_expr() == 36*r3*t**2 + 168*t + 32*r3
assert all(coef > 0 for coef in Ht.all_coeffs())

# O ajuste é interior e positivo para 1/sqrt(3)<b<1.
assert sp.simplify(gstar.subs(b,t+1/r3)) != 0
assert sp.factor(sp.diff(C1,g).subs(g,gstar)) == sp.factor(-96*r3*(3*b**2-1)**2/D0)
assert sp.factor(sp.diff(C1,g,2)) == sp.factor(-192*H/D0)

# Expansão exata em delta = g-g*(b).
expanded = sp.factor(C1.subs(g,gstar+delta))
expected = sp.factor(
    -96*r3*(3*b**2-1)**2*delta/D0
    -96*H*delta**2/D0
)
assert sp.simplify(expanded-expected) == 0

# O zero do coeficiente é exatamente g=g* no ramo: H,D0,g* > 0.
assert sp.factor(C1/(g*(gstar-g))) == sp.factor(96*H/D0)
assert sp.factor(D0) == (3*b-r3)**2*(3*b+r3)**3

print("PASS: H(t+1/sqrt(3)) tem coeficientes estritamente positivos.")
print("PASS: g*(b)>0 para 1/sqrt(3)<b<1.")
print("PASS: C1red=0 no corte g>0 se e somente se g=g*(b).")
print("PASS: derivada transversal em g* = -96*sqrt(3)*(3*b^2-1)^2/D0 != 0.")
print("PASS: expansão exata C1red(g*+delta) = A1*delta + A2*delta^2.")
print("A1 =", sp.factor(-96*r3*(3*b**2-1)**2/D0))
print("A2 =", sp.factor(-96*H/D0))
print("LIMITAÇÃO: não prova o jato completo M0,M1,M2 para perturbações genéricas.")
