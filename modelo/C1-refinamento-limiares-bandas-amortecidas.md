# C1 — refinamento dos limiares amortecidos das bandas secundárias

## Pergunta

Os brackets encontrados na varredura discreta podem ser estreitados sem confundir limiar operacional, resolução espectral e erro de integração?

## Modelo e critério

\[
\ddot q+2\gamma\dot q+[1+\epsilon\cos(\Omega t)]q=0,
\qquad \mu_q=\mu_y-\gamma.
\]

A classificação numérica é instável quando \(\max_\Omega\mu_q>10^{-6}\). O refinamento aplica bisseção em amplitude somente aos quatro brackets que a varredura anterior efetivamente detectou:

| \(\gamma\) | Ordem \(n\) | Bracket inicial |
|---:|---:|---:|
| 0.01 | 2 | (0.25, 0.30] |
| 0.01 | 3 | (0.45, 0.50] |
| 0.02 | 2 | (0.35, 0.40] |
| 0.03 | 2 | (0.45, 0.50] |

A rotina faz dez iterações de bisseção, com 1601 frequências e 1024 subpassos por período. Depois testa os extremos refinados em três combinações de resolução: (1601,512), (1601,2048) e (3201,1024). A monodromia transformada deve preservar determinante unitário dentro de \(5\times10^{-10}\).

## Resultados CI

A [CI 49777615179](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49777615179) terminou com sucesso.

| \(\gamma\) | \(n\) | Estável até \(\epsilon\) | Instável em \(\epsilon\) | Largura final |
|---:|---:|---:|---:|---:|
| 0.01 | 2 | 0.2825195313 | 0.2825683594 | \(4.883\times10^{-5}\) |
| 0.01 | 3 | 0.4974121094 | 0.4974609375 | \(4.883\times10^{-5}\) |
| 0.02 | 2 | 0.3992187500 | 0.3992675781 | \(4.883\times10^{-5}\) |
| 0.03 | 2 | 0.4885742187 | 0.4886230469 | \(4.883\times10^{-5}\) |

As classificações estável/instável dos dois extremos foram preservadas nas três combinações de resolução examinadas. Para \(n=3,\gamma=0.01\), o expoente no extremo estável ficou positivo em duas verificações, mas abaixo do limiar operacional \(10^{-6}\); portanto, não contradiz a classificação definida.

O maior erro de determinante reportado ficou abaixo de \(2.5\times10^{-14}\). As frequências de pico mantiveram-se próximas entre resoluções; a malha de 3201 pontos deslocou alguns picos em até aproximadamente \(7.5\times10^{-5}\) na variável \(\Omega\).

## Limitações e interpretação

- Os valores são brackets refinados de um critério numérico operacional, não raízes exatas de uma fronteira analítica.
- A bisseção pressupõe que a classificação cruza o limiar uma vez no bracket local; não prova monotonicidade global em amplitude.
- A maximização ocorre em janelas finitas centradas em \(2\sqrt{1-\gamma^2}/n\).
- O teste de 3201 frequências é uma verificação de sensibilidade, não prova de convergência espectral absoluta.
- Bandas não detectadas no mapa anterior não entram na bisseção. Ausência de detecção não significa inexistência.
- O critério \(10^{-6}\) é operacional e não uma fronteira matemática exata de estabilidade.

O sistema continua sendo um oscilador de Mathieu amortecido com modulação prescrita. Nenhum resultado desta etapa constitui demonstração de ressonância no modelo cosmológico do Espaço Nano-Oscilante.
