# Kernels de Fourier explícitos: ADM versus ação — Etapa 214

## 1. Estado de partida

HEAD verificado: \`ca78655fe0a3a590c8c0dfd6619db334076918a5\`. A Etapa 213 mostrou que o desvio total ADM–ação persiste após refinamento temporal. A CI da Etapa 213 (\`49666456879\`) foi concluída com sucesso.

## 2. Objetivo

Reescrever, sem diferenças espaciais em grade, os blocos das duas formulações como convoluções discretas de modos complexos. Para cada campo cossenoidal, os coeficientes em \(+\mathbf p\) e \(-\mathbf p\) são metade da amplitude real. A saída é \(\mathbf k=\mathbf p+\mathbf q\), e a contração é feita com a mesma polarização TT unitária.

## 3. Kernels geométricos

Para cada modo escalar \(\mathbf r\), com coeficientes de Fourier \(\chi_{\mathbf r},\alpha_{\mathbf r},Q_{\mathbf r}\):
\[
\beta^i_{\mathbf r}=\frac{i r_i}{a^2}\chi_{\mathbf r},\quad
E^{(1)}_{ij,\mathbf r}=r_ir_j\chi_{\mathbf r}-a^2H\alpha_{\mathbf r}\delta_{ij},
\]
\[
X_{ij,\mathbf r}=\frac{r_ir_j}{a^2}\chi_{\mathbf r}-H\alpha_{\mathbf r}\delta_{ij}.
\]
O kernel de Lie para o par ordenado \((\mathbf r,\mathbf s)\):
\[
L_{ij}(\mathbf r,\mathbf s)=
-\frac{\mathbf r\cdot\mathbf s}{a^2}\chi_{\mathbf r}E_{ij,\mathbf s}
-\frac{s_j s_m}{a^2}\chi_{\mathbf s}E_{im,\mathbf r}
-\frac{s_i s_m}{a^2}\chi_{\mathbf s}E_{mj,\mathbf r}.
\]
O kernel extrínseco:
\[
B_{ij}(\mathbf r,\mathbf s)=a^2\left[
2X_{im,\mathbf r}X_{mj,\mathbf s}
-\operatorname{tr}(X_{\mathbf r})X_{ij,\mathbf s}
+H\alpha_{\mathbf r}X_{ij,\mathbf s}\right].
\]
O kernel de matéria:
\[
M_{ij}(\mathbf r,\mathbf s)=-\kappa r_i s_j Q_{\mathbf r}Q_{\mathbf s}.
\]
Somam-se todos os pares ordenados \(\mathbf r+\mathbf s=\mathbf k\) e contrai-se com \(e_{ij}\). Como \(e\) é TT, a contração equivale à aplicação do projetor TT seguida da contração.

## 4. Kernels variacionais

A ação é reconstruída diretamente em Fourier, com os modos do tensor \(+\mathbf k\) e \(-\mathbf k\), cada um com coeficiente \(e_{ij}/2\). Para \(G_{ij,\mathbf g}\) denotar esse coeficiente tensorial, o kernel misto geométrico da ação usa:
\[
R_{ij}(\mathbf g,\mathbf v)=\frac{\chi_{\mathbf v}}{a^2}\left[
-G_{i\ell,\mathbf g}v_\ell v_j
-\frac12(g_iG_{mj,\mathbf g}+g_jG_{mi,\mathbf g}-g_mG_{ij,\mathbf g})v_m
\right],
\]
\[
S_{ij,\mathbf r}=\frac{r_ir_j}{a^2}\chi_{\mathbf r}.
\]
A contribuição estática gravitacional usa
\[
\frac{a^3}{2\kappa}
\left[4H\alpha_{\mathbf r}\operatorname{tr}R
+2\operatorname{tr}(S R)-2\operatorname{tr}S\operatorname{tr}R\right],
\]
somada sobre \(\mathbf g+\mathbf v+\mathbf r=0\). A contribuição de velocidade é
\[
B_{\rm ação}=\frac{a^3}{2\kappa}
\sum_{\mathbf g+\mathbf r+\mathbf s=0}
[-2\alpha_{\mathbf r}\operatorname{tr}(T_{\mathbf g}S_{\mathbf s})],
\quad T_{\mathbf g}=G_{\mathbf g}/2.
\]
Os termos direto e matéria–shift são convoluções análogas da ação da Etapa 200. A fonte variacional é \(8\kappa a^{-3}(A-\dot B)\), com derivada temporal calculada depois da reconstrução de \(B(t)\).

## 5. Teste de independência de representação

O verificador compara:
1. os kernels geométricos com a extração espacial em grade da Etapa 212;
2. os kernels variacionais com os coeficientes da densidade de ação calculados em espaço real;
3. a discrepância total obtida pelas duas representações.

São mantidos os dois triângulos de modos de 90° e 45°. Nenhum fator é ajustado. A CI deve exigir que as duas implementações de cada lado coincidam; a diferença entre os lados permanece um resultado aberto, não um critério de aprovação por proximidade.

## 6. Limites

A reconstrução é planar, clássica e em fundo fixo. A soma usa os modos \(\pm\mathbf p,\pm\mathbf q\), sem modo zero. A consistência entre kernels e grade verifica a tradução computacional, mas não constitui prova de equivalência entre as derivações. A identidade final ainda requer reduzir a diferença entre os kernels variacionais e geométricos usando as restrições lineares e as equações de movimento escalares.


## 7. Resultado da CI e correção encontrada

A primeira execução dos kernels identificou uma inconsistência importante no verificador de referência da Etapa 212. Na construção em espaço real do bloco extrínseco, o termo \(-\operatorname{tr}(X)X_{ij}\) estava dentro do laço sobre o índice contraído \(m\), sendo subtraído três vezes. A expressão matemática pretendida contém essa subtração uma única vez. O erro foi corrigido no verificador-base da Etapa 212; a expressão derivada no fundamento da Etapa 205 não foi alterada.

Após a correção, os kernels de Fourier reproduzem as extrações em grade:
- erro relativo dos três blocos geométricos: entre \(10^{-15}\) e \(3\times10^{-15}\);
- erro relativo dos quatro coeficientes variacionais \(A_{\rm direto},A_{\rm shift},A_{\rm grav},B\): abaixo de \(1.5\times10^{-15}\);
- erro do bloco extrínseco comparado diretamente à FFT da construção em grade: abaixo de \(1.2\times10^{-15}\);
- coeficientes de Fourier de \(X\) conferidos independentemente: erro absoluto abaixo de \(1.5\times10^{-19}\).

Com a implementação corrigida, a discrepância total entre as formulações é:
| Tríade | Desvio relativo máximo |
|---|---:|
| 90° | \(0.9840739\%\) |
| 45° | \(0.5870830\%\) |

A CI \`49667803953\` terminou com sucesso. Ela valida a consistência das reconstruções de Fourier com as respectivas implementações em espaço real e registra os desvios corrigidos. Não prova identidade entre as fontes ADM e variacional.

## 8. Reavaliação

**Erro localizado e corrigido:** multiplicação tripla do termo de traço no bloco extrínseco do verificador numérico da Etapa 212.

**Derivado e verificado numericamente:** os kernels explícitos reproduzem os três blocos geométricos e os quatro coeficientes da ação dentro da precisão numérica reportada.

**Ainda aberto:** a diferença residual subpercentual entre as fontes totais. O próximo passo deve comparar os kernels completos após usar explicitamente as restrições lineares e a equação de movimento escalar, sem ajustar normalizações. Os resultados de 2.44% e 1.83% das Etapas 212–213 são históricos e foram superados pela correção aqui registrada.
