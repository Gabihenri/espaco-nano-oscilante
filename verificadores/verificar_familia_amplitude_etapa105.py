"""Etapa 105 — teste exato em cinco pontos do ramo angular ajustado.

Para cada b=cT em {2/3,3/4,4/5,7/8,9/10}, reconstrói a amplitude
completa de árvore e verifica que os coeficientes de s^0,s^1,s^2
são nulos. Verifica também que o coeficiente de s^3 coincide com
C3(b) da etapa 100.

Isto é uma verificação em cinco pontos racionais, não uma prova
identitária para todo b do intervalo.
Executar no diretório verificadores.
"""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, vertex4, q, L4, c1, c2, Z

eps = sp.symbols("eps", positive=True)
sqrt3 = sp.sqrt(3)
a = 1/sqrt3
PAIRINGS = [((0,1),(2,3)), ((0,2),(1,3)), ((0,3),(1,2))]

def C3_formula(b):
    P = (243*sqrt3*b**12 + 2430*b**11 + 2565*sqrt3*b**10
         + 2511*b**9 + 918*sqrt3*b**8 + 5274*b**7
         + 2160*sqrt3*b**6 - 504*b**5 + 89*sqrt3*b**4
         + 744*b**3 - 13*sqrt3*b**2 - 87*b + 6*sqrt3)
    D = ((3*b+sqrt3)**2*(sqrt3*b+1)*(b**2+2*sqrt3*b+3)
         *(3*b**2-2*sqrt3*b+1)**2
         *(3*sqrt3*b**2+8*b-sqrt3)**2
         *(9*b**4+18*sqrt3*b**3+24*b**2+2*sqrt3*b-1))
    return sp.factor(32*b*(3*b**2-1)**3*P/D)

def amplitude_at_b(b):
    g = sp.factor(sqrt3*(3*b**2-1)**2 /
                  (36*sqrt3*b**2 + 96*b - 12*sqrt3))
    substitutions = {q:1, L4:1, Z:1, c1:g, c2:-g}
    c = sp.sqrt(1-eps**2)
    s = eps
    r = sp.simplify(2*a/(a+b))
    n = sp.Matrix([c,s,0])
    ex = sp.Matrix([1,0,0])

    def V3(data):
        return vertex3([Wave(k,w,e) for k,w,e in data]).subs(substitutions)

    def V4(data):
        return vertex4([Wave(k,w,e) for k,w,e in data]).subs(substitutions)

    def full_tree(eout):
        data = [(ex,a,ex), (-ex,a,-ex), (-r*n,-b*r,eout), (r*n,-a*r,-n)]
        result = V4(data)
        for (ia,ib),(ic,id_) in PAIRINGS:
            ka,wa,_ = data[ia]
            kb,wb,_ = data[ib]
            Q = sp.simplify(-(ka+kb))
            Omega = sp.simplify(-(wa+wb))
            Q2 = sp.factor(Q.dot(Q))
            if Q2 == 0:
                # At zero spatial momentum, sum the complete Cartesian basis.
                for ei in [sp.eye(3)[:,j] for j in range(3)]:
                    left = V3([data[ia],data[ib],(Q,Omega,ei)])
                    right = V3([data[ic],data[id_],(-Q,-Omega,ei)])
                    result += -left*right/Omega**2
            else:
                eL = sp.simplify(Q/sp.sqrt(Q2))
                eT1 = sp.simplify(sp.Matrix([-Q[1],Q[0],0])/sp.sqrt(Q2))
                eT2 = sp.Matrix([0,0,1])
                for speed,pols in [(a,[eL]),(b,[eT1,eT2])]:
                    denominator = sp.factor(Omega**2-speed**2*Q2)
                    for ei in pols:
                        left = V3([data[ia],data[ib],(Q,Omega,ei)])
                        right = V3([data[ic],data[id_],(-Q,-Omega,ei)])
                        result += -left*right/denominator
        return sp.factor(result)

    Mx = full_tree(ex)
    My = full_tree(sp.Matrix([0,1,0]))
    return sp.factor(sp.cancel(-s*Mx+c*My))

def main():
    samples = [sp.Rational(2,3), sp.Rational(3,4), sp.Rational(4,5),
               sp.Rational(7,8), sp.Rational(9,10)]
    for b in samples:
        Mt = amplitude_at_b(b)
        coefficients = [
            sp.simplify(sp.limit(sp.diff(Mt,eps,k),eps,0)/sp.factorial(k))
            for k in range(4)
        ]
        assert coefficients[0] == 0
        assert coefficients[1] == 0
        assert coefficients[2] == 0
        assert sp.simplify(coefficients[3]-C3_formula(b)) == 0
        print(f"PASS b={b}: M0=M1=M2=0; M3=C3(b)={sp.N(coefficients[3],12)}")
    print("PASS: five exact rational samples on the tuned branch.")
    print("LIMIT: finite sampling does not prove a universal identity in b.")

if __name__ == "__main__":
    main()
