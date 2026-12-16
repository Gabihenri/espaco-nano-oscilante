# Diário — mapa de estabilidade de Floquet

**Data:** 17/12/2026  
**Trilha:** C1 — competição entre modulação e amortecimento.

## Pergunta

Como a região de crescimento líquido positivo se organiza no plano de amplitude \(\epsilon\) e amortecimento \(\gamma\)?

## Protocolo

Para cada par da grade, maximizar o expoente físico \(\mu_q=\mu_y-\gamma\) em 41 frequências próximas à ressonância primária. A grade cobre \(\epsilon\in[0,0.32]\) e \(\gamma\in[0,0.06]\), com passos 0.01. Classificação operacional usa tolerância \(10^{-4}\). A monodromia transformada é auditada pelo determinante unitário.

## Critérios

- primeiro ponto instável não deve diminuir quando o amortecimento aumenta;
- comparação com \(\epsilon_c\approx4\gamma\omega_0\);
- determinante dentro da tolerância;
- frequência examinada em janela explícita e documentada.

## Limites

A malha de amplitude e a janela de frequência são finitas. O mapa não representa uma fronteira contínua exata. O modelo continua sendo um oscilador de Mathieu amortecido com modulação externa prescrita; não é ainda uma equação efetiva derivada do Espaço Nano-Oscilante.

**Estado:** aguardando execução e auditoria da CI.


## Auditoria da CI — execução 49774449964

Job `153341256980`: **completed / success**.

| \(\gamma\) | Primeiro \(\epsilon\) instável na grade | Amostras de amplitude instáveis | \(\max\mu_q\) |
|---:|---:|---:|---:|
| 0.000 | 0.010 | 32 | 0.07975972 |
| 0.010 | 0.050 | 28 | 0.06976366 |
| 0.020 | 0.090 | 24 | 0.05977549 |
| 0.030 | 0.130 | 20 | 0.04979521 |
| 0.040 | 0.170 | 16 | 0.03982284 |
| 0.050 | 0.210 | 12 | 0.02985842 |
| 0.060 | 0.250 | 8 | 0.01990196 |

A primeira amplitude instável cresce em passos de 0.04 para cada incremento de 0.01 no amortecimento, compatível com a estimativa \(\epsilon_c\approx4\gamma\) dentro da resolução da grade. Para \(\gamma=0\), a primeira amplitude testada (0.01) já é instável; a malha não resolve o limiar abaixo desse valor.

O erro máximo do determinante da monodromia transformada foi \(3.064\times10^{-14}\). Todos os testes passaram.

**Interpretação:** o mapa numérico apresenta uma fronteira crescente no plano \((\epsilon,\gamma)\): maior amortecimento desloca a instabilidade para amplitudes maiores. Os valores de \(\max\mu_q\) listados são máximos sobre a janela de 41 frequências especificada, não máximos globais em toda a reta de \(\Omega\).

**Limite:** a grade não resolve a fronteira contínua; a janela de frequência e o passo temporal são finitos. O resultado pertence ao oscilador amortecido de coeficientes prescritos, não ao modelo cosmológico.
