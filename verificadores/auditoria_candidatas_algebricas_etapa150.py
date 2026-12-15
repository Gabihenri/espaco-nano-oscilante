"""Etapa 150 — auditoria algébrica das candidatas para c4 e c6.

Executar da raiz:
    python verificadores/auditoria_candidatas_algebricas_etapa150.py

O teste numérico não prova que as candidatas sejam exatas. A prova
exigirá uma derivação por jatos formais ou identidade simbólica.
Requer mpmath e sympy.
"""
import importlib.util
from pathlib import Path
import mpmath as mp
import sympy as sp

mp.mp.dps = 110
source = Path(__file__).with_name("coeficientes_pares_u_etapa149.py")
spec = importlib.util.spec_from_file_location("etapa149", source)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

# Recalcula independentemente a expansão a partir do avaliador matricial
# da etapa 149, em vez de reutilizar os números escritos no relatório.
coeff = mp.taylor(mod.F, mp.mpf(0), 8)
sqrt3 = sp.sqrt(3)
candidate4 = (sp.Integer(1397680128)-sp.Integer(817239040)*sqrt3)/sp.Integer(198375)
candidate6 = (-sp.Integer(434162221056)+sp.Integer(252355456000)*sqrt3)/sp.Integer(4959375)

def mp_eval(expr):
    return mp.mpf(str(sp.N(expr, 105)))

c4_num = mp.im(coeff[4])
c6_num = mp.im(coeff[6])
c4_exact_candidate = mp_eval(candidate4)
c6_exact_candidate = mp_eval(candidate6)
err4 = abs(c4_num-c4_exact_candidate)
err6 = abs(c6_num-c6_exact_candidate)

print("Im(c4) numerical :", mp.nstr(c4_num, 95))
print("c4 candidate     :", sp.simplify(candidate4))
print("absolute residual:", mp.nstr(err4, 12))
print("minpoly(c4 candidate):",
      sp.minpoly(candidate4).as_expr())
print()
print("Im(c6) numerical :", mp.nstr(c6_num, 95))
print("c6 candidate     :", sp.simplify(candidate6))
print("absolute residual:", mp.nstr(err6, 12))
print("minpoly(c6 candidate):",
      sp.minpoly(candidate6).as_expr())

# Residuals are diagnostic only. They do not certify equality.
assert err4 < mp.mpf("1e-90")
assert err6 < mp.mpf("1e-90")
print("\nPASS: both candidates reproduce the independently recomputed")
print("matrix-series coefficients to the stated numerical tolerance.")
print("WARNING: numerical agreement is not an exact proof.")
