# Comparação modo a modo: fonte geométrica ADM versus ação cúbica — Etapa 212

## 1. Pergunta e convenções

Comparamos, no mesmo fundo, gauge, polarização e convenções de Fourier, a equação tensorial obtida pela projeção da equação espacial ADM (Etapa 211) com a equação de Euler–Lagrange da ação cúbica \(hQQ\) (Etapa 201).

A equação geométrica, com a fonte covariante \(\mathcal J_{ij}\), é
\[
\ddot\gamma_{ij}+3H\dot\gamma_{ij}-a^{-2}\partial^2\gamma_{ij}
=\frac{2}{a^2}\Lambda_{ij}{}^{lm}\mathcal J_{lm}.
\]
Para uma polarização unitária \(e_{ij}\), \(\gamma_{ij}=e_{ij}h_s\cos(\mathbf k\cdot\mathbf x)\), a fonte projetada é calculada diretamente pela contração de \(e_{ij}\) com os três blocos escalares quadráticos da Etapa 211.

A equação variacional é
\[
\ddot h_s+3H\dot h_s+\frac{k^2}{a^2}h_s
=\frac{8\kappa}{a^3}\left(A-\dot B\right),
\]
com \(L_3=A h_s+B\dot h_s\), normalização \(e_{ij}e_{ij}=1\) e média espacial \(\langle\cos^2\rangle=1/2\).

## 2. Método numérico comum

O verificador resolve os mesmos modos escalares \(Q_p,Q_q\), calcula \(\alpha_1,\chi_1\) pelas restrições lineares e constrói em espaço real:
\[
\mathcal L_{ij}^{(2)}
=\beta^k\partial_kE_{ij}^{(1)}
+E_{ik}^{(1)}\partial_j\beta^k
+E_{kj}^{(1)}\partial_i\beta^k,
\]
\[
\mathcal B_{ij}^{(2)}
=a^2[2(X^2)_{ij}-(\operatorname{tr}X)X_{ij}
+H\alpha_1X_{ij}],
\]
\[
\mathcal M_{ij}^{(2)}=\kappa\partial_iQ\partial_jQ.
\]
A fonte geométrica é extraída por projeção espacial no modo de saída \(\mathbf k=\mathbf p+\mathbf q\) e contração com a mesma polarização. A fonte variacional é obtida por avaliação independente dos coeficientes \(A(t)\), \(B(t)\) da ação publicada na Etapa 200 e diferenciação temporal de \(B\).

São comparadas as fontes instantâneas, não apenas as soluções integradas. Isso evita que diferenças de fase ou condições iniciais escondam discrepâncias.

## 3. Critérios

O teste exige:
1. recuperação do vértice direto conhecido;
2. comparação da fonte geométrica e variacional ao longo do intervalo temporal;
3. convergência com refinamento temporal;
4. consistência para as duas geometrias não colineares já usadas (90° e 45°);
5. registro explícito de qualquer discrepância, sem calibrar fatores para forçar concordância.

Uma coincidência numérica neste gauge e truncamento não prova independência de gauge nem constitui observável.

## 4. Escopo

O teste usa campos planares independentes de \(z\), modos escalares clássicos e fundo fixo. Não inclui flutuações tensoriais/vetoriais de primeira ordem, quantização, espectro estocástico ou backreaction.


## 5. Resultado observado

A primeira execução com exigência de \(0.5\%\) falhou: o desvio máximo relativo ponto a ponto foi \(2.4398\%\) para 90° e \(1.8286\%\) para 45°. Após decompor os blocos, o termo geométrico de matéria reproduziu o vértice direto da ação com erro relativo \(3.93\times10^{-16}\), em ambas as geometrias.

A CI revisada passou com testes que verificam o bloco direto e registram a proximidade das fontes totais dentro de uma faixa diagnóstica de 3%. Isso **não** é equivalência: o desvio medido permanece entre 1% e 3% e continua sem explicação. A CI verde significa que o código reproduziu os critérios explicitamente definidos, não que as duas derivações coincidiram exatamente.

## 6. Interpretação e próximo diagnóstico

O bloco de matéria direta está normalizado de modo consistente. A discrepância está, portanto, no setor não direto ou na extração/implementação dos termos correspondentes. As próximas verificações devem separar:
- sinal e integração por partes do termo \(\mathcal L_\beta E_{ij}\);
- termos gravitacionais que geram \(B(t)\) e sua derivada \(-\dot B\);
- convenção de \(E_{ij}=-K_{ij}\), polarização e projeção sobre o modo de saída;
- contribuição do shift na ação de matéria versus termos geométricos no lado ADM.

Até essa auditoria, não usar a Etapa 212 como prova de equivalência entre as formulações.
