# Etapa 102 — geometria local do cruzamento excepcional

## 1. Pergunta

A etapa 101 variou apenas o parâmetro (g) ao longo da interseção das superfícies excepcionais. Aqui examinamos perturbações independentes da velocidade longitudinal e da combinação (c_1+c_2), usando o coeficiente geral da singularidade frontal obtido na etapa 91.

A amplitude no canal considerado tem a estrutura
\[
\mathcal M_{LL\to TL_t}(s)=\frac{C_{\rm gen}}{s}+O(1),
\qquad s=\sin\theta,
\]
quando (C_{\rm gen}\ne0). O coeficiente geral é
\[
C_{\rm gen}=
-\frac{384bq^2(c_1+c_2)(a^2-1)(a-b)}
{\ell^2Z^3a(a+b)^3}
\left[2c_1(a^2+1)+c_2(3-a^2)\right],
\]
com (a=c_L), (b=c_T) e (ell=\Lambda_{\rm EFT}^4).

## 2. Coordenadas locais no cruzamento

Fixe (h=c_1
e0) e escreva
\[
a=\frac1{\sqrt3}+d,\qquad
c_2=-h+p,
\]
de modo que (p=c_1+c_2). O segundo fator excepcional torna-se exatamente
\[
\mathcal B=h(3a^2-1)+p(3-a^2).
\]
Perto de (d=p=0):
\[
\mathcal B=2\sqrt3h,d+\frac83p
+3h d^2-\frac{2}{\sqrt3}pd-pd^2.
\]

Logo o produto dos dois fatores excepcionais é, na ordem dominante,
\[
(c_1+c_2)\mathcal B
=p\left(2\sqrt3h,d+\frac83p\right)+O(3),
\]
onde (O(3)) denota termos de grau total pelo menos três em ((d,p)).

## 3. Resultado principal: estabilidade quadrática do coeficiente do polo

Defina
\[
K_0(b)=
-\frac{2304\sqrt3,bq^2(3b-\sqrt3)}
{\ell^2Z^3(3b+\sqrt3)^3}.
\]
A expansão local exata até grau total dois é
\[
\boxed{
C_{\rm gen}=
K_0(b)\,p
\left(2\sqrt3h,d+\frac83p\right)+O(3).
}
\]

**Não há termo constante nem termo linear** em (d,p). Portanto, uma perturbação genérica simultânea das duas coordenadas reintroduz o coeficiente singular apenas em segunda ordem:
\[
C_{\rm gen}=O(\|(d,p)\|^2).
\]
Isso é uma propriedade local do cruzamento das duas superfícies, não uma afirmação de que a amplitude completa permaneça limitada uniformemente quando (s\to0).

Para (0<a<b<1), (K_0\ne0) no ponto de cruzamento. Seu sinal é negativo para (b>1/\sqrt3).

## 4. Direções que preservam a supressão

Há duas curvas excepcionais exatas:
\[
p=0\quad\Longleftrightarrow\quad c_1+c_2=0,
\]
e
\[
\mathcal B=0\quad\Longleftrightarrow\quad
p=-h\frac{3a^2-1}{3-a^2}.
\]
Ambas anulam (C_{\rm gen}) exatamente, não apenas na aproximação quadrática.

A tangente da segunda curva no cruzamento é
\[
p=-\frac{3\sqrt3}{4}h\,d+O(d^2).
\]
A primeira tem tangente (p=0). Fora dessas curvas, o coeficiente do termo (1/s) é genericamente não nulo, embora quadraticamente pequeno perto do cruzamento.

## 5. Exemplo numérico de escala

Para (b=4/5), (h=q=\ell=Z=1):
\[
K_0\approx-30.2259221,
\]
e
\[
C_{\rm gen}\approx
-104.7056657\,p d
-80.6024591\,p^2+O(3).
\]
Os números são apenas uma ilustração algébrica do modelo EFT; não constituem parâmetros físicos medidos.

## 6. Classificação e limites

- **Demonstrado algebricamente:** (C_{\rm gen}) contém o produto exato das duas funções que definem as superfícies excepcionais.
- **Demonstrado:** a primeira variação de (C_{\rm gen}) no cruzamento é nula; a primeira contribuição genérica é quadrática.
- **Demonstrado:** as duas curvas excepcionais anulam (C_{\rm gen}) exatamente.
- **Não demonstrado:** a expansão multidimensional do termo finito (O(1)) da amplitude completa fora das superfícies, nem o comportamento de todos os canais.
- **Em aberto:** loops, validade perturbativa, unitariedade e estabilidade gravitacional completa.

A conclusão é restrita ao coeficiente da singularidade frontal no canal (LL\to TL_t), em árvore. Um coeficiente (C_{\rm gen}=O(\delta^2)) ainda multiplica (1/s); portanto, para qualquer desvio fora das curvas excepcionais, o limite (s\to0) continua singular neste canal.
