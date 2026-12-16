# Variação independente do canal temporal B em lapse e shift — Etapa 231

## 1. Escopo e variáveis independentes

Esta etapa varia o coeficiente do canal de Fourier da Etapa 224 antes de impor as restrições escalares. Em cada tripla ordenada \(\mathbf g+\mathbf r+\mathbf s=0\), tomamos \(\alpha_{\mathbf r}\), \(\chi_{\mathbf s}\) e \(h_{\mathbf g}\) como amplitudes independentes. O fundo \(a(t)\), a polarização \(e_{ij}\), os momentos comóveis e \(\kappa\) são mantidos fixos durante essas variações.

A etapa não varia o fator de escala, não resolve as restrições ADM e não substitui as relações on-shell entre lapse/shift e os modos escalares. Essa ordem de operações é deliberada: permite identificar as derivadas parciais do funcional antes de qualquer redução.

## 2. Redução explícita do coeficiente

Com as convenções anteriores,
\[
B_{\mathbf g\mathbf r\mathbf s}
=-\frac{a^3}{\kappa}\alpha_{\mathbf r}
\operatorname{tr}(T_{\mathbf g}S_{\mathbf s}),\qquad
T_{\mathbf g}=\frac{e}{4},\qquad
S_{\mathbf s}=\frac{\mathbf s\mathbf s}{a^2}\chi_{\mathbf s}.
\]
Defina o escalar de contração
\[
C_{\mathbf g\mathbf s}:=e_{ij}(\mathbf g)s_i s_j.
\]
Então
\[
\operatorname{tr}(T_{\mathbf g}S_{\mathbf s})
=\frac{C_{\mathbf g\mathbf s}}{4a^2}\chi_{\mathbf s},
\qquad
\boxed{B_{\mathbf g\mathbf r\mathbf s}
=-\frac{a}{4\kappa}C_{\mathbf g\mathbf s}
\alpha_{\mathbf r}\chi_{\mathbf s}.}
\]
O fator \(a\), e não \(a^3\), resulta da contração espacial que contém \(a^{-2}\).

## 3. Variação de lapse e shift

Mantendo o fundo e a polarização fixos:
\[
\frac{\partial B}{\partial\alpha_{\mathbf r}}
=-\frac{aC}{4\kappa}\chi_{\mathbf s},\qquad
\frac{\partial B}{\partial\chi_{\mathbf s}}
=-\frac{aC}{4\kappa}\alpha_{\mathbf r}.
\]
A variação independente é
\[
\boxed{\delta B
=-\frac{aC}{4\kappa}
(\chi_{\mathbf s}\,\delta\alpha_{\mathbf r}
+\alpha_{\mathbf r}\,\delta\chi_{\mathbf s}).}
\]
A Hessiana no par \((\alpha,\chi)\) é
\[
\frac{\partial^2B}{\partial(\alpha,\chi)^2}
=-\frac{aC}{4\kappa}
\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
As derivadas puras de segunda ordem são nulas e a derivada mista é \(-aC/(4\kappa)\). O canal é bilinear, não quadrático separadamente em lapse ou shift.

## 4. Variação do funcional completo do canal

Para
\[
S_B^{(3)}=\int dt\,B(\alpha,\chi;t)\dot h,
\]
a variação simultânea, mantendo explícitas as três amplitudes independentes, é
\[
\delta S_B^{(3)}
=\int dt\,\dot h\left(
B_{,\alpha}\delta\alpha+B_{,\chi}\delta\chi
\right)
+\int dt\,B\,\delta\dot h.
\]
Integrando por partes apenas o último termo:
\[
\delta S_B^{(3)}
=[B\delta h]_{t_i}^{t_f}
+\int dt\left[
B_{,\alpha}\dot h\,\delta\alpha
+B_{,\chi}\dot h\,\delta\chi
-\dot B\,\delta h
\right].
\]
Portanto, para este canal isolado e antes das restrições:
\[
\boxed{\frac{\delta S_B}{\delta\alpha}=B_{,\alpha}\dot h,\quad
\frac{\delta S_B}{\delta\chi}=B_{,\chi}\dot h,\quad
\frac{\delta S_B}{\delta h}=-\dot B.}
\]
A derivada temporal deve preservar as taxas dos campos:
\[
\dot B=-\frac{C}{4\kappa}
(\dot a\,\alpha\chi+a\dot\alpha\chi+a\alpha\dot\chi),
\]
quando \(C\) é constante no tempo. Se a base de polarização ou os momentos físicos introduzirem dependência temporal adicional, seus termos também precisam ser diferenciados; não foram incluídos nesta convenção com momentos comóveis e polarização fixa.

## 5. Ordem de redução e limites

Se as restrições forem impostas antes da variação, \(\alpha\) e \(\chi\) deixam de ser variáveis independentes e a regra da cadeia introduz as dependências dos modos escalares e, possivelmente, de suas derivadas temporais. Essa operação não é equivalente a simplesmente apagar as duas derivadas parciais acima. A comparação exige variar primeiro o funcional completo e só então substituir as soluções das restrições, ou derivar explicitamente o funcional reduzido com suas dependências.

O cálculo é por canal ordenado. A soma sobre triplas, condições de realidade dos modos de Fourier e eventuais fatores de simetria devem continuar seguindo a convenção da ação original; esta etapa não altera nem reconta esses fatores. Também não varia o fundo \(a(t)\).

## 6. Verificação e classificação

O verificador SymPy testa a redução do traço, as duas derivadas parciais, a Hessiana, a variação independente, a separação entre fronteira e bulk, as três equações de Euler–Lagrange e a regra do produto para \(\dot B\). A execução local desta etapa retornou dez verificações verdadeiras.

**Demonstrado:** a dependência bilinear do canal em \(\alpha\) e \(\chi\), suas derivadas parciais e mistas, e as contribuições variacionais do funcional isolado sob a hipótese de variáveis independentes.

**Não demonstrado:** a variação do funcional ADM total, o efeito da soma completa dos canais, a redução após impor as restrições, nem equivalência entre a ação ADM e a ação cúbica reconstruída. A compatibilidade cosmológica FLRW global também não é estabelecida por este cálculo.

## 7. Reprodução

Comando: python verificadores/variacao-independente-B-etapa231.py

A CI dedicada instala SymPy e executa o verificador. O teste simbólico confirma identidades algébricas; não substitui a derivação independente da ação completa.
