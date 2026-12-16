# Decomposição polinomial da Hessiana truncada — Etapa 259

## Decomposição candidata
Para \(\boldsymbol\mu=(\mu_p,\mu_q,\mu_r,\mu_h)\), testa-se
\[
\widehat W=I+\mu_p A_p+\mu_q A_q+\mu_r A_r+\mu_h A_h
+\mu_h\mu_p B_{hp}+\mu_h\mu_q B_{hq}.
\]
A forma é hipótese computacional falsificável por reconstrução em pontos independentes.

## Desigualdade de positividade
Pela desigualdade de Weyl e por \(\|M\|_2\leq\|M\|_F\),
\[
\lambda_{\min}(\widehat W)\geq
1-\sum_i|\mu_i|\|A_i\|_F
-|\mu_h\mu_p|\|B_{hp}\|_F
-|\mu_h\mu_q|\|B_{hq}\|_F.
\]
No cubo \(|\mu_i|\leq r\), basta que
\[
1-C_1r-C_2r^2>0,\quad
C_1=\sum_i\|A_i\|_F,\quad
C_2=\|B_{hp}\|_F+\|B_{hq}\|_F.
\]
É uma condição suficiente, não necessária, potencialmente conservadora.

## Estatuto epistemológico
- A desigualdade matricial é padrão, condicionada à decomposição.
- A decomposição específica permanece **em auditoria** até passar na reconstrução.
- Coeficientes e raios em ponto flutuante são **estimativas numéricas**, não limites intervalares rigorosos.
- A CI cobre somente as propriedades efetivamente codificadas.

## Escopo
Não há prova de estabilidade dinâmica completa nem positividade em todo domínio físico. A equivalência ADM completa versus ação cúbica permanece em aberto. As Etapas 178 e 179 não são alteradas. Não se afirma originalidade.
