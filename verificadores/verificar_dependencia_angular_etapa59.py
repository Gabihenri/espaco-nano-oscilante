"""Etapa 59: dependência angular exata em cinco canais da EFT."""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave,vertex3,vertex4,q,L4,c1,c2,Z
c=sp.symbols("c", real=True)
s=sp.sqrt(1-c**2)
subs={q:1,L4:100,c1:sp.Rational(1,2),c2:1,Z:sp.Rational(9,10)}
cL2,cT2=sp.Rational(13,15),sp.Rational(43,45)
k=sp.Integer(1); p=sp.sqrt(cT2/cL2)
ET=sp.sqrt(cT2); EL=sp.sqrt(cL2)*p
x=sp.Matrix([1,0,0]); y=sp.Matrix([0,1,0]); z=sp.Matrix([0,0,1])
n=sp.Matrix([c,s,0]); t=sp.Matrix([-s,c,0])
def V3(legs):
    return sp.simplify(vertex3([Wave(K,W,E) for K,W,E in legs]).subs(subs))
def V4(legs):
    return sp.simplify(vertex4([Wave(K,W,E) for K,W,E in legs]).subs(subs))
def prop_sum(Q,Om,left_legs,right_legs):
    Q2=sp.simplify(Q.dot(Q))
    vl=sp.Matrix([V3(left_legs+[(Q,Om,sp.eye(3)[:,i])]) for i in range(3)])
    vr=sp.Matrix([V3(right_legs+[(-Q,-Om,sp.eye(3)[:,i])]) for i in range(3)])
    if Q2==0:
        return sp.simplify(-vl.dot(vr)/Om**2)
    PL=Q*Q.T/Q2
    PT=sp.eye(3)-PL
    dl=sp.simplify(Om**2-cL2*Q2)
    dt=sp.simplify(Om**2-cT2*Q2)
    return sp.simplify(-(vl.T*PL*vr)[0]/dl-(vl.T*PT*vr)[0]/dt)
def amp(legs):
    total=V4(legs)
    for (a,b),(cc,d) in [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]:
        Q=sp.simplify(-(legs[a][0]+legs[b][0]))
        Om=sp.simplify(-(legs[a][1]+legs[b][1]))
        total+=prop_sum(Q,Om,[legs[a],legs[b]],[legs[cc],legs[d]])
    return sp.factor(sp.trigsimp(sp.simplify(total)))
def entry(kind_in,kind_out,pol_in,pol_out):
    mi=k if kind_in=="T" else p
    mo=k if kind_out=="T" else p
    wi=ET if kind_in=="T" else EL
    wo=ET if kind_out=="T" else EL
    ki=[mi*x,-mi*x]
    ko=[-mo*n,mo*n]
    legs=[(ki[0],wi,pol_in[0]),(ki[1],wi,pol_in[1]),
          (ko[0],-wo,pol_out[0]),(ko[1],-wo,pol_out[1])]
    return amp(legs)
channels={
 "TTzz_to_TTzz":("T","T",[z,z],[z,z]),
 "TTyy_to_TTyy":("T","T",[y,y],[t,t]),
 "TTzz_to_LL":("T","L",[z,z],[n,-n]),
 "TTyy_to_LL":("T","L",[y,y],[n,-n]),
 "LL_to_LL":("L","L",[x,-x],[n,-n]),
}
expected={
 "TTzz_to_TTzz":sp.Rational(1095752,1279395),
 "TTyy_to_TTyy":sp.Rational(1908856,6396975),
 "TTzz_to_LL":-sp.Rational(5213128,17485065),
 "TTyy_to_LL":-sp.Rational(1155047336,1194812775),
 "LL_to_LL":sp.Rational(346828024,1081088775),
}
for name,args in channels.items():
    result=sp.factor(sp.cancel(entry(*args)))
    assert sp.simplify(result.subs(c,0)-expected[name])==0
    print(name,"=",result)
print("PASS: all five expressions reproduce the independently generated stage-58 values at cos(theta)=0.")
print("Scope: five polarization channels only; mixed TT polarizations and full helicity matrix remain open.")
