# Etapa 105 — teste multiponto do ramo angular ajustado

## 1. Pergunta

A etapa 104 encontrou uma fatoração exata por (s^3) em um ponto específico. Aqui testamos se o mesmo padrão persiste ao variar (b=c_T) ao longo do ramo ajustado
\[
c_L=\frac1{\sqrt3},\qquad c_2=-c_1,qquad
g=\frac{c_1q^2}{\ell Z}=g_*(b)
=\frac{\sqrt3(3b^2-1)^2}
{36\sqrt3b^2+96b-12\sqrt3}.
\]
Mantivemos (q=\ell=Z=1) e escolhemos cinco valores racionais de (b) no intervalo (1/\sqrt3<b<1).

## 2. Método

Para cada valor, reconstruímos independentemente a amplitude transversal física a partir do gerador de vértices da etapa 54: contato quártico e trocas (s,t,u), somando os modos internos longitudinais e transversais. Mantivemos o índice externo aberto nas componentes cartesianas e projetamos com (t=(-s,\sqrt{1-s^2},0)).

Calculamos simbolicamente os coeficientes de Taylor
\[
\mathcal M_t(s;b)=M_0(b)+M_1(b)s+M_2(b)s^2+M_3(b)s^3+\cdots
\]
e os comparamos com a expressão fechada (C_3(b)) da etapa 100.

## 3. Resultados exatos

| (b=c_T) | (M_0) | (M_1) | (M_2) | (M_3=C_3(b)), aproximadamente |
|---:|---:|---:|---:|---:|
| (2/3) | 0 | 0 | 0 | 9,9436443094 |
| (3/4) | 0 | 0 | 0 | 6,1011756799 |
| (4/5) | 0 | 0 | 0 | 5,3024593254 |
| (7/8) | 0 | 0 | 0 | 4,7579908643 |
| (9/10) | 0 | 0 | 0 | 4,6736205714 |

Os zeros de (M_0,M_1,M_2) e a igualdade (M_3=C_3(b)) foram verificados simbolicamente em cada ponto, não por arredondamento numérico.

Assim, em cada um dos cinco pontos:
\[
\boxed{\mathcal M_t(s;b)=C_3(b)s^3+O(s^4).}
\]
A estrutura da parametrização e da projeção sugere uma expansão ímpar após a extração dos fatores cinemáticos; não usamos essa observação para afirmar uma identidade global.

## 4. Interpretação

Os testes ampliam o resultado da etapa 104: a supressão cúbica não aparece apenas no valor (b=4/5). Ela sobrevive em cinco pontos distintos do ramo ajustado, incluindo pontos próximos às duas extremidades do intervalo testado.

A expressão (C_3(b)) coincide com a fórmula analítica previamente obtida na etapa 100 em todos os cinco pontos.

## 5. Classificação

- **Demonstrado por cálculo simbólico exato em cinco pontos:** (M_0=M_1=M_2=0).
- **Demonstrado nos mesmos pontos:** (M_3=C_3(b)).
- **Evidência computacional forte, mas não prova:** existência de fatoração universal (\mathcal M_t(s;b)=s^3F(s^2,b)) para todo (1/\sqrt3<b<1).
- **Em aberto:** derivação identitária em (b), controle de polos internos para todo o intervalo, todos os canais, loops, unitariedade e estabilidade gravitacional completa.

A próxima etapa deve tentar a redução simbólica com (b) indeterminado ou uma prova algébrica que evite expandir diretamente a expressão completa de alta complexidade. Não extrapolar cinco amostras para todo o contínuo.
