"""Etapa 57 — TT -> LL e LL -> TT com vértices gerados da ação."""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, vertex4, q, L4, c1, c2, Z

subs={q:1,L4:100,c1:sp.Rational(1,2),c2:1,Z:sp.Rational(9,10)}
cL2,cT2=sp.Rational(13,15),sp.Rational(43,45)
r=sp.sqrt(cT2/cL2)
k=sp.Integer(1); p=r*k
ET=sp.sqrt(cT2)*k; EL=sp.sqrt(cL2)*p
assert sp.simplify(ET-EL)==0

def V3(legs):
    return sp.simplify(vertex3([Wave(K,W,E) for K,W,E in legs]).subs(subs))
def V4(legs):
    return sp.simplify(vertex4([Wave(K,W,E) for K,W,E in legs]).subs(subs))
def basis(Q):
    n=sp.simplify(Q/sp.sqrt(Q.dot(Q)))
    ref=sp.Matrix([0,0,1])
    if sp.simplify(n.cross(ref).dot(n.cross(ref)))==0:
        ref=sp.Matrix([0,1,0])
    t1=sp.simplify(n.cross(ref))
    t1=sp.simplify(t1/sp.sqrt(t1.dot(t1)))
    t2=sp.simplify(n.cross(t1))
    return n,t1,t2

def exchange(mom,ene,pol,pairL,pairR):
    a,b=pairL; c,d=pairR
    Q=sp.simplify(-(mom[a]+mom[b]))
    Om=sp.simplify(-(ene[a]+ene[b]))
    Q2=sp.simplify(Q.dot(Q))
    if Q2==0:
        modes=[(sp.eye(3)[:,i],None) for i in range(3)]
    else:
        n,t1,t2=basis(Q)
        modes=[(n,cL2),(t1,cT2),(t2,cT2)]
    total=0; pieces=[]
    for eint,csq in modes:
        left=V3([(mom[a],ene[a],pol[a]),(mom[b],ene[b],pol[b]),(Q,Om,eint)])
        right=V3([(mom[c],ene[c],pol[c]),(mom[d],ene[d],pol[d]),(-Q,-Om,eint)])
        den=sp.simplify(Om**2 if csq is None else Om**2-csq*Q2)
        piece=sp.simplify(-left*right/den)
        total+=piece; pieces.append(piece)
    return sp.simplify(total),pieces,Q,Om

def process(mom,ene,pol):
    legs=[(mom[i],ene[i],pol[i]) for i in range(4)]
    contact=V4(legs)
    Ms,ps,Qs,Os=exchange(mom,ene,pol,(0,1),(2,3))
    Mt,pt,Qt,Ot=exchange(mom,ene,pol,(0,2),(1,3))
    Mu,pu,Qu,Ou=exchange(mom,ene,pol,(0,3),(1,2))
    return (sp.simplify(contact),Ms,Mt,Mu,
            sp.simplify(contact+Ms+Mt+Mu),ps,pt,pu,Qs,Qt,Qu)

# TT incoming along +/-x, LL physical outgoing along +/-y.
mom=[sp.Matrix([1,0,0]),sp.Matrix([-1,0,0]),
     sp.Matrix([0,-p,0]),sp.Matrix([0,p,0])]
pol=[sp.Matrix([0,0,1]),sp.Matrix([0,0,1]),
     sp.Matrix([0,1,0]),sp.Matrix([0,-1,0])]
ene=[ET,ET,-EL,-EL]
fwd=process(mom,ene,pol)
contact,Ms,Mt,Mu,total,ps,pt,pu,Qs,Qt,Qu=fwd

# LL incoming along +/-x, TT physical outgoing along +/-y.
momR=[sp.Matrix([p,0,0]),sp.Matrix([-p,0,0]),
      sp.Matrix([0,-1,0]),sp.Matrix([0,1,0])]
polR=[sp.Matrix([1,0,0]),sp.Matrix([-1,0,0]),
      sp.Matrix([0,0,1]),sp.Matrix([0,0,1])]
eneR=[EL,EL,-ET,-ET]
rev=process(momR,eneR,polR)
contactR,MsR,MtR,MuR,totalR,psR,ptR,puR,*_=rev

expected_contact=-sp.Rational(68456,236925)
expected_exchange=-sp.Rational(30976,6725025)
expected_total=-sp.Rational(5213128,17485065)
assert contact==expected_contact
assert Ms==0 and MsR==0
assert Mt==expected_exchange and Mu==expected_exchange
assert total==expected_total
assert contactR==contact and MtR==Mt and MuR==Mu and totalR==total
assert pt==[0,0,expected_exchange] and pu==[0,0,expected_exchange]
assert ptR==[0,0,expected_exchange] and puR==[0,0,expected_exchange]

print("p/k =",sp.N(r,14),"exact",r)
print("energy conservation =",sp.simplify(ET-EL))
print("TT->LL contact, s,t,u,total =",contact,Ms,Mt,Mu,total)
print("TT->LL t internal L,T1,T2 =",pt)
print("TT->LL u internal L,T1,T2 =",pu)
print("LL->TT contact, s,t,u,total =",contactR,MsR,MtR,MuR,totalR)
print("reciprocity =",sp.simplify(totalR-total))
print("PASS: conversion amplitudes independently reproduced from generated vertices.")
