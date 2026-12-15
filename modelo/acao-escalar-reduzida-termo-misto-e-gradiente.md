# Ação escalar reduzida corrigida: termo misto e coeficiente efetivo

**Etapa 40 — integração por partes após a auditoria da etapa 39.**

## 1. Ponto de partida corrigido

A auditoria da etapa 40 corrigiu o traço de \(X_2\) para o modo longitudinal:
\[
\operatorname{Tr}X_2=-u\dot u+uw-\alpha(\dot u-w)+3H\alpha^2.
\]
O termo \(-u\dot u\) cancela a contribuição cruzada correspondente que vinha de \(\operatorname{Tr}(X_1^2)-(\operatorname{Tr}X_1)^2\). A ação por modo correta é
\[
\mathcal L_k^{(2)}=
-3M_{\rm Pl}^2H^2\alpha^2-2bf\alpha u
+2M_{\rm Pl}^2H\alpha(\dot u-w)
+C_Eu^2-\frac{fba^2}{k^2}w^2.
\]
Aqui \(k\ne0\), \(b=q^2/a^2\), e
\[
C_E=-\frac12F_0+bf+
\frac{4(c_1+c_2)b^2}{\Lambda_{\rm EFT}^4}.
\]

## 2. Eliminação de lapse e shift

Defina
\[
D_k=M_{\rm Pl}^2k^2-3a^2bf.
\]
Para \(H\ne0\), \(b\ne0\), \(f\ne0\), \(D_k\ne0\), as restrições são
\[
\alpha_k=
\frac{a^2bf(-HM_{\rm Pl}^2\dot u+bf\,u)}
{H^2M_{\rm Pl}^2D_k},
\]
\[
w_k=
\frac{k^2(HM_{\rm Pl}^2\dot u-bf\,u)}
{HD_k}.
\]
A substituição fornece
\[
\boxed{
\mathcal L_{k,\mathrm{red}}^{(2)}
=K_k\dot u^2+B_ku\dot u+V_ku^2,
}
\]
com
\[
\boxed{K_k=-\frac{M_{\rm Pl}^2a^2bf}{D_k},}
\]
\[
\boxed{B_k=\frac{2a^2b^2f^2}{HD_k},}
\]
\[
\boxed{V_k=C_E-\frac{a^2b^3f^3}{H^2M_{\rm Pl}^2D_k}.}
\]
Essas expressões seguem da substituição algébrica na ação corrigida. Em particular, o coeficiente \(B_k\) é diferente do obtido se se conservar indevidamente o termo \(-2M_{\rm Pl}^2H u\dot u\) da versão anterior.

## 3. Integração por partes

A menos de um termo de fronteira temporal,
\[
B_ku\dot u=\frac12B_k\frac{d(u^2)}{dt}
\ \longrightarrow\ -\frac12\dot B_k\,u^2.
\]
Logo
\[
\boxed{
\mathcal L_{k,\mathrm{red}}^{(2)}
=K_k\dot u^2+\mathcal G_k u^2,
\qquad
\mathcal G_k=V_k-\frac12\dot B_k.
}
\]
Esta é a forma apropriada para examinar a equação linear reduzida. Com \(K_k>0\), a condição instantânea para comportamento oscilatório em um fundo congelado seria \(\mathcal G_k<0\), mas em cosmologia os coeficientes variam no tempo. A equação exata também contém o amortecimento determinado por \(\dot K_k\); portanto, o sinal instantâneo não substitui uma análise de evolução.

## 4. Derivada temporal explícita

Para \(q\) constante,
\[
a^2b=q^2,\qquad \dot b=-2Hb.
\]
No fundo EFT estudado anteriormente,
\[
\dot H=\frac{bf}{M_{\rm Pl}^2},\qquad
f=-\frac12+\frac{(6c_1+2c_2)b}{\Lambda_{\rm EFT}^4},
\]
de modo que
\[
\dot f=-2H\left(f+\frac12\right),
\]
e
\[
\dot D_k=6Hq^2\left(f+\frac12\right).
\]
Para \(HfD_k\ne0\), segue
\[
\boxed{
\dot B_k=B_k\left[
-2H-\frac{4H(f+1/2)}{f}
-\frac{bf}{M_{\rm Pl}^2H}
-\frac{6Hq^2(f+1/2)}{D_k}
\right].
}
\]
Portanto, a expressão explícita do coeficiente após integração por partes é
\[
\boxed{
\begin{aligned}
\mathcal G_k={}&C_E-
\frac{q^2b^2f^3}{H^2M_{\rm Pl}^2D_k}\\
&-\frac{B_k}{2}\left[
-2H-\frac{4H(f+1/2)}{f}
-\frac{bf}{M_{\rm Pl}^2H}
-\frac{6Hq^2(f+1/2)}{D_k}
\right].
\end{aligned}
}
\]

## 5. O que pode e o que não pode ser concluído

No ramo \(f<0\), com \(k\ne0\), temos \(D_k>0\) e \(K_k>0\): o modo reduzido não apresenta ghost cinético dentro das hipóteses do cálculo.

Não se declara ainda estabilidade de gradiente. O sinal de \(\mathcal G_k\) depende dos parâmetros EFT, do fundo e do modo; além disso, \(u=-k^2E_k\) é uma variável de deformação com normalização dependente de \(k\). Para identificar uma velocidade física, é necessário comparar os termos dominantes na ação para \(E_k\), respeitando a janela de validade da EFT. A condição \(\mathcal G_k<0\) isoladamente é apenas um teste de frequência instantânea no fundo congelado, não um teorema de estabilidade cosmológica.

Os casos \(H=0\), \(f=0\), \(D_k=0\), \(b=0\) e \(k=0\) exigem voltar às restrições não divididas.

## 6. Próxima etapa

Analisar os limites \(k/a\) baixo e alto da ação reduzida, converter de \(u_k\) para a variável geométrica \(E_k\), e identificar quais termos dominam dentro do cutoff da EFT. Em seguida, avaliar \(\mathcal G_k/K_k\) para pontos explícitos da janela acelerada e subluminal já identificada, sem extrapolar o truncamento para além de sua validade.
