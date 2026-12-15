# Etapa 134 — varredura contínua exploratória e escala na fronteira

## 1. Estado inicial

HEAD inicial confirmado em \`main\`: \`97959748e737037db7083ab82fd335d1dcaa0386\`.
Foram relidos o relatório e o verificador da Etapa 133. A derivada implícita e a implementação pela curva tangente permanecem como base; não foram refeitas as derivações anteriores.

## 2. Varredura refinada

Foi avaliado \(N_L'(0)(t)\) em 1001 pontos uniformemente espaçados no intervalo \([-2,-1.001]\), usando o avaliador de alta precisão da Etapa 133. Todos os valores foram negativos.

Na malha, o menor valor foi aproximadamente
\[
N_L'(-1.51049)\simeq -0.6637252068,
\]
e o maior (mais próximo de zero) ocorreu no extremo amostrado:
\[
N_L'(-1.001)\simeq -1.2966370549\times10^{-5}.
\]

A varredura é evidência numérica, não uma prova de sinal em todo o intervalo. Uma malha finita não exclui zeros entre nós.

## 3. Comportamento perto de \(t=-1\)

Avaliamos a razão
\[
\frac{N_L'(-1-\varepsilon)}{\varepsilon^2}
\]
para escalas decrescentes de \(\varepsilon\). Os resultados convergem numericamente para um valor próximo de \(-13.00344\):

| \(\varepsilon\) | \(N_L'(-1-\varepsilon)\) | \(N_L'/\varepsilon^2\) |
|---:|---:|---:|
| \(10^{-2}\) | \(-1.2637225209\,10^{-3}\) | \(-12.6372252092\) |
| \(10^{-3}\) | \(-1.2966370549\,10^{-5}\) | \(-12.96637054899\) |
| \(10^{-4}\) | \(-1.2999729542\,10^{-7}\) | \(-12.99972954170\) |
| \(10^{-5}\) | \(-1.3003069926\,10^{-9}\) | \(-13.00306992597\) |
| \(10^{-6}\) | \(-1.3003404009\,10^{-11}\) | \(-13.00340400929\) |

Isso sugere um zero de ordem dois na fronteira \(t=-1\), mas a constante-limite e a ordem ainda não foram demonstradas por expansão simbólica ou aritmética intervalar.

## 4. Classificação

- **Verificação numérica:** sinal negativo nos 1001 pontos da malha.
- **Evidência assintótica:** \(N_L'(-1-\varepsilon)\) parece escalar como \(-13.00344\varepsilon^2\).
- **Não demonstrado:** ausência de zeros interiores, ordem exata do zero na fronteira e valor exato do coeficiente assintótico.
- **Escopo:** canal longitudinal apenas. Não há conclusão sobre a amplitude total.

## 5. Próximo passo

Derivar uma expansão assintótica em \(\varepsilon=-(t+1)\) diretamente das expressões de \(S_0(t)\), \(S'_0(t)\) e dos vértices. O alvo é provar a ordem de anulação e identificar o coeficiente principal; em paralelo, a prova de sinal no interior deve usar intervalos certificados, não uma malha.
