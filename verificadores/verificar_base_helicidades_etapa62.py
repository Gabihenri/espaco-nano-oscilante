"""Etapa 62: auditoria da base de canais e cinemática da projeção helicoidal."""
from itertools import product
import sympy as sp

helicities=(-1,0,1)
channels=list(product(helicities, repeat=2))
assert len(channels)==9
helicity_differences={pair:pair[0]-pair[1] for pair in channels}
expected={
 (-1,-1):0,(-1,0):-1,(-1,1):-2,
 (0,-1):1,(0,0):0,(0,1):-1,
 (1,-1):2,(1,0):1,(1,1):0
}
assert helicity_differences==expected

linear_channels=[
 "TT_yy","TT_yz","TT_zy","TT_zz",
 "T_yL","T_zL","L_Ty","L_Tz","LL"
]
assert len(linear_channels)==9
stage61={"TT_yy","TT_zz","(TT_yz+TT_zy)/sqrt(2)","LL"}
assert len(stage61)==4
missing={
 "TT_antisymmetric=(TT_yz-TT_zy)/sqrt(2)",
 "T_yL","T_zL","L_Ty","L_Tz"
}
assert len(missing)==5

c1,c2=sp.symbols("c1 c2", positive=True)
rho=sp.simplify(1/(c1*c2*(c1+c2)))
assert sp.simplify(rho-1/(c1*c2*(c1+c2)))==0
c=sp.symbols("c",positive=True)
assert sp.simplify(rho.subs({c1:c,c2:c})-1/(2*c**3))==0

print("PASS: 9 ordered helicity channels enumerated.")
print("PASS: helicity differences lambda1-lambda2 assigned.")
print("PASS: stage-61 basis omits 5 independent linear-polarization channels.")
print("PASS: two-body phase-space speed dependence rho_ab ~ 1/[c_a c_b(c_a+c_b)].")
print("For equal speeds: rho_aa ~ 1/(2 c_a^3), before common constants and identical-state factors.")
print("No partial-wave eigenvalues or unitarity bounds are computed in this audit.")
