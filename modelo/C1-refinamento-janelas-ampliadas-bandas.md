# C1 — refinamento de bandas secundárias em janelas ampliadas

## Motivação

A varredura adaptativa encontrou transições de ordens 3 e 4 em combinações que não haviam sido detectadas no mapa anterior. Antes de refinar os limiares, é necessário verificar se a classificação persiste ao ampliar a janela de frequência.

## Casos submetidos ao refinamento

| \(\gamma\) | Ordem | Bracket inicial |
|---:|---:|---:|
| 0.01 | 3 | (0.45, 0.50] |
| 0.01 | 4 | (0.60, 0.65] |
| 0.02 | 3 | (0.60, 0.65] |
| 0.02 | 4 | (0.75, 0.80] |
| 0.03 | 3 | (0.70, 0.75] |
| 0.04 | 3 | (0.75, 0.80] |

## Protocolo

- Semi-larguras espectrais ampliadas para 0.16 (ordem 3) e 0.10 (ordem 4).
- Bisseção de 12 iterações.
- Grade principal: 6401 frequências e 2048 subpassos por período.
- Verificações independentes nos extremos: (3201,1024) e (6401,2048).
- Critério operacional: \(\max_\Omega\mu_q>10^{-6}\).
- Erro do determinante da monodromia transformada: máximo permitido \(5\times10^{-10}\).

Se a ampliação da janela invalidar a classificação do bracket inicial, o caso será rejeitado para refinamento e reportado explicitamente, sem forçar uma bisseção.

## Limitações

As janelas ampliadas continuam finitas. A bisseção local não demonstra monotonicidade global em amplitude, e a classificação depende do critério numérico \(10^{-6}\). O integrador por coeficientes congelados exige análise de convergência; determinante unitário é controle necessário, mas não suficiente.

Nenhum resultado do toy model constitui evidência direta de ressonância no Espaço Nano-Oscilante cosmológico.
