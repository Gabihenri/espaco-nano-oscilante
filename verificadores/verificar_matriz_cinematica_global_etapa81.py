"""Etapa 81 — matriz cinemática global dos canais de dois fônons."""
import sympy as sp

cT2=sp.Rational(43,45)
cL2=sp.Rational(13,15)
cT=sp.sqrt(cT2)
cL=sp.sqrt(cL2)
pairs={
    "TT":(cT,cT),
    "TL":(cT,cL),
    "LT":(cL,cT),
    "LL":(cL,cL),
}
names=list(pairs)
R=sp.Matrix([
    [sp.simplify(sum(pairs[i])/sum(pairs[o])) for o in names]
    for i in names
])
expected=sp.Matrix([
 [1, 2*cT/(cT+cL), 2*cT/(cT+cL), cT/cL],
 [(cT+cL)/(2*cT),1,1,(cT+cL)/(2*cL)],
 [(cT+cL)/(2*cT),1,1,(cT+cL)/(2*cL)],
 [cL/cT,2*cL/(cT+cL),2*cL/(cT+cL),1],
])
assert all(sp.simplify(R[i,j]-expected[i,j])==0
           for i in range(4) for j in range(4))
for i in range(4):
    for j in range(4):
        assert sp.simplify(R[i,j]*R[j,i]-1)==0

# Each channel type has the following ordered polarization multiplicity.
multiplicity={"TT":4,"TL":2,"LT":2,"LL":1}
assert sum(multiplicity.values())==9
expanded=[]
for i in names:
    for j in names:
        expanded.extend([R[names.index(i),names.index(j)]]*
                        (multiplicity[i]*multiplicity[j]))
assert len(expanded)==81
print("Channel order:",names)
print("Exact momentum-ratio matrix p_out/p_in:")
sp.pprint(R)
print("Numerical matrix:")
sp.pprint(sp.N(R,10))
print("PASS: all 16 kinematic ratios and inverse-process identities.")
print("PASS: polarization multiplicities produce 81 ordered matrix entries.")
print("NOTE: this is kinematics, not the 9x9 dynamic amplitude.")
