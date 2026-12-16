# Diário — inclinação e curvatura locais em amplitude

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet amortecido.

## Motivação

A auditoria anterior homologou monotonicidade não decrescente em 13 amplitudes para dois casos de ordem 3. O passo seguinte é quantificar a inclinação local e verificar se a aproximação linear é adequada, sem extrapolar para uma lei global.

## Protocolo

Dois casos \((\gamma,n)=(.01,3),(.03,3)\), mesma janela de amplitude e duas resoluções (3201/1024 e 6401/2048). O verificador ajusta polinômio quadrático e registra inclinação, curvatura, \(R^2\), resíduo e diferenças segundas.

- Verificador: [C1_inclinacao_curvatura_local_amplitude.py](../verificadores/C1_inclinacao_curvatura_local_amplitude.py)
- Workflow: [CI de inclinação e curvatura](../.github/workflows/C1-inclinacao-curvatura-local-amplitude.yml)

## Estado inicial

Experimento preparado; resultados dependem da execução da CI.


## Resultado homologado — CI 49780192321

Execução [49780192321](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49780192321), job `slope-curvature-audit`, concluída com sucesso.

| γ | Resolução (frequências/subpassos) | Inclinação | Curvatura | R² | Resíduo absoluto máximo |
|---:|---:|---:|---:|---:|---:|
| .01 | 3201 / 1024 | 0.0612531613 | -0.4465147953 | 0.999999908667 | 3.0711e-9 |
| .01 | 6401 / 2048 | 0.0612529721 | -0.4465116326 | 0.999999908668 | 3.0711e-9 |
| .03 | 3201 / 1024 | 0.1284603345 | +1.6789225734 | 0.999999501365 | 2.1412e-8 |
| .03 | 6401 / 2048 | 0.1287232977 | -0.2702667421 | 0.999999992423 | 1.8589e-9 |

Para γ=.01, as diferenças entre resoluções foram 1.8925e-7 na inclinação e 3.1627e-6 na curvatura. As segundas diferenças discretas foram negativas em todos os pontos, entre -0.44749 e -0.44554: evidência de concavidade local negativa estável na amostra.

Para γ=.03, a diferença entre inclinações foi 2.6296e-4, mas a curvatura variou 1.94919 entre as resoluções e mudou de sinal. Na grade grossa, as segundas diferenças oscilaram de -0.2719 a +16.5536; na fina, permaneceram negativas, aproximadamente entre -0.27084 e -0.26969. O excelente R² do ajuste grosso não elimina esse problema: o valor da curvatura é sensível à resolução espectral e não deve ser interpretado.

**Conclusão:** homologada a estimativa local estável para γ=.01. Para γ=.03, a inclinação positiva é consistente, mas a curvatura fica não homologada. A monotonicidade amostrada continua sendo a afirmação mais forte comum aos dois casos. Nenhum resultado é uma lei global ou uma previsão cosmológica.

## Limites

Ajuste local em dados discretos, não prova de derivabilidade, monotonicidade global ou lei física. O modelo continua sendo Mathieu amortecido com modulação externa prescrita.
