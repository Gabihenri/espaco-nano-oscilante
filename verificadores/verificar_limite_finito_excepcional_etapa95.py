"""Etapa 95 — limite da amplitude transversal completa em ponto excepcional.

Executar no diretório verificadores:
    python verificar_limite_finito_excepcional_etapa95.py

Soma contato quártico + trocas s,t,u, com propagadores L/T, usando
o gerador da etapa 54. Parâmetros racionais na superfície B=0.
"""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, vertex4, q, L4, c1, c2, Z

c = sp.symbols("c", real=True)
s = sp.sqrt(1-c**2)
cL = sp.Rational(1,2)
cT = sp.Rational(3,4)
r = sp.simplify(2*cL/(cT+cL))
subs = {q:1, L4:10, c1:1, c2:-sp.Rational(10,11), Z:1}

n = sp.Matrix([c,s,0])
ex = sp.Matrix([1,0,0])
t = sp.Matrix([-s,c,0])

assert sp.simplify(2*c1.subs(subs)*(cL**2+1) +
                   c2.subs(subs)*(3-cL**2)) == 0

def legs_for(eout):
    return [
        (ex,cL,ex),
        (-ex,cL,-ex),
        (-r*n,-cT*r,eout),
        (r*n,-cL*r,-n),
    ]

def V3(data):
    return vertex3([Wave(k,w,e) for k,w,e in data]).subs(subs)

def V4(data):
    return vertex4([Wave(k,w,e) for k,w,e in data]).subs(subs)

PAIRINGS = [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]

def full_tree(eout):
    data = legs_for(eout)
    result = V4(data)
    for (ia,ib),(ic,id_) in PAIRINGS:
        ka,wa,_ = data[ia]
        kb,wb,_ = data[ib]
        Q = sp.simplify(-(ka+kb))
        Omega = sp.simplify(-(wa+wb))
        Q2 = sp.factor(Q.dot(Q))
        if Q2 == 0:
            # At zero spatial momentum both mode denominators coincide.
            for ei in [sp.eye(3)[:,j] for j in range(3)]:
                left = V3([data[ia],data[ib],(Q,Omega,ei)])
                right = V3([data[ic],data[id_],(-Q,-Omega,ei)])
                result += -left*right/Omega**2
        else:
            eL = sp.simplify(Q/sp.sqrt(Q2))
            eT1 = sp.simplify(sp.Matrix([-Q[1],Q[0],0])/sp.sqrt(Q2))
            eT2 = sp.Matrix([0,0,1])
            for speed,pols in [(cL,[eL]),(cT,[eT1,eT2])]:
                den = sp.factor(Omega**2-speed**2*Q2)
                for ei in pols:
                    left = V3([data[ia],data[ib],(Q,Omega,ei)])
                    right = V3([data[ic],data[id_],(-Q,-Omega,ei)])
                    result += -left*right/den
    return sp.factor(result)

Mx = full_tree(ex)
My = full_tree(sp.Matrix([0,1,0]))
Mz = full_tree(sp.Matrix([0,0,1]))
Mt = sp.factor(-s*Mx+c*My)

P6 = 352014336*c**6-2219515904*c**4+3410443479*c**2-1543077631
Q6 = 1324118016*c**6-5964183808*c**4+7950822077*c**2-3310892005
expected_x = -2*c*P6/(378125*(c-1)*(c+1)*(72*c-73)*(72*c+73))
expected_y = -2*s*Q6/(378125*(c-1)*(c+1)*(72*c-73)*(72*c+73))
expected_t = -4*c*s*(486051840*c**4-1386282112*c**2+883907187)/(
    378125*(72*c-73)*(72*c+73))

assert sp.simplify(Mx-expected_x) == 0
assert sp.simplify(My-expected_y) == 0
assert sp.simplify(Mz) == 0
assert sp.simplify(Mt-expected_t) == 0
assert sp.simplify(sp.limit(Mt,c,1,dir="-")) == 0
assert sp.simplify(sp.limit(Mt/s,c,1,dir="-") -
    sp.Rational(0)) == 0

print("PASS: full contact + s,t,u tree amplitude reconstructed.")
print("PASS: open-index components match exact rational expressions.")
print("PASS: physical transverse projection is exactly t_i M_t.")
print("lim(c->1-) M_t = 0.")
print("Scope: this rational exceptional point at tree level; not the whole exceptional surface.")
