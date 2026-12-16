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


## Auditoria da CI — 16/12/2026

Workflow [49772132129](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49772132129), job `153333308236`: **completed / success**.

Saída efetiva:
- Ensemble independente ponderado: (N=32), (N_{ef}=6.142522926), RMS (0.330026480), previsão (0.329443526), erro relativo (0.176951\%).
- Ensemble correlacionado em pares idênticos: 32 contribuições, 16 direções independentes efetivas, RMS (0.205809223), previsão (0.204124145), erro relativo (0.825516\%).
- Referência ingênua que contaria 32 direções independentes: RMS (0.144337567).

**Conclusão do teste:** os dois casos reproduzem a fórmula analítica dentro da tolerância de 3%. O espectro de pesos reduz o número efetivo de modos para cerca de 6,14, e o pareamento correlacionado dobra a variância prevista relativamente ao caso de 32 direções independentes.

**Alcance:** CI valida a implementação do proxy e as identidades estatísticas. Não valida a redução do tensor de tensão físico a esse proxy, nem a conjectura cosmológica C1.
