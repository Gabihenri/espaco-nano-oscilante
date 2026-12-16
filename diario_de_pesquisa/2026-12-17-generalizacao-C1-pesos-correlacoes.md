# Diário — generalização C1 com pesos e correlações

**Data:** 17/12/2026  
**Trilha:** investigação física derivada; independente das Etapas 308, 178 e 179.

## Pergunta

O número bruto de modos é suficiente para prever a anisotropia residual quando as contribuições têm pesos diferentes ou direções correlacionadas?

## Resultado analítico

Para \(p_a=w_a/\sum_b w_b\), \(Q=\sum_a p_a(n_an_a^T-I/3)\):
\[
\mathbb E\|Q\|_F^2=\frac23\sum_a p_a^2+
2\sum_{a<b}p_ap_b\left(\mathbb E[(n_a\cdot n_b)^2]-\frac13\right).
\]
No caso independente, o termo cruzado desaparece e surge o número efetivo \(N_{ef}=1/\sum p_a^2\), com RMS \(\sqrt{2/(3N_{ef})}\).

## Plano computacional

O verificador compara (i) um ensemble independente com pesos geométricos e (ii) 32 contribuições em pares de direções idênticas, equivalentes a 16 direções independentes. A semente e as tolerâncias são fixas no script. A CI deverá validar a reprodução numérica.

## Estado epistemológico

- **DEMONSTRADO:** identidade de segundo momento para o tensor direcional ponderado sob as hipóteses explícitas.
- **CONJECTURA:** o tensor de tensão do sistema físico pode admitir redução útil a contribuições quadrupolares ponderadas.
- **EM ABERTO:** calcular pesos e correlações a partir de modos escalares dinâmicos e testar se a fórmula continua suficiente após acoplamento gravitacional.

## Próximo passo

Derivar \(T_{\mu\nu}\) dos modos escalares com amplitudes e fases explícitas, antes de interpretar \(w_a\) como energia física. Não identificar pesos direcionais arbitrários com energia sem essa derivação.
