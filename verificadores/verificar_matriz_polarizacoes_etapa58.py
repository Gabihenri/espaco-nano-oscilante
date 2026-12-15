"""Etapa 58 — matriz angular 4x4 a 90 graus, derivada dos vertices."""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, vertex4, q, L4, c1, c2, Z

subs={q:1,L4:100,c1:sp.Rational(1,2),c2:1,Z:sp.Rational(9,10)}
cL2,cT2=sp.Rational(13,15),sp.Rational(43,45)
k=sp.Integer(1); p=sp.sqrt(cT2/cL2)*k
ET=sp.sqrt(cT2)*k; EL=sp.sqrt(cL2)*p
assert sp.simplify(ET-EL)==0
sqrt2=sp.sqrt(2)
ex=sp.Matrix([1,0,0]); ey=sp.Matrix([0,1,0]); ez=sp.Matrix([0,0,1])

def v3(legs):
    return sp.simplify(vertex3([Wave(K,W,E) for K,W,E in legs]).subs(subs))
def v4(legs):
    return sp.simplify(vertex4([Wave(K,W,E) for K,W,E in legs]).subs(subs))
def internal_basis(Q):
    Q2=sp.simplify(Q.dot(Q))
    if Q2==0:
        # Degenerate zero spatial momentum: sum all three Cartesian modes.
        return [(sp.eye(3)[:,i],None) for i in range(3)]
    n=sp.simplify(Q/sp.sqrt(Q2))
    ref=ez if sp.simplify(n.cross(ez).dot(n.cross(ez)))!=0 else ey
    t1=sp.simplify(n.cross(ref)); t1=sp.simplify(t1/sp.sqrt(t1.dot(t1)))
    t2=sp.simplify(n.cross(t1))
    return [(n,cL2),(t1,cT2),(t2,cT2)]
def amplitude_for_legs(legs):
    total=v4(legs)
    contact=total
    channels=[]
    for pairL,pairR in [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]:
        a,b=pairL; c,d=pairR
        Q=sp.simplify(-(legs[a][0]+legs[b][0]))
        Om=sp.simplify(-(legs[a][1]+legs[b][1]))
        pieces=[]
        for eint,csq in internal_basis(Q):
            vl=v3([legs[a],legs[b],(Q,Om,eint)])
            vr=v3([legs[c],legs[d],(-Q,-Om,eint)])
            den=sp.simplify(Om**2 if csq is None else Om**2-csq*Q.dot(Q))
            pieces.append(sp.simplify(-vl*vr/den))
        exsum=sp.simplify(sum(pieces))
        total+=exsum
        channels.append((exsum,pieces))
    return sp.simplify(total),contact,channels

# Incoming pair momenta +/-x. Outgoing physical momenta +/-y.
# TTzz: out-of-plane polarization. TTyy: in-plane transverse polarization.
# TTyz_sym: normalized Bose-symmetric mixed-polarization pair.
# LL: polarization follows each physical momentum.
incoming_states={
 "TTzz":[(ez,ez,sp.Integer(1))],
 "TTyy":[(ey,ey,sp.Integer(1))],
 "TTyz_sym":[(ey,ez,1/sqrt2),(ez,ey,1/sqrt2)],
 "LL":[(ex,-ex,sp.Integer(1))]
}
outgoing_states={
 "TTzz":[(ez,ez,sp.Integer(1))],
 "TTyy":[(ex,ex,sp.Integer(1))],
 "TTyz_sym":[(ex,ez,1/sqrt2),(ez,ex,1/sqrt2)],
 "LL":[(ey,-ey,sp.Integer(1))]
}
def species_momenta(state,incoming=True):
    longitudinal=(state=="LL")
    mag=p if longitudinal else k
    speed=sp.sqrt(cL2) if longitudinal else sp.sqrt(cT2)
    energy=speed*mag
    if incoming:
        return [sp.Matrix([mag,0,0]),sp.Matrix([-mag,0,0])],[energy,energy]
    return [sp.Matrix([0,-mag,0]),sp.Matrix([0,mag,0])],[-energy,-energy]
def matrix_entry(in_name,out_name):
    mi,wi=species_momenta(in_name,True)
    mo,wo=species_momenta(out_name,False)
    value=0
    for e1,e2,ci in incoming_states[in_name]:
        for f1,f2,co in outgoing_states[out_name]:
            legs=[(mi[0],wi[0],e1),(mi[1],wi[1],e2),
                  (mo[0],wo[0],f1),(mo[1],wo[1],f2)]
            amp,_,_=amplitude_for_legs(legs)
            value+=ci*co*amp
    return sp.simplify(value)

names=["TTzz","TTyy","TTyz_sym","LL"]
M=sp.Matrix([[matrix_entry(a,b) for b in names] for a in names])
assert sp.simplify(M-M.T)==sp.zeros(4)
assert M[0,0]==sp.Rational(1095752,1279395)
assert M[0,1]==sp.Rational(2029976,7053075)
assert M[0,3]==-sp.Rational(5213128,17485065)
assert M[1,1]==sp.Rational(1908856,6396975)
assert M[1,3]==-sp.Rational(1155047336,1194812775)
assert M[2,2]==0 and all(M[2,j]==0 for j in range(4))
assert M[3,3]==sp.Rational(346828024,1081088775)

# Radial two-particle phase-space weights rho_a proportional to c_a^-3.
# One common identical-pair normalization factor is omitted from all channels.
rhoT=cT2**sp.Rational(-3,2)
rhoL=cL2**sp.Rational(-3,2)
weights=[rhoT,rhoT,rhoT,rhoL]
W=sp.diag(*[sp.sqrt(x) for x in weights])
K=sp.simplify(W*M*W)
evals=sorted([sp.N(x,14) for x in K.eigenvals().keys()],key=lambda x:float(sp.re(x)))
print("basis =",names)
print("raw M ="); print(M)
print("phase-space weighted K ="); print(K)
print("numeric K ="); print(sp.N(K,12))
print("eigenvalues =",evals)
print("symmetry residual =",M-M.T)
print("PASS: all 16 angular matrix entries generated from EFT vertices.")
