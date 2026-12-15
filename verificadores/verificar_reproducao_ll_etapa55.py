"""Etapa 55 — reproduz LL->LL a partir do gerador da etapa 54.
Inclui explicitamente os três modos internos (L,T1,T2) em cada troca.
"""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, vertex4, q, L4, c1, c2, Z

subs={q:1,L4:100,c1:sp.Rational(1,2),c2:1,Z:sp.Rational(9,10)}
cL2,cT2=sp.Rational(13,15),sp.Rational(43,45)
mom=[sp.Matrix([1,0,0]),sp.Matrix([-1,0,0]),
     sp.Matrix([0,-1,0]),sp.Matrix([0,1,0])]
pol=[sp.Matrix([1,0,0]),sp.Matrix([-1,0,0]),
     sp.Matrix([0,1,0]),sp.Matrix([0,-1,0])]
ene=[sp.sqrt(cL2),sp.sqrt(cL2),-sp.sqrt(cL2),-sp.sqrt(cL2)]

def V3(legs):
    return sp.simplify(vertex3([Wave(k,w,e) for k,w,e in legs]).subs(subs))
def V4(legs):
    return sp.simplify(vertex4([Wave(k,w,e) for k,w,e in legs]).subs(subs))

def exchange(pair_left,pair_right):
    a,b=pair_left; c,d=pair_right
    Q=-(mom[a]+mom[b]); Om=-(ene[a]+ene[b])
    Q2=sp.simplify(Q.dot(Q))
    if Q2==0:
        return sp.Integer(0),[]
    qhat=sp.simplify(Q/sp.sqrt(Q2))
    t1=sp.Matrix([0,0,1])
    t2=sp.simplify(qhat.cross(t1))
    total=0; details=[]
    for e_internal,c2mode in [(qhat,cL2),(t1,cT2),(t2,cT2)]:
        left=V3([(mom[a],ene[a],pol[a]),(mom[b],ene[b],pol[b]),(Q,Om,e_internal)])
        right=V3([(mom[c],ene[c],pol[c]),(mom[d],ene[d],pol[d]),(-Q,-Om,e_internal)])
        den=sp.simplify(Om**2-c2mode*Q2)
        piece=sp.simplify(-left*right/den)
        total+=piece
        details.append((left,right,den,piece))
    return sp.simplify(total),details

contact=V4([(mom[i],ene[i],pol[i]) for i in range(4)])
Ms,_=exchange((0,1),(2,3))
Mt,dt=exchange((0,2),(1,3))
Mu,du=exchange((0,3),(1,2))
total=sp.simplify(contact+Ms+Mt+Mu)

assert contact==sp.Rational(1496,6075)
assert Ms==0
assert Mt==sp.Rational(6272,710775)
assert Mu==sp.Rational(6272,710775)
assert total==sp.Rational(187576,710775)

print("contact =",contact)
print("s exchange =",Ms)
print("t exchange =",Mt)
print("u exchange =",Mu)
print("total LL->LL =",total,"=",sp.N(total,14))
print("t internal L,T1,T2 =",[x[3] for x in dt])
print("u internal L,T1,T2 =",[x[3] for x in du])
print("PASS: etapa 49 reproduced from generated vertices.")
