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


## Auditoria da CI — execução 49772790662

Job `153335553867`: **completed / success**. O verificador terminou sem falhas. Saída observada:
- \(\sigma=2\), \(\rho=0.018315639\): anisotropia média 0.131219514; erro tensorial Monte Carlo 0.646673%.
- \(\sigma=1\), \(\rho=0.367879441\): anisotropia média 0.131855375; erro 0.602843%.
- \(\sigma=0.5\), \(\rho=0.778800783\): anisotropia média 0.241663580; erro 0.543022%.
- \(\sigma=0.1\), \(\rho=0.990049834\): anisotropia média 0.746454142; erro 0.487717%.
- \(\sigma=0\), \(\rho=1\): anisotropia média 0.816496581; erro 0.557605%.

**Leitura:** para a configuração fixa sorteada, a coerência forte conduz ao limite de posto um. A resposta não é monotônica em todos os níveis intermediários: a interferência vetorial pode reforçar ou parcialmente cancelar a anisotropia da contribuição incoerente. Portanto, não se deve inferir uma lei universal monotônica apenas do parâmetro \(\rho\).

**Conclusão CI:** a amostragem reproduziu \(B^TCB\) em todos os cinco cenários, com erros inferiores a 0.65%. Isso valida a implementação da covariância proposta, não a existência física dessa distribuição de fases no sistema cosmológico.
