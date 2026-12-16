# Diário — convergência das bandas secundárias

**Data:** 17/12/2026  
**Trilha:** C1 — ressonância paramétrica em modelo toy.

## Motivação

A quarta banda para \(\epsilon=0.20\) apareceu em apenas duas amostras na grade anterior. A largura não estava resolvida. Esta etapa separa o erro de discretização em frequência do erro associado ao passo temporal.

## Protocolo registrado

- Ordens 3 e 4; amplitudes 0.20 e 0.30.
- Refinamento de frequência: 801, 1601, 3201 pontos com 1024 subpassos.
- Refinamento temporal: 512, 1024, 2048 subpassos com 1601 frequências.
- Limiar operacional \(\mu>10^{-6}\).
- Verificação do determinante da monodromia contra 1.

## Resultados

A preencher exclusivamente a partir dos logs da execução CI. A estabilidade de uma banda será avaliada pela evolução do pico, da largura amostrada e do número de pontos ativos. A largura não será tratada como fronteira exata.

**Estado inicial:** aguardando CI.


## Auditoria da CI — execução 49774963039

Job `153343050924`: **completed / success**. Os passos de instalação e execução do verificador passaram.

### Convergência temporal

Com 1601 frequências, o refinamento de 512 para 2048 subpassos produziu pequenas variações nos picos:

| ε | Ordem | μ (512) | μ (1024) | μ (2048) |
|---:|---:|---:|---:|---:|
| 0.20 | 3 | 0.0006348775 | 0.0006348879 | 0.0006348905 |
| 0.20 | 4 | 0.0000895346 | 0.0000895366 | 0.0000895370 |
| 0.30 | 3 | 0.0021574016 | 0.0021574328 | 0.0021574405 |
| 0.30 | 4 | 0.0004570192 | 0.0004570252 | 0.0004570267 |

### Convergência espectral

| ε | Ordem | Largura amostrada: 801 | 1601 | 3201 pontos |
|---:|---:|---:|---:|---:|
| 0.20 | 3 | 0.0007875 | 0.00083125 | 0.00083125 |
| 0.20 | 4 | 0 | 0.0000500 | 0.0000750 |
| 0.30 | 3 | 0.0028000 | 0.00284375 | 0.002865625 |
| 0.30 | 4 | 0.0004000 | 0.0004250 | 0.0004500 |

Os picos de ordem 3 e 4 permaneceram praticamente invariantes nas grades testadas. As larguras amostradas de ordem 3 também se estabilizaram razoavelmente. Já a ordem 4, especialmente para ε=0.20, ainda não tem largura convergida: a contagem de pontos ativos cresce de 1 para 7 quando a malha passa de 801 para 3201 pontos.

Erro máximo do determinante em todas as varreduras: inferior a \(2.1\times10^{-14}\).

### Decisão

- **Homologado:** estabilidade numérica dos expoentes máximos nas resoluções temporais testadas.
- **Parcialmente homologado:** localização do pico de ordem 4.
- **Não homologado:** largura precisa da banda de ordem 4, sobretudo para ε=0.20.
- **Não inferido:** qualquer consequência para o modelo cosmológico Espaço Nano-Oscilante.

As duas execuções antigas da Etapa 308 terminaram posteriormente como `cancelled` (49758739426 e 49758757994). Não há resultado científico aprovado delas; a pendência permanece sem homologação.
