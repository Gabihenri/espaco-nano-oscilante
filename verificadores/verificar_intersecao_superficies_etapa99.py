"""Etapa 99 — interseção das superfícies excepcionais.

Compara exatamente os coeficientes das etapas 97 e 98 em a=1/sqrt(3),
e fatoriza a condição para o coeficiente linear em s desaparecer.
"""
import sympy as sp

a,b,c1,q,L4,Z=sp.symbols("a b c1 q L4 Z", positive=True)
R=(3*a**9+26*a**8*b-30*a**7*b**2+16*a**7-38*a**6*b
   +9*a**5*b**4+32*a**5*b**2+7*a**5-12*a**4*b**3-18*a**4*b
   -6*a**3*b**4-38*a**3*b**2-6*a**3+40*a**2*b**3
   +14*a**2*b+a*b**4+12*a*b**2-12*b**3)
S=(8*a**9*b-50*a**8*b**2-a**8+55*a**7*b**3-5*a**7*b
   -9*a**6*b**4+53*a**6*b**2+9*a**5*b**5-55*a**5*b**3+3*a**5*b
   +3*a**4*b**6+8*a**4*b**4-15*a**4*b**2-12*a**3*b**5
   +10*a**3*b**3-4*a**2*b**6-2*a**2*b**4+3*a*b**5+b**6)

CB=(-64*a**2*c1*(3*a**5*b+a**4+4*a**2+a*b-1)/
    (L4*Z**2*(a+b)**2*(a**2-3))
    -512*a**2*c1**2*q**2*R/
    (L4**2*Z**3*(a-b)**2*(a+b)**3*(a**2-3)**2))
Cm=(32*a**3*c1/(L4*Z**2*(a+b))
    -128*c1**2*q**2*S/
    (L4**2*Z**3*a*(a-b)**2*(a+b)**3*(a**2-4*a*b-b**2)))

astar=1/sp.sqrt(3)
difference=sp.factor((CB-Cm).subs(a,astar))
assert difference == 0

Ccommon=sp.factor(CB.subs(a,astar))
Cexpected=(-96*c1*(-sp.sqrt(3)*L4*Z*(3*b**2-1)**2
    +c1*q**2*(36*sp.sqrt(3)*b**2+96*b-12*sp.sqrt(3)))/
    (L4**2*Z**3*(3*b-sp.sqrt(3))**2*(3*b+sp.sqrt(3))**3))
assert sp.simplify(Ccommon-Cexpected)==0

# Nondegenerate cancellation locus, for b>a and positive L4,Z.
gcrit=(sp.sqrt(3)*(3*b**2-1)**2/
       (36*sp.sqrt(3)*b**2+96*b-12*sp.sqrt(3)))
assert sp.factor(Cexpected.subs(c1*q**2/(L4*Z),gcrit)) == 0

print("PASS: etapa 97 coefficient equals etapa 98 coefficient at a=1/sqrt(3).")
print("PASS: common closed form and exact cancellation locus.")
print("C_intersection =",Cexpected)
print("c1*q**2/(L4*Z) =",gcrit,"for C_intersection=0, c1 != 0.")
print("Degenerate c1=c2=0: cubic and quartic interactions vanish.")
