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

Para \(\gamma=0.04\) e \(0.05\), nenhuma ordem apresentou instabilidade até \(\epsilon=0.50\). Para \(\gamma=0.02\), ordem 3 e ordem 4, e para os demais casos não listados, também não houve detecção até o teto testado. Isso é uma conclusão limitada à janela, grade e resolução do protocolo.

O maior erro de determinante observado no log ficou na ordem de \(10^{-14}\), abaixo da tolerância \(5\times10^{-10}\). O job foi aprovado, mas isso valida apenas a execução e os controles codificados.

## Nova etapa de refinamento

Foi adicionado um verificador de bisseção para os quatro brackets observados. O protocolo usa dez iterações, grade espectral de 1601 pontos, 1024 subpassos por período e verificações adicionais com resoluções temporais/espectrais alternativas.

**CI de refinamento:** criada pelo workflow `.github/workflows/C1-refinamento-limiares-bandas-amortecidas.yml`.  
**Estado científico:** aguardando execução e auditoria dos logs. Nenhum limiar refinado está homologado nesta entrada.

## Interpretação provisória

A primeira transição detectada desloca-se para amplitudes maiores conforme aumenta \(\gamma\), na ordem 2. A ordem 3 só foi detectada na menor dissipação examinada. Esse padrão sugere supressão pelo amortecimento neste toy model, mas não autoriza extrapolação para lei contínua nem para o Espaço Nano-Oscilante físico.

## Próximos passos

1. Auditar os resultados da bisseção e verificar se os brackets permanecem classificados nas resoluções alternativas.
2. Se houver mudança de classificação, ampliar a janela ou refinar a malha espectral antes de aceitar o limiar.
3. Investigar ordens 3 e 4 não detectadas com varredura adaptativa, sem converter ausência de detecção em ausência física.
4. Manter explícita a separação entre o oscilador toy e as equações cosmológicas do projeto.
