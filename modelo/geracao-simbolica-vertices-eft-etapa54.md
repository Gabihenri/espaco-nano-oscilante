# Etapa 54 — geração simbólica dos vértices a partir da ação

## 1. Objetivo

A etapa 53 identificou que os verificadores de espalhamento anteriores continham amplitudes prontas. A correção é gerar os vértices diretamente da ação, mantendo separados:
- índices espaciais \(m,n\), contraídos pelo produto escalar dos momentos;
- índices de campo \(I,J\), carregados pelas polarizações;
- pernas externas, tratadas como ondas de Fourier independentes.

Trabalhamos no referencial ortonormal local, com assinatura \((-+++)\), fundo
\[
\bar\chi^I=q x^I,\qquad b=q^2,
\]
e ação material
\[
F=-\frac12 I_1+\frac{c_1}{\Lambda_4}I_1^2+
\frac{c_2}{\Lambda_4}I_2,\qquad
I_1=\operatorname{Tr}B,\quad I_2=\operatorname{Tr}(B^2).
\]
Aqui \(\Lambda_4\) denota o parâmetro escrito anteriormente como \(\Lambda_{\rm EFT}^4\).

## 2. Expansão da matriz \(B^{IJ}\)

Escreva
\[
\chi^I=qx^I+\pi^I.
\]
Então
\[
B^{IJ}=b\delta^{IJ}+\delta B_1^{IJ}+\delta B_2^{IJ},
\]
com
\[
\delta B_1^{IJ}=q(\partial_I\pi^J+\partial_J\pi^I),
\]
\[
\delta B_2^{IJ}=
\partial_m\pi^I\partial_m\pi^J-
\dot\pi^I\dot\pi^J.
\]

Para ondas externas \(a,b\), com dependência
\[
\pi_a^I=e_a^I z_a e^{i(\mathbf k_a\cdot\mathbf x-\omega_a t)},
\]
as contribuições são
\[
(A_a)^{IJ}=iq(k_a^I e_a^J+e_a^I k_a^J),
\]
\[
\boxed{
(D_{ab})^{IJ}=
(\omega_a\omega_b-\mathbf k_a\cdot\mathbf k_b)
(e_a^I e_b^J+e_b^I e_a^J).
}
\]
O termo quadrático completo é gerado pela soma ordenada sobre \(a,b\) com fator \(1/2\). Isso trata corretamente tanto pernas distintas quanto a contração de uma perna consigo mesma.

## 3. Extração algébrica dos termos cúbico e quártico

Defina
\[
X=\operatorname{Tr}\delta B_1,\quad
Y=\operatorname{Tr}\delta B_2,\quad
U=\operatorname{Tr}[(\delta B_1)^2],
\]
\[
V=2\operatorname{Tr}(\delta B_1\delta B_2),\quad
W=\operatorname{Tr}[(\delta B_2)^2].
\]
Como
\[
I_1=3b+X+Y,\qquad
I_2=3b^2+2b(X+Y)+U+V+W,
\]
a parte não linear relevante da ação é
\[
F_{\rm int}=
\frac{c_1}{\Lambda_4}(X+Y)^2+
\frac{c_2}{\Lambda_4}(U+V+W).
\]
Separando ordens:
\[
\boxed{
F^{(3)}=
\frac{2c_1}{\Lambda_4}XY+
\frac{2c_2}{\Lambda_4}
\operatorname{Tr}(\delta B_1\delta B_2),
}
\]
\[
\boxed{
F^{(4)}=
\frac{c_1}{\Lambda_4}Y^2+
\frac{c_2}{\Lambda_4}
\operatorname{Tr}[(\delta B_2)^2].
}
\]
Os vértices canônicos incluem os fatores \(Z^{-3/2}\) e \(Z^{-2}\), respectivamente, com \(Z=-2f>0\).

O programa diferencia essas expressões em relação às amplitudes formais de três ou quatro ondas distintas. Assim, as permutações e fatores combinatórios são gerados pela diferenciação, em vez de serem codificados manualmente em tabelas de canais.

## 4. Testes implementados

O verificador:
1. constrói \(\delta B_1\) e \(\delta B_2\) a partir de vetores de onda e polarização;
2. deriva os vértices de três e quatro pernas por diferenciação simbólica;
3. compara o caso longitudinal colinear com expressões fechadas independentes;
4. verifica simetria sob todas as permutações das três pernas e das quatro pernas;
5. verifica a simetria \(I,J\) de \(\delta B_2^{IJ}\) numa configuração não colinear.

As identidades longitudinais de referência são:
\[
V_3=
\frac{8iq(c_1+c_2)}{\Lambda_4Z^{3/2}}
[-3k_1k_2k_3+k_1\omega_2\omega_3+
k_2\omega_1\omega_3+k_3\omega_1\omega_2],
\]
\[
\begin{aligned}
V_4=\frac{8(c_1+c_2)}{\Lambda_4Z^2}\big[
&3k_1k_2k_3k_4
-\sum_{i<j}k_i k_j\omega_\ell\omega_m\\
&+3\omega_1\omega_2\omega_3\omega_4
\big],
\end{aligned}
\]
onde, na soma, \(\ell,m\) são os dois índices complementares a \(i,j\).

## 5. Resultado e limites

**Derivado:** fórmulas gerais para extração dos vértices cúbico e quártico da ação local \(F(I_1,I_2)\), com polarizações vetoriais arbitrárias.

**Implementado:** gerador SymPy sem amplitudes de espalhamento hardcoded e testes de simetria/permutação e limite longitudinal.

**Ainda não calculado nesta etapa:** a soma completa \(2\to2\), propagadores internos e todas as polarizações. A etapa 54 é infraestrutura algébrica verificável, não um resultado de unitariedade.

## 6. Próxima etapa

Construir a rotina de troca \(s,t,u\): gerar a corrente de cada vértice cúbico para as três polarizações internas, contrair com os projetores longitudinais/transversais e somar ao contato quártico. Primeiro reproduzir o canal \(LL\to LL\) já publicado, agora sem inserir sua amplitude final como dado.
