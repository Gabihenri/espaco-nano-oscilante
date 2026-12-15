# Etapa 108 — perturbação independente de p=c1+c2

## 1. Pergunta

A supressão cúbica da etapa 106 foi demonstrada na família
\[
c_L=1/\sqrt3,\qquad c_2=-c_1,\qquad g=g_*(b).
\]
Nesta etapa introduzimos uma quebra independente
\[
p=c_1+c_2
\]
e calculamos diretamente os primeiros coeficientes da amplitude completa, em vez de inferi-los a partir do coeficiente do polo.

## 2. Corte e método

Fixamos exatamente
\[
b=c_T=\frac45,\quad c_L=\frac1{\sqrt3},\quad
q=\Lambda_{\rm EFT}=Z=1,
\]
\[
g=g_*\left(\frac45\right),\quad
c_1=g,\quad c_2=-g+p.
\]
Assim, \(c_1\) permanece no valor ajustado e \(p\) mede diretamente a quebra da condição \(c_1+c_2=0\).

A amplitude foi reconstruída com o gerador de vértices da etapa 54: contato quártico, três canais de troca, modos internos longitudinais e transversais, seguida da projeção na polarização transversal física. A expansão simbólica exata é
\[
\mathcal M_t(s;p)=M_0(p)+M_1(p)s+M_2(p)s^2+M_3(p)s^3+O(s^4).
\]

## 3. Resultado exato

O cálculo simbólico fornece
\[
\boxed{M_0(p)=0,\qquad M_2(p)=0}
\]
identicamente neste corte. Já o termo linear é
\[
\boxed{M_1(p)=A p^2+B p,}
\]
com coeficientes algébricos exatos impressos pelo verificador. Numericamente,
\[
A\simeq 3019.5349680795352,\qquad
B\simeq -19.914838458357664.
\]
Portanto, o zero ajustado \(p=0\) é simples:
\[
M_1'(0)=B\ne0.
\]
Existe também um segundo zero isolado neste corte,
\[
p=-B/A\simeq 0.00659533294659070,
\]
mas ele apenas cancela o coeficiente linear. Não demonstra fatoração cúbica sem verificar os coeficientes seguintes e a função completa.

Como contraprova exata à robustez em uma vizinhança aberta, escolhemos
\[
p=\frac1{1000}.
\]
O verificador calcula exatamente \(M_1(1/1000)\ne0\), com valor aproximado
\[
M_1(1/1000)\simeq -0.0168953034902781.
\]
Logo, neste ponto perturbado, a amplitude começa linearmente em \(s\), e não em \(s^3\).

No ponto ajustado \(p=0\), o termo cúbico é
\[
M_3(0)\simeq5.30245932544630,
\]
em concordância com o coeficiente da etapa 105 para \(b=4/5\).

## 4. Interpretação

Este cálculo distingue três fatos:

1. A supressão cúbica não é robusta a perturbações genéricas em \(p\): há um detuning racional explícito que restaura o termo linear.
2. Neste corte, \(M_0=M_2=0\) persistem por toda a variação de \(p\) considerada. Isso é uma propriedade da cinemática/projeção deste canal e não significa que o ajuste dinâmico foi preservado.
3. O segundo zero de \(M_1\) é um cancelamento adicional de um único coeficiente. Para afirmar supressão cúbica nesse ponto seria necessário calcular todos os termos relevantes e demonstrar a fatoração da amplitude completa.

O resultado é um teste exato em um corte de parâmetros, não uma classificação global da superfície \(M_0=M_1=M_2=0\).

## 5. Conclusão e limites

**Demonstrado:** na fatia \(b=4/5\), com \(c_1\) fixo no valor ajustado e \(c_2=-c_1+p\), a amplitude completa tem \(M_0=M_2=0\), enquanto \(M_1\) é um polinômio quadrático em \(p\) com derivada não nula em \(p=0\). O ponto \(p=1/1000\) é uma contraprova exata à estabilidade da supressão cúbica sob perturbação arbitrária.

**Em aberto:** classificação de zeros simultâneos de \(M_0,M_1,M_2\) em todo o espaço de parâmetros; comportamento em ângulos finitos; perturbações simultâneas em \(c_L\), \(g\), \(q\), \(\ell\), \(Z\); outros canais e correções quânticas.

O resultado permanece restrito à amplitude de árvore, ao canal transversal e à fatia especificada. Não demonstra unitariedade, estabilidade gravitacional completa, validade da EFT até o cutoff ou existência física de oscilações nanométricas.
