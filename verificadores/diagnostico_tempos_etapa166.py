"""Etapa 166 — diagnóstico isolado do custo do avaliador numérico.

Não substitui a validação simbólica/matricial da Etapa 159.
Mede separadamente a comparação dual-angular vs referência aninhada e
a extração numérica dos coeficientes c4, c6 e c8.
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
print("ETAPA166: avaliador importado; início das comparações pontuais", flush=True)

for text_z in ("0.1", "0.3"):
    z = mp.mpf(text_z)
    start = time.monotonic()
    dual = numeric.F(z)
    print(f"DUAL concluído z={text_z}; segundos={time.monotonic()-start:.3f}", flush=True)

    start = time.monotonic()
    nested = numeric.F_nested_reference(z)
    error = abs(dual - nested)
    print(
        f"NESTED concluído z={text_z}; erro={mp.nstr(error, 12)}; "
        f"segundos={time.monotonic()-start:.3f}",
        flush=True,
    )
    if error > mp.mpf("1e-55"):
        raise AssertionError(("dual vs nested", text_z, error))

print("ETAPA166: comparações pontuais aprovadas; início dos coeficientes", flush=True)
for power in (4, 6, 8):
    start = time.monotonic()
    value = mp.diff(numeric.F, mp.mpf(0), power) / mp.factorial(power)
    print(
        f"COEF c{power}={mp.nstr(value, 55)}; "
        f"segundos={time.monotonic()-start:.3f}",
        flush=True,
    )

print("PASS: diagnóstico numérico isolado concluído.", flush=True)
