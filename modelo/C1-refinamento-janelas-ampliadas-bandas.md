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


## Resultado auditado — CI 49778143923

A execução [49778143923](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49778143923) terminou com sucesso. A rotina reportou seis brackets refinados com janela ampliada; nenhum foi rejeitado por deslocamento da classificação ao ampliar a janela. Os valores abaixo são brackets operacionais de bisseção, não fronteiras matemáticas exatas:

| \(\gamma\) | Ordem | Último estável | Primeiro instável | Largura |
|---:|---:|---:|---:|---:|
| 0.01 | 3 | 0.4974121094 | 0.4974243164 | 1.221×10⁻⁵ |
| 0.01 | 4 | 0.6393310547 | 0.6393432617 | 1.221×10⁻⁵ |
| 0.02 | 3 | 0.6239379883 | 0.6239501953 | 1.221×10⁻⁵ |
| 0.02 | 4 | 0.7553955078 | 0.7554077148 | 1.221×10⁻⁵ |
| 0.03 | 3 | 0.7120727539 | 0.7120849609 | 1.221×10⁻⁵ |
| 0.04 | 3 | 0.7821777344 | 0.7821899414 | 1.221×10⁻⁵ |

### Auditoria de resolução

Em quatro casos, os extremos mantiveram suas classes operacionais nas duas resoluções. Em dois casos, a própria saída registrou cautela por mudança de classificação entre resoluções:

- \(\gamma=0.01\), ordem 3: em (3201,1024), \(\mu_{est}=2.2570\times10^{-7}\) e \(\mu_{inst}=9.7342\times10^{-7}\); em (6401,2048), \(\mu_{est}=2.6155\times10^{-7}\) e \(\mu_{inst}=1.0093\times10^{-6}\). O extremo instável cruza o critério \(10^{-6}\) apenas na resolução maior.
- \(\gamma=0.03\), ordem 3: em (3201,1024), \(\mu_{est}=-5.9378\times10^{-7}\) e \(\mu_{inst}=9.7325\times10^{-7}\); em (6401,2048), \(\mu_{est}=-4.2165\times10^{-7}\) e \(\mu_{inst}=1.1497\times10^{-6}\). Novamente, o extremo instável cruza o critério apenas na resolução maior.

Os quatro casos restantes preservaram a classificação nos extremos. Os erros do determinante transformado ficaram entre aproximadamente \(1.5\times10^{-14}\) e \(2.5\times10^{-14}\), muito abaixo do limite de controle. Isso verifica a propriedade simplética numérica do propagador, mas não elimina a sensibilidade da classificação perto do limiar.

### Status científico

- **Confirmado numericamente:** os seis brackets persistem ao ampliar as janelas de frequência, segundo a rotina e o critério operacional usados.
- **Ainda não estabilizado:** a classificação dos extremos para ordem 3 em \(\gamma=0.01\) e \(0.03\), pois depende da resolução perto de \(\mu_q=10^{-6}\).
- **Não demonstrado:** monotonicidade global em amplitude, fronteiras contínuas exatas ou qualquer ressonância no modelo cosmológico do Espaço Nano-Oscilante.

A CI aprovada confirma que os testes implementados passaram; não transforma os brackets em resultados analíticos nem valida uma origem física para a modulação prescrita.
