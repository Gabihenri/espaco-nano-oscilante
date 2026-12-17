#!/usr/bin/env python3
"""Recalcula a dobra C1 e os coeficientes C..I em precisão arbitrária.

Integra a matriz fundamental e as sensibilidades necessárias, 2i+j<=7,
em u=Omega*t. A busca crítica usa apenas M_(0,0), M_(0,1); a integração
completa ocorre uma única vez por precisão. Constantes são recriadas após
configurar mp.dps, evitando truncamento prematuro.
"""
import math
import time
import mpmath as mp

GAMMA=mp.mpf("0.03")
K=4*mp.pi*GAMMA
TWO_PI=2*mp.pi
INDICES=tuple((i,j) for i in range(4) for j in range(8) if 2*i+j<=7)
INDEX_POS={ij:n for n,ij in enumerate(INDICES)}
DEGREE=10
TOL_BY_DPS={40:"1e-32",60:"1e-48"}
ACTIVE_TOL="1e-32"
GUESS=("0.712075729483391","0.638124856774669")

def binom(n,k):
    return math.comb(n,k)

def z_derivatives(omega,order=7):
    # Derivadas de z=exp(-K/omega), z^(j)=z*P_j(1/omega).
    p={0:mp.mpf(1)}
    out=[mp.exp(-K/omega)]
    for _ in range(order):
        q={}
        for power,coef in p.items():
            q[power+1]=q.get(power+1,mp.mpf(0))-power*coef
            q[power+2]=q.get(power+2,mp.mpf(0))+K*coef
        p=q
        out.append(mp.exp(-K/omega)*sum(c*omega**(-k) for k,c in p.items()))
    return out

def integrate_jets(eps,omega,indices=INDICES):
    # Integração triangular por peso 2*i+j. Cada bloco contém apenas as
    # sensibilidades de um mesmo peso; todas as dependências não diagonais
    # pertencem a blocos já integrados. Evita um único sistema de 320 ODEs.
    tol=mp.mpf(ACTIVE_TOL)
    index_pos={ij:n for n,ij in enumerate(indices)}
    groups={}
    for ij in indices:
        groups.setdefault(2*ij[0]+ij[1],[]).append(ij)
    # Funde os pesos 0 e 1: as sensibilidades de primeira ordem deixam de
    # consultar repetidamente a interpolação da solução fundamental.
    if 0 in groups and 1 in groups:
        groups[1] = groups.pop(0) + groups[1]

    # Derivadas em Omega da matriz A: fatores independentes de u.
    base=[((-1)**j)*mp.factorial(j)*omega**(-(j+1)) for j in range(8)]
    damp=[-2*GAMMA*x for x in base]
    epsv=eps
    solutions={}
    endpoints={}

    for weight,group in sorted(groups.items()):
        local_pos={ij:n for n,ij in enumerate(group)}
        deps={}
        for i,j in group:
            terms=[]
            for a in range(min(i,1)+1):
                for b in range(j+1):
                    aa=(a,b); bb=(i-a,j-b)
                    if bb not in index_pos:
                        continue
                    if aa not in ((0,b),(1,b)):
                        continue
                    terms.append((a,b,bb,binom(i,a)*binom(j,b)))
            deps[(i,j)]=terms

        def make_rhs(group,local_pos,deps,weight):
            stats={"calls":0,"lower_queries":0,"started":time.monotonic()}
            def rhs(u,y):
                stats["calls"]+=1
                co=mp.cos(u)
                a0=[(mp.mpf(0),base[j],-(1+epsv*co)*base[j],damp[j])
                    for j in range(8)]
                a1=[(mp.mpf(0),mp.mpf(0),-co*base[j],mp.mpf(0))
                    for j in range(8)]
                cache={}
                out=[mp.mpf(0)]*(4*len(group))
                for ij in group:
                    acc0=acc1=acc2=acc3=mp.mpf(0)
                    for a,b,bb,factor in deps[ij]:
                        if bb in local_pos:
                            off=4*local_pos[bb]
                            m0,m1,m2,m3=y[off],y[off+1],y[off+2],y[off+3]
                        else:
                            if bb not in cache:
                                cache[bb]=solutions[bb](u)
                                stats["lower_queries"]+=1
                            lower=cache[bb]
                            m0,m1,m2,m3=lower
                        A=(a1 if a else a0)[b]
                        acc0+=factor*(A[0]*m0+A[1]*m2)
                        acc1+=factor*(A[0]*m1+A[1]*m3)
                        acc2+=factor*(A[2]*m0+A[3]*m2)
                        acc3+=factor*(A[2]*m1+A[3]*m3)
                    k=4*local_pos[ij]
                    out[k],out[k+1],out[k+2],out[k+3]=acc0,acc1,acc2,acc3
                if stats["calls"] % 1000 == 0:
                    elapsed=time.monotonic()-stats["started"]
                    print("JET_PROGRESS weight={} rhs_calls={} lower_queries={} elapsed_s={:.1f}".format(
                        weight,stats["calls"],stats["lower_queries"],elapsed),flush=True)
                return tuple(out)
            return rhs,stats

        rhs,stats=make_rhs(group,local_pos,deps,weight)

        y0=[]
        for ij in group:
            y0.extend((mp.mpf(1),mp.mpf(0),mp.mpf(0),mp.mpf(1))
                      if ij==(0,0) else (mp.mpf(0),)*4)
        print("JET_BLOCK_START weight={} matrices={} components={}".format(
            weight,len(group),len(y0)),flush=True)
        sol=mp.odefun(rhs,mp.mpf(0),tuple(y0),tol=tol,degree=DEGREE)
        endpoint=sol(TWO_PI)
        elapsed=time.monotonic()-stats["started"]
        print("JET_BLOCK_METRICS weight={} rhs_calls={} lower_queries={} elapsed_s={:.1f}".format(
            weight,stats["calls"],stats["lower_queries"],elapsed),flush=True)
        for ij,n in local_pos.items():
            solutions[ij]=lambda u, sol=sol, n=n: sol(u)[4*n:4*n+4]
            endpoints[ij]=endpoint[4*n:4*n+4]
        print("JET_BLOCK_DONE weight={} matrices={}".format(
            weight,len(group)),flush=True)

    z=z_derivatives(omega,7)
    F={}
    for ij,n in index_pos.items():
        y=endpoints[ij]
        val=y[0]+y[3]
        if ij==(0,0):
            val+=1+z[0]
        elif ij[0]==0:
            val+=z[ij[1]]
        F[ij]=val
    y00=endpoints[(0,0)]
    det0=y00[0]*y00[3]-y00[2]*y00[1]
    return F,abs(det0-z[0])

def coeffs_from_jets(F):
    c=mp.sqrt(-2*F[(1,0)]/F[(0,2)])
    d=-(F[(1,1)]+F[(0,3)]*c*c/6)/F[(0,2)]
    nE=(F[(0,2)]*d*d/2+F[(1,1)]*d+F[(2,0)]/2
        +F[(1,2)]*c*c/2+F[(0,3)]*c*c*d/2+F[(0,4)]*c**4/24)
    e=-nE/(F[(0,2)]*c)
    nG=(F[(0,2)]*d*e+F[(0,3)]*(c*c*e+c*d*d)/2
        +F[(0,4)]*c**3*d/6+F[(0,5)]*c**5/120
        +F[(1,1)]*e+F[(1,2)]*c*d+F[(1,3)]*c**3/6
        +F[(2,1)]*c/2)
    g=-nG/(F[(0,2)]*c)
    nh=(c**6*F[(0,6)]/720+c**4*d*F[(0,5)]/24+c**4*F[(1,4)]/24
        +c**3*e*F[(0,4)]/6+c**2*d**2*F[(0,4)]/4
        +c**2*d*F[(1,3)]/2+c**2*g*F[(0,3)]/2
        +c**2*F[(2,2)]/4+c*d*e*F[(0,3)]+c*e*F[(1,2)]
        +d**3*F[(0,3)]/6+d**2*F[(1,2)]/2+d*g*F[(0,2)]
        +d*F[(2,1)]/2+e**2*F[(0,2)]/2+g*F[(1,1)]+F[(3,0)]/6)
    h=-nh/(c*F[(0,2)])
    # [s^7] F(e_c+s^2, Omega_c+X_0(s)); I multiplies C*F_02.
    x=[mp.mpf(0)]*8
    x[1],x[2],x[3],x[4],x[5]=c,d,e,g,h
    powers=[[mp.mpf(0)]*8 for _ in range(8)]
    powers[0][0]=1
    for n in range(1,8):
        for a in range(1,8):
            for b in range(8-a):
                powers[n][a+b]+=powers[n-1][b]*x[a]
    nI=mp.mpf(0)
    for (ei,oj),der in F.items():
        if ei<=3 and 2*ei+oj<=7:
            nI+=der/(mp.factorial(ei)*mp.factorial(oj))*powers[oj][7-2*ei]
    i=-nI/(c*F[(0,2)])
    return c,d,e,g,h,i

def one_precision(dps, initial_guess=None):
    global ACTIVE_TOL,GAMMA,K,TWO_PI
    mp.mp.dps=dps
    print("PRECISION_START dps={}".format(dps), flush=True)
    ACTIVE_TOL=TOL_BY_DPS[dps]
    # Recria constantes somente depois de elevar a precisão.
    GAMMA=mp.mpf("0.03")
    K=4*mp.pi*GAMMA
    TWO_PI=2*mp.pi
    seed=GUESS if initial_guess is None else initial_guess
    epsc,omegac=(mp.mpf(x) for x in seed)
    calls=0
    critical_indices=((0,0),(0,1),(1,0),(1,1),(0,2))
    tol=mp.mpf(TOL_BY_DPS[dps])
    print("CRITICAL_SEARCH_START dps={} method=analytic-newton".format(dps), flush=True)
    for iteration in range(5):
        Fc,_=integrate_jets(epsc,omegac,indices=critical_indices)
        calls+=1
        r0,r1=Fc[(0,0)],Fc[(0,1)]
        residual=max(abs(r0),abs(r1))
        print("CRITICAL_ITER dps={} iteration={} residual={} eps={} omega={}".format(
            dps,iteration,mp.nstr(residual,8),mp.nstr(epsc,dps-5),mp.nstr(omegac,dps-5)),flush=True)
        if residual<=tol:
            break
        jac=mp.matrix([[Fc[(1,0)],Fc[(0,1)]],
                       [Fc[(1,1)],Fc[(0,2)] ]])
        delta=mp.lu_solve(jac,mp.matrix([-r0,-r1]))
        # The seed is already in the local fold neighborhood. Reject a
        # Newton step that leaves that neighborhood instead of wandering.
        if abs(delta[0])>mp.mpf("1e-3") or abs(delta[1])>mp.mpf("1e-3"):
            raise AssertionError("critical Newton step left local neighborhood")
        epsc+=delta[0]
        omegac+=delta[1]
    else:
        raise AssertionError("critical Newton iteration limit")
    print("CRITICAL_SEARCH_DONE dps={} calls={}".format(dps,calls), flush=True)
    F,liouville=integrate_jets(epsc,omegac)
    if abs(F[(0,0)])>mp.mpf(TOL_BY_DPS[dps])*100:
        raise AssertionError("critical F residual")
    if abs(F[(0,1)])>mp.mpf(TOL_BY_DPS[dps])*100:
        raise AssertionError("critical F_omega residual")
    if abs(F[(1,0)])<mp.mpf("1e-5") or abs(F[(0,2)])<mp.mpf("1e-3"):
        raise AssertionError("fold degeneracy")
    cs=coeffs_from_jets(F)
    print("PRECISION dps={} integrations={} tol={}".format(dps,calls+1,TOL_BY_DPS[dps]))
    print("CRITICAL eps={} omega={} F={} Fomega={} liouville={}".format(
        mp.nstr(epsc,dps-5),mp.nstr(omegac,dps-5),mp.nstr(F[(0,0)],6),
        mp.nstr(F[(0,1)],6),mp.nstr(liouville,6)))
    for name,val in zip(("C","D","E","G","H","I"),cs):
        print("COEFF {}={}".format(name,mp.nstr(val,dps-5)))
    return epsc,omegac,cs,liouville

def main():
    a=one_precision(40)
    seed60=(mp.nstr(a[0],38),mp.nstr(a[1],38))
    b=one_precision(60,initial_guess=seed60)
    drift_point=max(abs(a[0]-b[0]),abs(a[1]-b[1]))
    drift_coeff=max(abs(x-y)/max(1,abs(y)) for x,y in zip(a[2],b[2]))
    print("CROSS_PRECISION critical_point_drift={}".format(mp.nstr(drift_point,8)))
    print("CROSS_PRECISION max_relative_coefficient_drift={}".format(mp.nstr(drift_coeff,8)))
    print("LIMIT: derivação por sensibilidades em precisão arbitrária; sem aritmética intervalar, prova de convergência ou bound rigoroso.")
    if drift_point>mp.mpf("1e-25") or drift_coeff>mp.mpf("1e-20"):
        raise AssertionError("cross-precision drift above threshold")

if __name__=="__main__":
    main()
