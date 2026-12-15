"""Etapa 78 — bases helicoidais explícitas para as quatro pernas.
Convenção esférica com eixo polar z e plano de espalhamento xy.
As colunas de U são (epsilon_+, epsilon_0, epsilon_-).
"""
import sympy as sp
I=sp.I
a=sp.symbols("a", real=True)
c,s=sp.cos(a),sp.sin(a)
sqrt2=sp.sqrt(2)

def frame(phi_cos,phi_sin):
    e_theta=sp.Matrix([0,0,-1])
    e_phi=sp.Matrix([-phi_sin,phi_cos,0])
    khat=sp.Matrix([phi_cos,phi_sin,0])
    eps_plus=(e_theta+I*e_phi)/sqrt2
    eps_minus=(e_theta-I*e_phi)/sqrt2
    return sp.Matrix.hstack(eps_plus,khat,eps_minus)

U_in_1=frame(1,0)       # +x
U_in_2=frame(-1,0)      # -x
U_out_1=frame(c,s)      # n=(cos a,sin a,0)
U_out_2=frame(-c,-s)    # -n

for name,U in [
    ("incoming +x",U_in_1),("incoming -x",U_in_2),
    ("outgoing n",U_out_1),("outgoing -n",U_out_2)]:
    assert sp.trigsimp(U.conjugate().T*U-sp.eye(3))==sp.zeros(3)
    print(name, "unitary: PASS")

U_in=sp.kronecker_product(U_in_1,U_in_2)
U_out=sp.kronecker_product(U_out_1,U_out_2)
assert sp.trigsimp(U_in.conjugate().T*U_in-sp.eye(9))==sp.zeros(9)
assert sp.trigsimp(U_out.conjugate().T*U_out-sp.eye(9))==sp.zeros(9)

helicities=(1,0,-1)
channels=[(l1,l2) for l1 in helicities for l2 in helicities]
differences=[l1-l2 for l1,l2 in channels]
print("ordered channels:",channels)
print("helicity differences:",differences)
print("PASS: four one-particle frames and both two-particle 9x9 transformations are unitary.")
print("No dynamical amplitudes or missing matrix elements are inferred.")
