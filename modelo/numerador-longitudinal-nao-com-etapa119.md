# Etapa 119 — numerador longitudinal na configuração não-COM

## 1. Estado inicial e objetivo

Branch `main`; HEAD inicial verificado: `251d47df5174eaea7267bf1632136bbb6e4ceedf`. Foram relidas as Etapas 117–118, a geração dos vértices da Etapa 54 e a fatorização da Etapa 113.

Objetivo: avaliar os dois vértices cúbicos do canal longitudinal `(0,2)|(1,3)` no zero não-COM construído na Etapa 118, usando a mesma fatia de parâmetros EFT da Etapa 113. O cálculo é para uma polarização transversal externa específica, no plano dos momentos.

## 2. Dados cinemáticos

Fixamos
\[
a=\frac1{\sqrt3},\quad b=\frac45,\quad
P=1,\quad Q=\frac7{10},
\]
com momentos incidentes
\[
p=(-P,0,0),\qquad q=(Q,0,0).
\]
Escrevemos os momentos finais físicos como
\[
s=(t(y),y,0),\qquad
r=(-(P-Q+t(y)),-y,0).
\]
Assim, \(p+q=r+s\) e o momento total incidente é
\[
K=(Q-P,0,0)=(-0.3,0,0)\ne0.
\]

No ponto colinear \(y=0\), a conservação de energia determina
\[
t_0=\frac{a(P+Q)-b(P-Q)}{a+b}
\approx0.5383492305545692,
\]
\[
R_0=P-Q+t_0\approx0.8383492305545692.
\]
Todos os momentos externos são não nulos. O módulo da transferência interna é
\[
|Q_{\rm int}|=Q-t_0\approx0.1616507694454308>0,
\]
portanto a polarização longitudinal interna é regular.

A expansão da condição on-shell
\[
b\sqrt{(P-Q+t)^2+y^2}
+a\sqrt{t^2+y^2}=a(P+Q)
\]
fornece
\[
t(y)=t_0+t_2y^2+O(y^4),\qquad
t_2\approx-0.735724932935925.
\]
A simetria \(y\mapsto-y\) implica \(t'(0)=0\). A substituição de \(t_0+t_2y^2\) anula os termos constante e quadrático do resíduo da equação de energia.

## 3. Polarizações e vértices

Usamos a convenção de todas as pernas entrando:
\[
k_0=p,\quad k_1=q,\quad k_2=-r,\quad k_3=-s.
\]
As polarizações externas são longitudinais para \(p,q,s\), e para a perna transversal final escolhemos a polarização no plano
\[
e_T=\frac{(-y,R,0)}{\sqrt{R^2+y^2}},
\qquad R=P-Q+t(y),
\]
ortogonal ao momento físico \(r=(-R,-y,0)\). A polarização longitudinal interna é paralela a
\[
Q_{\rm int}=q-s=(Q-t(y),-y,0).
\]
A base permanece regular no ponto: os módulos de \(r,s,Q_{\rm int}\) são estritamente positivos.

Os parâmetros EFT são os mesmos da Etapa 113, com \(q_{\rm phys}=\Lambda_4=Z=1\):
\[
c_1=g,\qquad c_2=-g+p_*,
\]
\[
g=\frac{\sqrt3(3b^2-1)^2}
{36\sqrt3b^2+96b-12\sqrt3},
\]
\[
p_*=\frac{-7102049903018285349+
93113590594547204800\sqrt3}
{23376442270682068725300}.
\]
Numericamente, \(c_1\approx0.01528335767468035\) e
\(c_2\approx-0.008688024728089648\).

Os vértices foram extraídos da parte cúbica da ação da Etapa 54,
\[
F^{(3)}=\frac{2c_1}{\Lambda_4}XY+
\frac{2c_2}{\Lambda_4}\operatorname{Tr}(\delta B_1\delta B_2),
\]
com normalização canônica \(Z^{-3/2}\). Para tornar a diferenciação manejável, o verificador usa a extração direta do coeficiente de \(z_0z_1z_2\): soma a perna linear \(A_i\) contra o par quadrático \(D_{jk}\). Essa expressão é algebricamente equivalente à diferenciação simbólica do gerador da Etapa 54. O script também compara os vértices no ponto \(y=0\) diretamente com o gerador publicado.

## 4. Resultado dos vértices

Definindo \(V_L\) para o vértice esquerdo \((p,-r,Q_{\rm int})\) e \(V_R\) para o direito \((q,-s,-Q_{\rm int})\), o cálculo simbólico dá
\[
V_L(0)=0,\qquad V_R(0)\ne0,
\]
e, mais precisamente,
\[
V_L'(0)\approx0.08172238498299616\,i,
\qquad V_R'(0)=0,
\]
\[
V_R(0)\approx-0.006428307157473267\,i.
\]
Portanto,
\[
V_L(y)=0.08172238498299616\,i\,y+O(y^2),
\]
\[
V_R(y)=-0.006428307157473267\,i+O(y^2).
\]

Com a convenção da Etapa 113,
\[
N_L(y)=-V_L(y)V_R(y),
\]
obtemos
\[
\boxed{N_L(y)=-0.0005253365923119801\,y+O(y^2).}
\]
A anulação do vértice esquerdo é linear na direção transversal; o vértice direito não se anula.

## 5. Comparação com o denominador

Da identidade exata da Etapa 118,
\[
D_L=-2a^2\bigl(|q||s|-q\cdot s\bigr),
\]
segue, nesta curva,
\[
D_L(y)=-\frac{a^2Q}{t_0}y^2+O(y^4)
\approx-0.4334237333133547\,y^2+O(y^4).
\]
Logo, para a contribuição deste estado interno e desta polarização externa,
\[
\mathcal M_L(y)=-\frac{V_L(y)V_R(y)}{D_L(y)}
=\frac{N_L(y)}{D_L(y)}
\]
tem o comportamento
\[
\boxed{\mathcal M_L(y)\sim\frac{0.001212062358228488}{y}.}
\]
A divergência \(1/y\) sobrevive no exemplo não-COM.

Entretanto,
\[
\lim_{y\to0}D_L(y)\mathcal M_L(y)
=\lim_{y\to0}N_L(y)=0.
\]
Portanto, este cálculo não produz resíduo não nulo de um polo simples no invariante do propagador. Como \(D_L\sim y^2\) e \(N_L\sim y\), o quociente diverge ao longo da coordenada transversal real, embora o resíduo em \(D_L\) seja nulo. Não se deve chamar isso de polo simples em \(D_L\), nem inferir uma singularidade meromorfa sem estudar a continuação analítica e as demais direções cinemáticas.

## 6. Verificação computacional

O verificador SymPy:
- constrói os momentos e polarizações na configuração não-COM;
- determina o coeficiente quadrático da curva on-shell;
- extrai os dois vértices pela forma compacta equivalente à Etapa 54;
- compara os valores dos vértices em \(y=0\) com o gerador publicado;
- verifica \(V_L(0)=0\), \(V_R(0)\ne0\), \(V_L'(0)\ne0\), \(V_R'(0)=0\);
- verifica os coeficientes de \(D_L\), \(N_L\) e \(\mathcal M_L\).

A execução local do verificador foi concluída com PASS. Não se afirma execução no GitHub Actions/CI.

## 7. Classificação e limites

**Demonstrado para a configuração, canal, parâmetros EFT e polarização declarados:** o vértice esquerdo tem zero linear; o direito é não nulo; o numerador é linear; o denominador é quadrático; a contribuição longitudinal isolada diverge como \(1/y\); o resíduo definido por \(D_L\mathcal M_L\) é zero.

**Em aberto:** a outra polarização transversal externa; os estados internos transversais; os demais canais de troca; o contato quártico; a soma da amplitude completa; a estabilidade do comportamento sob deformações gerais da cinemática não-COM; a interpretação analítica/física da divergência.

**Não afirmado:** polo físico simples, divergência da amplitude total, universalidade do coeficiente, originalidade do fenômeno ou cancelamento/ausência de cancelamento entre canais.

## 8. Literatura metodológica

A distinção entre um limite colinear e um polo de fatorização deve ser mantida. As revisões de amplitudes descrevem polos simples de propagador com resíduos fatorizados em produtos de subamplitudes; limites colineares têm estrutura própria e exigem identificar a variável cinemática relevante. Referências consultadas:
- S. Badger et al., “On-Shell Techniques for Tree-Level Amplitudes”, *Scattering Amplitudes in Quantum Field Theory*, LNP 1021 (2024), DOI: https://doi.org/10.1007/978-3-031-46987-9_2.
- A. Brandhuber, J. Plefka e G. Travaglini, “The SAGEX review on scattering amplitudes Chapter 1: Modern fundamentals of amplitudes”, *J. Phys. A* 55 (2022) 443002, DOI: https://doi.org/10.1088/1751-8121/ac8254.

Essas referências são metodológicas; não foi feita auditoria bibliográfica exaustiva sobre esta EFT específica e não se reivindica originalidade.

## 9. Próximo passo

Calcular a outra polarização transversal externa e os estados internos transversais no mesmo ponto não-COM; em seguida, incluir os demais canais e o contato quártico. Só depois será legítimo avaliar se a divergência da contribuição longitudinal isolada sobrevive na amplitude física completa.
