# Redução escalar por modo: restrições de lapse e shift no pullback plano

**Etapa 39 — eliminação das variáveis auxiliares para \(k\ne0\).**

## 1. Escopo e convenções

Partimos exclusivamente da parametrização por pullback plano das etapas 36–38:
\[
h_{ij}=a^2J^a{}_iJ^a{}_j,\quad
J^a{}_i=\delta^a_i+\partial_i\partial^aE,
\quad N=1+\alpha,\quad N_i=\partial_i\beta.
\]
Consideramos um modo escalar longitudinal com vetor de onda alinhado ao eixo \(x\), \(k\ne0\). A isotropia do fundo permite escolher esse eixo sem perda de generalidade para um modo individual.

Para abreviar, definimos as amplitudes de Hessiana
\[
u=-k^2E_k,\qquad v=\dot u,\qquad
w=-\frac{k^2}{a^2}\beta_k.
\]
Assim, no subespaço do modo,
\[
E_{ij}\sim\operatorname{diag}(u,0,0),\quad
\dot E_{ij}\sim\operatorname{diag}(v,0,0),\quad
a^{-2}\partial_i\partial_j\beta\sim\operatorname{diag}(w,0,0).
\]
A normalização global de Fourier (volume ou delta de Dirac) fica implícita.

## 2. Redução dos termos geométricos

Para o modo longitudinal, as matrizes são alinhadas e comutam. A conexão não pode ser omitida: sua contribuição quadrática satisfaz, após integração espacial no par \(k,-k\),
\[
a^{-2}C_{xx}=-uw.
\]
Consequentemente,
\[
\operatorname{Tr}X_1=v-w-3H\alpha,
\]
\[
\operatorname{Tr}X_2=uw-\alpha(v-w)+3H\alpha^2.
\]
Além disso,
\[
m_2=\alpha u.
\]
Inserindo essas relações na expansão ADM da etapa 38, a parte gravitacional, incluindo o termo cosmológico, reduz-se a
\[
\mathcal L_{g,k}^{(2)}
=\frac{M_{\rm Pl}^2}{2}\left[
-6H^2\alpha^2+6H^2\alpha u
+4H\alpha(v-w)-4Huv-2\Lambda\alpha u
\right].
\]

## 3. Inclusão do setor material e uso do fundo

Defina
\[
C_E=-\frac12F_0+bf+
\frac{4(c_1+c_2)b^2}{\Lambda_{\rm EFT}^4},
\]
com
\[
b=\frac{q^2}{a^2},\quad
F_0=-\frac32b+
\frac{(9c_1+3c_2)b^2}{\Lambda_{\rm EFT}^4},
\quad
f=-\frac12+
\frac{(6c_1+2c_2)b}{\Lambda_{\rm EFT}^4}.
\]
O termo material de gradiente do shift é
\[
-\frac{fb}{a^2}(\partial_i\beta)^2
\longrightarrow
-\frac{fb\,a^2}{k^2}w^2.
\]
Usando a equação de Friedmann do fundo,
\[
3M_{\rm Pl}^2H^2=M_{\rm Pl}^2\Lambda-F_0,
\]
os termos \(\alpha u\) independentes de \(f\) cancelam. A lagrangiana quadrática por modo fica
\[
\boxed{
\begin{aligned}
\mathcal L_k^{(2)}={}&
-3M_{\rm Pl}^2H^2\alpha^2
-2bf\,\alpha u
+2M_{\rm Pl}^2H\alpha(v-w)\\
&-2M_{\rm Pl}^2Huv
+C_Eu^2-\frac{fb\,a^2}{k^2}w^2.
\end{aligned}}
\]
A expressão é por modo, com a convenção de normalização indicada na seção 1.

## 4. Restrições variacionais

Para \(H\ne0\), \(b\ne0\), \(f\ne0\), e
\[
\Delta_k=M_{\rm Pl}^2k^2-3a^2bf\ne0,
\]
as equações \(\partial\mathcal L/\partial\alpha=0\) e
\(\partial\mathcal L/\partial w=0\) dão
\[
\boxed{
\alpha_k=
\frac{a^2bf(-HM_{\rm Pl}^2v+bf\,u)}
{H^2M_{\rm Pl}^2\Delta_k},
}
\]
\[
\boxed{
w_k=
\frac{k^2(HM_{\rm Pl}^2v-bf\,u)}
{H\Delta_k}.
}
\]
Essas expressões são soluções algébricas das restrições nesta parametrização e para este modo. Não se deve usá-las nos casos degenerados sem reanalisar as equações originais.

## 5. Coeficiente cinético após eliminar lapse e shift

Substituindo as soluções auxiliares na ação, o coeficiente de \(v^2=\dot u^2\) é
\[
\boxed{
\mathcal K_u(k)=
-\frac{M_{\rm Pl}^2a^2bf}
{M_{\rm Pl}^2k^2-3a^2bf}.
}
\]
No ramo local \(f<0\), com \(a^2,b,M_{\rm Pl}^2,k^2>0\),
\[
\Delta_k>0,\qquad \mathcal K_u(k)>0.
\]
Portanto, para este modo e sob as hipóteses declaradas, não aparece ghost cinético escalar no ramo \(f<0\). Esse resultado é compatível com o critério local das etapas 26–29, mas é mais específico: inclui a eliminação das variáveis ADM auxiliares no benchmark pullback.

**Isso não demonstra estabilidade completa.** A ausência de ghost é apenas uma condição necessária. O sinal do termo espacial efetivo, a evolução cosmológica, o regime de validade da EFT e os setores tensorial/vetorial continuam a exigir análise. O termo \(u\dot u\) precisa ser tratado com integração por partes e derivadas temporais dos coeficientes antes de se identificar uma frequência ou velocidade física.

## 6. Casos degenerados e limites

- \(k=0\): a variável \(E\) é invisível em \(E_{ij}\); o modo homogêneo deve ser tratado como perturbação de fundo, não por estas fórmulas.
- \(f=0\): o termo quadrático de shift desaparece; a eliminação algébrica usada acima deixa de ser válida.
- \(H=0\): as fórmulas explícitas para \(\alpha,w\) dividem por \(H\); retornar às restrições não divididas.
- \(\Delta_k=0\): a matriz auxiliar é singular. No ramo \(f<0\), com \(k\ne0\), isso não ocorre; para outros sinais de \(f\), a singularidade requer análise própria.
- \(b=0\): o setor de campos perde o fundo de gradiente que define o gauge unitário considerado.

## 7. Próxima etapa

Expandir a ação reduzida completa em \(u^2\) e \(u\dot u\), integrar o termo misto por partes com os fatores \(a(t)\), \(b(t)\), \(H(t)\) e \(f(t)\) variáveis, e obter o coeficiente espacial efetivo. Só então avaliar o sinal de gradiente e a velocidade escalar. A análise deve permanecer dentro da janela de validade da EFT e separar os limites \(k/a\) baixo e alto.


## 8. Correção de auditoria — etapa 40

Na especialização longitudinal, \(D\) e \(E\) comutam e
\[
\operatorname{Tr}\left[\frac12(DE-3ED)\right]=-uv.
\]
O traço completo correto é
\[
\operatorname{Tr}X_2=-uv+uw-\alpha(v-w)+3H\alpha^2.
\]
Ao inserir esse termo na ação ADM, o termo \(+4Huv\) proveniente de \(-4H\operatorname{Tr}X_2\) cancela o termo \(-4Huv\) proveniente de \(\operatorname{Tr}(X_1^2)-(\operatorname{Tr}X_1)^2\). Logo, não resta termo gravitacional \(u\dot u\) independente das variáveis auxiliares.

A ação correta por modo é
\[
\boxed{
\begin{aligned}
\mathcal L_k^{(2)}={}&
-3M_{\rm Pl}^2H^2\alpha^2
-2bf\alpha u+2M_{\rm Pl}^2H\alpha(v-w)\\
&+C_Eu^2-\frac{fba^2}{k^2}w^2.
\end{aligned}}
\]
As soluções algébricas de \(\alpha,w\) e o coeficiente cinético \(\mathcal K_u\) da seção 5 permanecem os mesmos, pois o termo omitido na etapa 39 não dependia de \(\alpha\) nem de \(w\). Entretanto, o coeficiente de \(u\dot u\) na ação reduzida muda. Qualquer conclusão de estabilidade de gradiente baseada na versão anterior deve ser descartada e refeita.
