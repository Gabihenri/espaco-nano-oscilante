- [Etapa 185 — teste espectral do fluxo de calor geométrico](etapa-185-teste-espectral-fluxo-calor-geometrico.md) — acoplamento dos modos q±k observado; erro da aproximação linear reduz por fator ≈4 ao dividir ε por 2; autoadjunção ponderada e conservação verificadas localmente.
- Script: [etapa185_fluxo_calor_geometrico_modos_laterais.py](etapa185_fluxo_calor_geometrico_modos_laterais.py); testes: [test_etapa185_fluxo_calor_geometrico.py](test_etapa185_fluxo_calor_geometrico.py). Execução local equivalente 4/4 aprovada; CI remota não alegada.

# Simulações

Código e experimentos numéricos reproduzíveis. Cada simulação deve documentar objetivo, equações, método, parâmetros com unidades, condições iniciais/de contorno, tolerâncias, testes de convergência e limitações.

Simulações exploratórias não substituem demonstrações analíticas nem evidência experimental.

## Benchmark estatístico C1

- [Benchmark de isotropização de direções independentes](../modelo/benchmark-estatistico-isotropizacao-C1.md)
- O verificador associado testa um tensor direcional proxy; não integra equações de campo nem deve ser interpretado como solução cosmológica.
