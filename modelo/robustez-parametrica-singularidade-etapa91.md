# Etapa 91 — robustez paramétrica do coeficiente singular

## Objetivo

A etapa 90 mostrou que a amplitude transversal física completa diverge como (C/s) no benchmark. Nesta etapa derivamos o coeficiente da contribuição longitudinal em parâmetros gerais e testamos se ele pode se anular na janela local de aceleração e velocidades subluminais anteriormente obtida.

Mantemos a cinemática (r=2c_L/(c_T+c_L)), com (c_T>c_L>0), e a normalização canônica do gerador de vértices da etapa 54.

## Fatorização geral

Os limites dos vértices cúbicos são
\[
\lim_{c\to1^-}\frac{V_L}{s}
=-\frac{16i c_Lc_Tq\,[2c_1(c_L^2+1)+c_2(3-c_L^2)]}
{\Lambda_{\rm EFT}^4 Z^{3/2}(c_L+c_T)^2},
\]
\[
\lim_{c\to1^-}V_R
=-\frac{48i c_Lq(c_1+c_2)(c_L^2-1)(c_L-c_T)}
{\Lambda_{\rm EFT}^4 Z^{3/2}(c_L+c_T)^2},
\]
e
\[
\lim_{c\to1^-}\frac{D_{L,t}}{1-c}
=-\frac{4c_L^3}{c_L+c_T}.
\]
Aqui (Lambda_{\rm EFT}^4) é a escala que aparece no denominador da ação, de modo que o produto dos dois vértices traz ((Lambda_{\rm EFT}^4)^2=Lambda_{\rm EFT}^8).

A contribuição longitudinal satisfaz (mathcal M_{t,L}\sim C_{\rm gen}/s), com
\[
\boxed{
C_{\rm gen}=
-\frac{384c_Tq^2(c_1+c_2)(c_L^2-1)(c_L-c_T)
[2c_1(c_L^2+1)+c_2(3-c_L^2)]}
{\Lambda_{\rm EFT}^{8}Z^3c_L(c_L+c_T)^3}.
}
\]
O verificador deriva os três limites diretamente de `vertex3` e verifica a fatorização, em vez de inserir o coeficiente final como dado.

## Regressão ao benchmark

Para
\[
c_T^2=43/45,\quad c_L^2=13/15,\quad
c_1=1/2,\quad c_2=1,\quad
\Lambda_{\rm EFT}^4=100,\quad Z=9/10,\quad q=1,
\]
a expressão reproduz exatamente
\[
C_{\rm gen}=\frac{56416}{135}
-\frac{53728\sqrt{1677}}{5265}
\approx-2.9648149212\times10^{-4}.
\]
Isso coincide com o coeficiente da amplitude transversal física completa na etapa 90.

## Certificado de sinal na janela local

Introduzimos
\[
x=\frac{c_1b}{\Lambda_{\rm EFT}^4},\qquad
y=\frac{c_2b}{\Lambda_{\rm EFT}^4},\qquad
f=-\frac12+6x+2y.
\]
A janela local previamente encontrada é
\[
y\ge0,\quad -\frac y3<x<\frac1{20}-\frac{3y}{5},
\quad 0\le y<\frac3{16}.
\]
Nela,
\[
c_L^2=\frac{20x+12y-1}{12x+4y-1},\qquad
c_T^2=\frac{12x+8y-1}{12x+4y-1}.
\]
As desigualdades implicam (c_L^2>0), (c_T^2>0), (c_L^2<1) e (c_T^2-c_L^2>0). Portanto (0<c_L<c_T).

Para o fator potencialmente anulável que resta, temos
\[
\beta[2c_1(c_L^2+1)+c_2(3-c_L^2)]
=\frac{2N(x,y)}{12x+4y-1},
\qquad \beta=\frac b{\Lambda_{\rm EFT}^4}>0,
\]
onde
\[
N(x,y)=32x^2+(24y-2)x-y.
\]
O denominador é negativo em toda a janela. Como (N) é convexa em (x), seu máximo no intervalo fechado correspondente ocorre em um dos extremos. Nesses extremos:
\[
N\left(-\frac y3,y\right)
=-\frac{y(40y+3)}9\le0,
\]
\[
N\left(\frac1{20}-\frac{3y}{5},y\right)
=-\frac{(8y+1)(18y+1)}{50}<0.
\]
No interior admissível, (N<0), logo o fator entre colchetes é estritamente positivo. Além disso (c_1+c_2=(x+y)/\beta>0), e os fatores (c_L^2-1) e (c_L-c_T) são ambos negativos.

Assim, para (q\ne0), (Z>0) e escala EFT finita positiva, nenhum fator de (C_{\rm gen}) se anula nessa janela. O sinal é negativo e o coeficiente é não nulo.

## Escopo e cautela

**Demonstrado:** a contribuição longitudinal fatorizada tem coeficiente não nulo em toda a janela local especificada, sob as hipóteses acima. O benchmark é reproduzido exatamente.

**Limite importante:** a janela é a condição local de aceleração e subluminalidade do setor desacoplado anteriormente derivada; ela não assegura estabilidade escalar gravitacional completa. As etapas ADM anteriores já encontraram instabilidades de gradiente em benchmarks. Portanto, este resultado não estabelece uma região de teorias plenamente viáveis.

A identificação de (C_{\rm gen}) com o coeficiente da amplitude transversal completa é rigorosa no benchmark da etapa 90. Para generalizar a afirmação sobre a amplitude completa a toda a janela, é necessário verificar sistematicamente que os demais denominadores internos permanecem afastados da camada de massa e que não há outra contribuição da mesma ordem. O verificador desta etapa concentra-se na fatorização longitudinal e no certificado algébrico de sinal.

## Verificação reproduzível

Arquivo: `verificadores/verificar_coeficiente_generico_etapa91.py`.

O script usa o gerador da etapa 54, calcula os limites dos vértices, verifica a fórmula geral, reproduz o benchmark e certifica as desigualdades polinomiais na janela local.

## Classificação

- **Demonstrado:** fórmula paramétrica para o coeficiente da contribuição longitudinal.
- **Demonstrado:** ausência de zeros desse coeficiente na janela local especificada.
- **Demonstrado:** regressão exata ao benchmark da etapa 90.
- **Não demonstrado:** estabilidade gravitacional completa ou ausência de cancelamentos em toda a amplitude completa fora do benchmark.
- **Questão aberta:** extensão da análise para a região completa de parâmetros e para a amplitude renormalizada.
