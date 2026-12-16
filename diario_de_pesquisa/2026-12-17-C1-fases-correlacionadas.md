# Diário — correlação de fases no tensor de tensão escalar

**Data:** 17/12/2026  
**Trilha:** investigação C1, extensão do modelo escalar local.

## Pergunta

A distribuição isotrópica dos vetores de onda basta para recuperar a redução \(N_{ef}^{-1/2}\) quando as fases são correlacionadas?

## Construção

Adotamos \(\psi_a=\chi+\delta_a\), com \(\chi\) uniforme e \(\delta_a\) gaussianos independentes de variância \(\sigma^2\). As fases marginais são uniformes, mas os pares têm covariância:
\[
C_{aa}=1/2,\qquad C_{ab}=\tfrac12e^{-\sigma^2}\quad(a\ne b).
\]
Para \(b_{ai}=A_ak_an_{ai}\), o tensor médio é \(G=B^TCB\). A expressão separa uma contribuição incoerente e uma contribuição coerente de interferência.

## Experimento

O verificador usa 24 direções fixas, pesos \(0.82^a\), cinco valores de \(\sigma\) e 65536 amostras por cenário. A comparação numérica é feita diretamente entre o tensor de gradientes amostrado e a matriz analítica.

## Cuidados de interpretação

- Direções isotrópicas não implicam fases independentes.
- O limite de coerência completa produz tensor de gradientes médio de posto um, com razão de anisotropia \(\sqrt{2/3}\), salvo cancelamento exato do vetor coerente.
- Uma média temporal em campo com frequências distintas pode suprimir interferências; frequências degeneradas/ressonantes exigem análise separada.
- A construção é um ensemble estatístico de fases em patch local, não uma solução FLRW.

## Estado

**DERIVADO:** covariância de fase e tensor médio para a família construída.  
**EM TESTE:** convergência numérica para os cinco níveis de coerência.  
**EM ABERTO:** mecanismo dinâmico que selecionaria a distribuição de fases do modelo físico.
