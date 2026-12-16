# Diário — refinamento dos limiares amortecidos

**Data:** 17/12/2026  
**Trilha:** C1 — teste de Floquet amortecido, bandas secundárias.

## Resultado da auditoria do mapa discreto

A execução [CI 49776974940](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49776974940) terminou com sucesso. O log identificou quatro transições na grade grosseira:

| \(\gamma\) | Ordem | Último estável | Primeiro instável |
|---:|---:|---:|---:|
| 0.01 | 2 | 0.25 | 0.30 |
| 0.01 | 3 | 0.45 | 0.50 |
| 0.02 | 2 | 0.35 | 0.40 |
| 0.03 | 2 | 0.45 | 0.50 |

Para \(\gamma=0.04\) e \(0.05\), nenhuma ordem apresentou instabilidade até \(\epsilon=0.50\). Para \(\gamma=0.02\), ordens 3 e 4, e para os demais pares não listados, também não houve detecção até o teto testado. Isso é uma conclusão limitada à janela, grade e resolução do protocolo.

O maior erro de determinante observado no log ficou na ordem de \(10^{-14}\), abaixo da tolerância \(5\times10^{-10}\). O job foi aprovado, mas isso valida apenas a execução e os controles codificados.

## Refinamento por bisseção

Foi adicionado um verificador com dez iterações de bisseção, 1601 frequências e 1024 subpassos por período. A CI [49777615179](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49777615179) terminou com sucesso e produziu:

| \(\gamma\) | Ordem | Último estável | Primeiro instável | Largura |
|---:|---:|---:|---:|---:|
| 0.01 | 2 | 0.2825195313 | 0.2825683594 | \(4.883\times10^{-5}\) |
| 0.01 | 3 | 0.4974121094 | 0.4974609375 | \(4.883\times10^{-5}\) |
| 0.02 | 2 | 0.3992187500 | 0.3992675781 | \(4.883\times10^{-5}\) |
| 0.03 | 2 | 0.4885742187 | 0.4886230469 | \(4.883\times10^{-5}\) |

Os quatro brackets mantiveram a classificação dos extremos em verificações com (1601 frequências, 512 passos), (1601, 2048) e (3201, 1024). O maior erro do determinante transformado foi inferior a \(2.5\times10^{-14}\). Na ordem 3 com \(\gamma=0.01\), o extremo estável apresentou expoente ligeiramente positivo em algumas resoluções, mas permaneceu abaixo do critério operacional \(10^{-6}\).

## Interpretação

Os limiares detectados da ordem 2 aumentam com o amortecimento nos três valores em que houve transição: aproximadamente 0.28254, 0.39924 e 0.48860. Isso é compatível com supressão por amortecimento no oscilador testado. A banda de ordem 3 aparece apenas para o menor amortecimento examinado e muito perto de \(\epsilon=0.5\).

Não ajustamos uma lei funcional: três limiares de ordem 2 são insuficientes para sustentar uma lei de escala, e os dados pertencem a um modelo linear com modulação prescrita. A ordem 4 e outras combinações sem detecção continuam inconclusivas.

## Próximos passos

1. Fazer varredura adaptativa para ordens 3 e 4 e amortecimentos restantes, com maior densidade espectral perto das bandas estreitas.
2. Verificar se os resultados mudam ao ampliar as janelas de frequência.
3. Só depois avaliar ajuste quantitativo da fronteira \(\epsilon_c(\gamma,n)\), incluindo incerteza numérica.
4. Manter explícita a separação entre o oscilador toy e as equações cosmológicas do projeto.
