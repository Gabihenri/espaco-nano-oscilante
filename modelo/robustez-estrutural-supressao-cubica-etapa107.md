# Etapa 107 — robustez estrutural: transversalidade do ajuste

## 1. Pergunta e escopo

A etapa 106 demonstrou, na família ajustada,
\[
c_L=\frac1{\sqrt3},\qquad c_2=-c_1,\qquad
g=g_*(b),\qquad \frac1{\sqrt3}<b<1,
\]
a identidade da amplitude transversal de árvore
\[
\mathcal M_t(s;b)=s^3\sqrt{1-s^2}\,R(s^2,b).
\]
Nesta etapa investigamos se essa supressão é robusta a perturbações. O primeiro corte analisado é o detuning uniparamétrico já isolado na etapa 101: mantém-se \(c_L=1/\sqrt3\), \(c_2=-c_1\), \(b\) fixo, e varia-se \(g\).

Não se deve confundir o coeficiente do polo frontal \(1/s\) com os coeficientes regulares \(M_0,M_1,M_2\) da amplitude. O cálculo abaixo diz respeito ao coeficiente linear reduzido em \(s\) identificado na etapa 101, não substitui uma expansão genérica da amplitude completa.

## 2. Coeficiente linear reduzido

Defina
\[
H(b)=36\sqrt3b^2+96b-12\sqrt3,\qquad
D_0(b)=(3b-\sqrt3)^2(3b+\sqrt3)^3,
\]
e
\[
g_*(b)=\frac{\sqrt3(3b^2-1)^2}{H(b)}.
\]
O coeficiente reduzido é
\[
\boxed{
C_1^{\rm red}(b,g)=
\frac{96gH(b)}{D_0(b)}\,[g_*(b)-g].
}
\]

Para demonstrar a positividade de \(H\), escrevemos \(b=t+1/\sqrt3\), com \(t>0\):
\[
H(t+1/\sqrt3)=36\sqrt3t^2+168t+32\sqrt3>0.
\]
No ramo aberto, também \(D_0(b)>0\), \(g_*(b)>0\). Portanto, para \(g>0\),
\[
C_1^{\rm red}=0\quad\Longleftrightarrow\quad g=g_*(b).
\]
O ajuste é uma condição efetiva, não uma identidade válida em uma região aberta dos parâmetros.

## 3. O zero é transversal

Introduzindo o detuning \(\delta=g-g_*(b)\), a expressão é exatamente
\[
\boxed{
C_1^{\rm red}(b,g_*+\delta)
=-\frac{96\sqrt3(3b^2-1)^2}{D_0(b)}\,\delta
-\frac{96H(b)}{D_0(b)}\,\delta^2.
}
\]
Em particular,
\[
\left.\frac{\partial C_1^{\rm red}}{\partial g}\right|_{g=g_*}
=-\frac{96\sqrt3(3b^2-1)^2}{D_0(b)}\ne0.
\]
Assim, no corte estudado, qualquer detuning não nulo suficientemente pequeno restaura o termo linear reduzido. A resposta é de primeira ordem em \(\delta\), não apenas quadrática.

## 4. O que preserva a supressão

Uma variação de \(b\) **não** destrói a identidade se os demais parâmetros forem retunados simultaneamente para permanecer na família
\[
c_L=1/\sqrt3,\quad c_2=-c_1,\quad g=g_*(b).
\]
A etapa 106 já demonstrou a fatoração para todo \(b\) no intervalo, e não apenas em pontos isolados. Logo, essa direção tangente à família ajustada preserva a supressão cúbica.

Em contraste, variar \(b\) mantendo \(g\) fixo geralmente produz \(g\ne g_*(b)\) e, portanto, restaura o termo linear reduzido. O cancelamento exige acompanhar a curva de ajuste.

## 5. Classificação e limites

**Demonstrado nesta etapa:** no corte uniparamétrico de detuning da etapa 101, o coeficiente linear reduzido tem zero simples em \(g=g_*(b)\); a família ajustada em \(b\) preserva a identidade da etapa 106.

**Ainda não demonstrado:** o jato completo
\[
\mathcal M_t(s)=M_0+M_1s+M_2s^2+M_3s^3+\cdots
\]
para perturbações independentes em \(c_L\), \(p=c_1+c_2\), \(g\), \(q\), \(\ell\) e \(Z\). Em particular, o cancelamento de um polo ou de um coeficiente reduzido não permite concluir, por si só, que \(M_0=M_1=M_2=0\). A codimensão da fatoração cúbica no espaço completo de parâmetros permanece em aberto.

O verificador desta etapa audita exatamente as identidades algébricas acima. Não afirma reconstruir a amplitude completa fora do corte uniparamétrico.

## 6. Escopo físico

O resultado permanece restrito a uma amplitude de árvore, em um canal e numa família específica de EFT. Não estabelece comportamento em loops, unitariedade, estabilidade gravitacional completa, validade até o cutoff ou existência de um mecanismo nano-oscilatório físico.
