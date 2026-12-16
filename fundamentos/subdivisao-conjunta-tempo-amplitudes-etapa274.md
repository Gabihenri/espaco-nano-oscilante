# Subdivisão adaptativa conjunta tempo–amplitudes — Etapa 274

## Pergunta
A subdivisão do domínio conjunto em cinco coordenadas (tempo e quatro amplitudes) melhora a cobertura em comparação com a subdivisão somente das amplitudes da Etapa 273?

## Método
Cada uma das 16 macrocélulas temporais de [-1,1] é refinada recursivamente. A cada nível, subdivide-se uma coordenada segundo a sequência cíclica tempo, x, y, z, h. Os pontos médios são racionais exatos. Cada folha é avaliada com o motor Arb e só é aceita quando todos os limites inferiores de Gershgorin são estritamente positivos.

## Configuração
- Domínio temporal global: [-1,1], inicialmente em 16 macrocélulas.
- Cubos de amplitudes: [-s,s]^4, para s=8,12,16.
- Precisão: 70 dígitos Arb.
- Profundidade máxima: 10.
- Implementação: verificadores/etapa274_cobertura_conjunta.py.
- Execução: [CI 49703504242](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49703504242), concluída com sucesso.

## Resultado observado
Os logs da execução registram seis testes aprovados e os seguintes resultados:

| Escala | Macrocélulas temporais cobertas | Folhas certificadas | Folhas inconclusivas | Menor limite inferior positivo |
|---:|---:|---:|---:|---:|
| s=8 | 16/16 | 34 | 0 | 0,01893196864755425 |
| s=12 | 16/16 | 717 | 0 | 0,00414646033507895 |
| s=16 | 11/16 | 2417 | 768 | 0,000119359858203337 |

A subdivisão conjunta certificou integralmente o domínio temporal [-1,1] para s=8 e s=12. Para s=16, 11 das 16 macrocélulas foram integralmente cobertas; as demais contêm folhas que permaneceram inconclusivas até a profundidade máxima.

## Comparação com a Etapa 273
Na Etapa 273, a subdivisão apenas das amplitudes cobriu integralmente s=8, mas não cobriu todo o domínio temporal para s=12 e s=16. A estratégia conjunta melhorou a cobertura de s=12 para 16/16 macrocélulas e avançou parcialmente em s=16. Isso é uma comparação de cobertura pelo critério implementado, não uma demonstração de optimalidade do algoritmo.

## Critério de interpretação
Uma macrocélula temporal só é integralmente coberta se todas as folhas espaço-temporais dela forem certificadas. Folhas inconclusivas não demonstram autovalor negativo, indefinição ou instabilidade.

Mesmo uma cobertura integral vale apenas para a Hessiana truncada herdada da Etapa 254, no domínio efetivamente coberto e sob as hipóteses de enclosure do Arb. Não prova estabilidade dinâmica completa nem valida a truncagem como teoria física completa. O certificado de Gershgorin é suficiente, mas não necessário, para positividade definida.

## Estado
**Etapa 274 homologada:** execução da CI concluída com sucesso, logs inspecionados e seis testes aprovados. Resultados numéricos registrados acima.
