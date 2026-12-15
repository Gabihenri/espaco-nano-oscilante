"""Etapa 166 — diagnóstico isolado do avaliador numérico.

Compara separadamente:
1. vértices escalares e matriciais em theta=0;
2. derivada angular escalar e matricial;
3. propagação dual contra derivada angular escalar por mp.diff.

Não certifica coeficientes de Taylor.
"""
import importlib.util
import time
from pathlib import Path
import mpmath as mp

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "comparacao_numerica_assinada_etapa156.py"
spec = importlib.util.spec_from_file_location("numeric_etapa166", SOURCE)
numeric = importlib.util.module_from_spec(spec)
spec.loader.exec_module(numeric)

mp.mp.dps = 75
a, b = numeric.a, numeric.b
P, Q = numeric.P, numeric.Q


def scalar_vertex_plain(waves, t):
    total = mp.mpc(0)
    for i in range(3):
        j, k = [n for n in range(3) if n != i]
        ki, wi, ei = waves[i]
        kj, wj, ej = waves[j]
        kk, wk, ek = waves[k]
        C = wj * wk - numeric.dot(kj, kk)
        bracket = (
            2 * numeric.dot(ki, ei) * numeric.dot(ej, ek)
            + t * (
                numeric.dot(ei, ej) * numeric.dot(ki, kk)
                + numeric.dot(ei, ek) * numeric.dot(ki, kj)
            )
        )
        total += 4j * C * bracket
    return total


def scalar_vertices(z, theta=0):
    u = z*z
    t = -1-u
    x = (1-u)/(1+7*u)
    y = 4*z*mp.sqrt(1+3*u)/(1+7*u)
    rad = 25+58*u-51*u*u
    S0 = (569+143*u-80*mp.sqrt(3)*mp.sqrt(rad))/(-230*(1+7*u))
    R0 = (17-10*S0)/(8*mp.sqrt(3))
    ybar = 4*mp.sqrt(1+3*u)/(1+7*u)
    denominator = a*R0-b*(Q-S0-x)
    Sdot = z*b*P*S0*ybar/denominator
    S = S0+Sdot*theta

    p = mp.matrix([-P, 0, 0])
    q = mp.matrix([Q*x, Q*y, 0])
    s = mp.matrix([
        S*(mp.cos(theta)*x-mp.sin(theta)*y),
        S*(mp.cos(theta)*y+mp.sin(theta)*x), 0])
    r = p+q-s
    qi = q-s
    nr = mp.sqrt(numeric.dot(r, r))
    ns = mp.sqrt(numeric.dot(s, s))
    ni = mp.sqrt(numeric.dot(qi, qi))

    ep = mp.matrix([-1, 0, 0])
    eq = mp.matrix([x, y, 0])
    emr = mp.matrix([r[1]/nr, -r[0]/nr, 0])
    ems = mp.matrix([s[0]/ns, s[1]/ns, 0])
    eint = qi/ni
    omega = b*nr-a*P

    vl = scalar_vertex_plain([
        (p, a*P, ep),
        (-r, -b*nr, emr),
        (qi, omega, eint)], t)
    vr = scalar_vertex_plain([
        (q, a*Q, eq),
        (-s, -a*ns, ems),
        (-qi, -omega, eint)], t)
    return vl, vr


print("ETAPA166: início da comparação escalar/matricial", flush=True)
for text_z in ("0.1", "0.3"):
    z = mp.mpf(text_z)
    vl_m, vr_m = numeric.vertices(z, mp.mpf(0))
    vl_s, vr_s = scalar_vertices(z, mp.mpf(0))
    print(
        f"z={text_z}: erro VL={mp.nstr(abs(vl_s-vl_m), 12)}; "
        f"erro VR={mp.nstr(abs(vr_s-vr_m), 12)}",
        flush=True,
    )

    start = time.monotonic()
    dvl_m = mp.diff(lambda th: numeric.vertices(z, th)[0], mp.mpf(0))
    print(f"derivada angular matricial: {time.monotonic()-start:.3f}s", flush=True)

    start = time.monotonic()
    dvl_s = mp.diff(lambda th: scalar_vertices(z, th)[0], mp.mpf(0))
    print(f"derivada angular escalar: {time.monotonic()-start:.3f}s", flush=True)

    dual_product = numeric.F(z)
    scalar_product = dvl_s * vr_s
    matrix_product = dvl_m * vr_m
    print(
        f"z={text_z}: erro dVL escalar/matricial={mp.nstr(abs(dvl_s-dvl_m), 12)}; "
        f"erro produto dual/escalar={mp.nstr(abs(dual_product-scalar_product), 12)}; "
        f"erro escalar/matriz={mp.nstr(abs(scalar_product-matrix_product), 12)}; "
        f"erro dual/matriz={mp.nstr(abs(dual_product-matrix_product), 12)}",
        flush=True,
    )

print("ETAPA166: diagnóstico de decomposição concluído.", flush=True)
