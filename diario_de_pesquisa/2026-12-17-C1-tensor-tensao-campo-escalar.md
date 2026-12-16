# Diário — C1 derivada do tensor de tensão escalar

**Data:** 17/12/2026  
**Trilha:** investigação física C1; separada das Etapas 308, 178 e 179.

## Objetivo

Derivar o proxy ponderado diretamente do tensor de tensão de um campo escalar canônico real, deixando explícita a operação de média que elimina os termos de interferência.

## Derivação

Para assinatura \((-+++ )\), a parte espacial sem traço do tensor canônico é
\[
\Pi_{ij}=(\partial_i\phi\partial_j\phi)^{TF}.
\]
Com \(\phi=\sum_a A_a\cos(\mathbf k_a\cdot\mathbf x-\omega_at+\theta_a)\), fases independentes e uniformes dão
\[
\langle\partial_i\phi\partial_j\phi\rangle_\theta
=\frac12\sum_a A_a^2k_a^2n_{ai}n_{aj}.
\]
Logo, os pesos do proxy têm interpretação definida neste limite: \(w_a=A_a^2k_a^2\).

## Distinção conceitual central

Em cada ponto, \(\partial_i\phi\partial_j\phi\) é um produto externo de posto um. Para gradiente não nulo, a razão entre a norma de Frobenius da parte sem traço e o traço é exatamente \(\sqrt{2/3}\), independentemente de N. Portanto, isotropização não é local ponto a ponto. Ela pode surgir após média de fase e ensemble direcional; uma configuração finita ainda pode manter tensão média anisotrópica.

## Verificador

`verificadores/C1_tensao_campo_escalar.py`:
- 32 modos com pesos \(0.72^a\);
- 4000 ensembles direcionais;
- média de fase Monte Carlo com 32768 amostras em uma configuração fixa;
- comparação com a expressão analítica e controle da anisotropia local de posto um.

## Estado epistemológico antes da CI

- **DERIVADO:** redução da média de fase ao tensor direcional ponderado sob fases independentes uniformes.
- **EM TESTE:** reprodução numérica do segundo momento e convergência da média de fase finita.
- **EM ABERTO:** justificativa física das hipóteses de fase e isotropia, média apropriada em FLRW e resposta métrica.

A análise permanece em patch local/Minkowski (ou WKB). Não é uma solução cosmológica acoplada.


## Auditoria CI — 16/12/2026

Workflow [49772496334](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49772496334), job `153334549854`: **completed / success**. O passo de execução do verificador terminou com sucesso.

Saída efetiva:
- Ensemble do tensor de tensão médio em fase: (N=32), (N_{ef}=6.142522926), RMS (0.328664507), previsão (0.329443526), erro relativo (0.236465\%).
- Média de fase finita: 32768 amostras, erro relativo de Frobenius entre tensor amostrado e tensor analítico (0.434601\%).
- Anisotropia da configuração fixa após média de fase: (0.328503950).
- Anisotropia local de posto um: (0.816496581=\sqrt{2/3}).

**Conclusão:** a CI reproduziu a redução da tensão média ao tensor direcional ponderado e confirmou numericamente que a média de fase finita converge para a expressão analítica neste caso. A configuração fixa permaneceu anisotrópica após média de fase, enquanto a anisotropia local manteve o valor universal de posto um.

**Alcance:** homologação restrita ao campo escalar canônico em patch local, à média de fases independentes e ao ensemble isotrópico especificado. Não demonstra fases independentes no sistema físico, FLRW autoconsistente ou backreaction.
