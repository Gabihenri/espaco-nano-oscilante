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
