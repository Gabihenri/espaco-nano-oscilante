# Convergência numérica dos modos escalares

**Data:** 15/12/2026

Foi executado um teste de convergência para o campo escalar canônico com potencial quadrático, nas unidades \(M_{\rm Pl}=m=1\). A varredura cobre \(\chi_0=0.5,1,2,3\), \(k=0,1,3,10\) e três combinações de tolerâncias e passo máximo.

## Resultado principal

A classificação do mínimo de \(M_Q^2\) permanece: positivo para \(\chi_0=0.5\), negativo para \(\chi_0=1,2,3\). As amplificações máximas dos modos permanecem estáveis entre as configurações grosseira, nominal e refinada, com diferenças coarse–refined abaixo de \(2\times10^{-6}\).

A malha de avaliação passou de 3.001 para 12.001 pontos. Isso refinou os valores discretos dos extremos, sem mudar a conclusão qualitativa do estudo anterior.

## Validação e ressalvas

- Script de convergência preparado para testar automaticamente os limites coarse–refined.
- Controle interno da restrição de Friedmann com limite \(10^{-10}\).
- Resultados numéricos clássicos, dependentes das condições iniciais escolhidas.
- Não constitui prova de estabilidade global nem validação física do mecanismo nano-oscilante.
- CI deverá ser verificado após a publicação.

## Próximo passo

Investigar a dependência das condições iniciais de \(Q_k\), distinguindo amplificação física de normalização clássica arbitrária, antes de interpretar os modos como previsões observacionais.
