"""Etapa 56 — reprodução de TT -> TT a partir dos vértices gerados na etapa 54."""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, vertex4, q, L4, c1, c2, Z

subs={q:1,L4:100,c1:sp.Rational(1,2),c2:1,Z:sp.Rational(9,10)}
cL2,cT2=sp.Rational(13,15),sp.Rational(43,45)
mom=[sp.Matrix([1,0,0]),sp.Matrix([-1,0,0]),
     sp.Matrix([0,-1,0]),sp.Matrix([0,1,0])]
pol=[sp.Matrix([0,0,1]) for _ in range(4)]
ene=[sp.sqrt(cT2),sp.sqrt(cT2),-sp.sqrt(cT2),-sp.sqrt(cT2)]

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
    # Orthonormal basis: qhat longitudinal; t1,t2 transverse.
    t1=sp.Matrix([0,0,1])
    t2=sp.simplify(qhat.cross(t1))
    total=0; details=[]
    for e_internal,csq in [(qhat,cL2),(t1,cT2),(t2,cT2)]:
        left=V3([(mom[a],ene[a],pol[a]),
                 (mom[b],ene[b],pol[b]),(Q,Om,e_internal)])
        right=V3([(mom[c],ene[c],pol[c]),
                  (mom[d],ene[d],pol[d]),(-Q,-Om,e_internal)])
        den=sp.simplify(Om**2-csq*Q2)
        piece=sp.simplify(-left*right/den)
        total+=piece
        details.append((left,right,den,piece))
    return sp.simplify(total),details

external=[(mom[i],ene[i],pol[i]) for i in range(4)]
contact=V4(external)
Ms,_=exchange((0,1),(2,3))
Mt,dt=exchange((0,2),(1,3))
Mu,du=exchange((0,3),(1,2))
total=sp.simplify(contact+Ms+Mt+Mu)

# Exact checks against the independently published etapa 48 result.
assert contact==sp.Rational(15256,18225)
assert Ms==0
assert Mt==sp.Rational(61952,6396975)
assert Mu==sp.Rational(61952,6396975)
assert total==sp.Rational(1095752,1279395)

# Both transverse internal modes vanish in this specific configuration.
assert [entry[3] for entry in dt]==[sp.Rational(61952,6396975),0,0]
assert [entry[3] for entry in du]==[sp.Rational(61952,6396975),0,0]

print("contact =",contact)
print("s exchange =",Ms)
print("t exchange =",Mt)
print("u exchange =",Mu)
print("total TT->TT =",total,"=",sp.N(total,15))
print("t internal L,T1,T2 =",[entry[3] for entry in dt])
print("u internal L,T1,T2 =",[entry[3] for entry in du])
print("PASS: etapa 48 reproduced from generated vertices.")
