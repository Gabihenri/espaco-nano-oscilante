# Diário — filtro gaussiano e fluxo de calor espacial

**Data:** 17/12/2026  
**Etapa:** 183  
**Frente:** origem matemática do corte espectral.

## Pergunta

O fator \(f_k=\exp[-(k/k_c)^2]\) pode ser interpretado como uma operação geométrica conhecida, e isso ajuda a identificar a origem física de \(k_c\)?

## Resultado matemático

Como o Laplaciano tem símbolo de Fourier \(-k^2\), o semigrupo \(e^{s\nabla^2}\) tem multiplicador \(e^{-sk^2}\). Portanto, o filtro usado equivale exatamente a fluxo de calor com parâmetro \(s=1/k_c^2\).

Em três dimensões, o núcleo é gaussiano:
\[
K_s(r)=(4\pi s)^{-3/2}e^{-r^2/(4s)}.
\]
Seu raio e-fold é \(2/k_c\), enquanto o raio RMS é \(\sqrt6/k_c\). Se o código aplica \(f_k^2\) a uma potência, o parâmetro efetivo dobra para \(2/k_c^2\).

Em FLRW, o Laplaciano físico é \(D^2=a^{-2}\nabla_{com}^2\); a suavização física correspondente tem parâmetro \(s_{phys}=a^2/k_c^2\) e raio e-fold \(2a/k_c\).

## Interpretação

A identidade dá uma leitura precisa do filtro como suavização espacial. Não dá, porém, uma dinâmica para o corte. Um parâmetro final de fluxo escolhido externamente continua sendo um parâmetro livre. Para fixá-lo fisicamente seria necessário derivá-lo de um campo dinâmico, de uma ação efetiva não local ou da integração controlada de graus de liberdade.

A versão com Laplaciano espacial também seleciona uma foliação; uma teoria relativística precisaria justificar essa escolha ou construir operador covariante estável.

## Classificação

**Demonstrado:** equivalência espectral com o semigrupo de calor e relações de largura do núcleo.  
**Condicional:** escala física em FLRW e interpretação da largura usada pelo código.  
**Em aberto:** mecanismo dinâmico, covariância, estabilidade e acoplamento geométrico.  
**Não demonstrado:** oscilação métrica nanométrica.

## Próxima ação

Inspecionar o código do benchmark para determinar exatamente se o filtro multiplica amplitude, integrando ou potência. Só depois transportar a interpretação para a hipótese geométrica.
