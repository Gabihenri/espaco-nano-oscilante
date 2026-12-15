"""Etapa 145 — comparação matricial/escalar em pontos genéricos.

Requer mpmath. Executar da raiz do repositório:
    python verificadores/comparar_vertices_etapa145.py
"""
import mpmath as mp

mp.mp.dps = 70
a, b = 1/mp.sqrt(3), mp.mpf(4)/5
P, Q = mp.mpf(1), mp.mpf(7)/10

def dot(u, v):
    return sum(u[i]*v[i] for i in range(3))

def outer(u, v):
    return mp.matrix([[u[i]*v[j] for j in range(3)] for i in range(3)])

def trace(M):
    return sum(M[i, i] for i in range(3))

def matrix_vertex(waves, t):
    total = mp.mpc(0)
    for i in range(3):
        j, k = [n for n in range(3) if n != i]
        ki, wi, ei = waves[i]
        kj, wj, ej = waves[j]
        kk, wk, ek = waves[k]
        A = 1j*(outer(ki, ei)+outer(ei, ki))
        C = wj*wk-dot(kj, kk)
        D = C*(outer(ej, ek)+outer(ek, ej))
        total += 2*trace(A)*trace(D)+2*t*trace(A*D)
    return total

def scalar_vertex(waves, t):
    total = mp.mpc(0)
    for i in range(3):
        j, k = [n for n in range(3) if n != i]
        ki, wi, ei = waves[i]
        kj, wj, ej = waves[j]
        kk, wk, ek = waves[k]
        C = wj*wk-dot(kj,kk)
        first = dot(ki,ei)*dot(ej,ek)
        four = (dot(ei,ej)*dot(ek,ki)+dot(ki,ej)*dot(ek,ei)
                +dot(ei,ek)*dot(ej,ki)+dot(ki,ek)*dot(ej,ei))
        total += 8j*C*first+2j*t*C*four
    return total

def make_state(t, theta):
    x = -(t+2)/(7*t+6)
    y = mp.sqrt(1-x*x)
    S0 = (426-143*t-80*mp.sqrt(3)*mp.sqrt(-51*t*t-160*t-84))/(230*(7*t+6))
    R0 = (17-10*S0)/(8*mp.sqrt(3))
    den = a*R0-b*(Q-S0-x)
    Sdot = b*P*S0*y/den
    S = S0+Sdot*theta
    ct, st = mp.cos(theta), mp.sin(theta)
    p = mp.matrix([-P,0,0])
    q = mp.matrix([Q*x,Q*y,0])
    s = mp.matrix([S*(ct*x-st*y),S*(ct*y+st*x),0])
    r, qi = p+q-s, q-s
    nr, ni = mp.sqrt(dot(r,r)), mp.sqrt(dot(qi,qi))
    mr = -r
    ep = mp.matrix([-1,0,0])
    emr = mp.matrix([-mr[1]/nr,mr[0]/nr,0])
    eint = qi/ni
    waves = [(p,a*P,ep),(mr,-b*nr,emr),(qi,b*nr-a*P,eint)]
    return locals()

def check(t):
    def vm(th):
        st=make_state(t,th)
        return matrix_vertex(st["waves"],t)
    def vs(th):
        st=make_state(t,th)
        return scalar_vertex(st["waves"],t)
    st=make_state(t,mp.mpf(0))
    value_m, value_s = vm(0), vs(0)
    deriv_m, deriv_s = mp.diff(vm,0), mp.diff(vs,0)
    momentum_res = st["p"]-st["r"]+st["qi"]
    energy_res = sum(w[1] for w in st["waves"])
    pol_norms = [dot(w[2],w[2]) for w in st["waves"]]
    tol = mp.mpf("1e-55")
    assert abs(value_m) < tol and abs(value_s) < tol
    assert abs(deriv_m-deriv_s) < tol
    assert max(abs(momentum_res[i]) for i in range(3)) < mp.mpf("1e-60")
    assert abs(energy_res) < mp.mpf("1e-60")
    assert max(abs(v-1) for v in pol_norms) < mp.mpf("1e-60")
    return st["nr"], st["ni"], value_m, deriv_m, deriv_s

if __name__ == "__main__":
    print("z | ||r|| | ||q-s|| | dtheta V_L (matrix) | matrix-scalar")
    for zs in ["0.015","0.04","0.09","0.17"]:
        z = mp.mpf(zs)
        nr, ni, v, dm, ds = check(-1-z*z)
        print(zs, mp.nstr(nr,18), mp.nstr(ni,18),
              mp.nstr(dm,24), mp.nstr(abs(dm-ds),5))
    print("PASS: 4 generic points; closure, polarization and vertex checks.")
