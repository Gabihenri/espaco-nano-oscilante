# Etapa 132 — redução algébrica da condição on-shell

## 1. Estado e objetivo

HEAD inicial confirmado em \`main\`: \`f73e570f29664cbbd0f6e0f73b2ee254abca694e\`.
Foram relidos o relatório e o verificador da Etapa 131.

A Etapa 131 mostrou que a amostra de \(N_L'(0)\) conserva sinal, mas não excluiu zeros entre os pontos. Nesta etapa, a primeira redução simbólica é feita na variável on-shell \(S_0\), que antes era obtida por resolução numérica.

## 2. Equação algébrica exata para \(S_0\)

Na curva \(D_L=0\), com \(S_0=|\mathbf s|\), temos
\[
\mathbf q=Q(\cos\delta_*,\sin\delta_*),\qquad
\mathbf s=S_0(\cos\delta_*,\sin\delta_*),
\]
e
\[
R_0=|\mathbf p+\mathbf q-\mathbf s|
=\sqrt{P^2+(Q-S_0)^2-2P(Q-S_0)x_*}.
\]
A conservação de energia é
\[
bR_0+aS_0=a(P+Q).
\]
Com \(a^2=1/3\), \(b=4/5\), \(P=1\), \(Q=7/10\), e
\[
x_*(t)=-\frac{t+2}{7t+6},\qquad t=c_2/c_1,\quad c_1=1,
\]
o quadrado da equação de energia reduz-se ao polinômio
\[
\boxed{
(16100t+13800)S_0^2+(2860t-8520)S_0+6209t+13002=0.
}
\]
O ramo que reproduz a solução física na amostra é
\[
\boxed{
S_0(t)=
\frac{426-143t-80\sqrt3\sqrt{-51t^2-160t-84}}
{230(7t+6)}.
}
\]
A escolha do ramo deve sempre ser acompanhada da equação original não elevada ao quadrado, \(bR_0+aS_0=a(P+Q)\), para excluir raízes espúrias.

## 3. Condições de admissibilidade

A condição \(S_0>0\), necessária para \(0<\lambda_*=S_0/Q\), exige
\[
6209t+13002<0
\quad\Longleftrightarrow\quad
t<-\frac{13002}{6209}
\]
na fronteira \(S_0=0\). O discriminante do quadrático é proporcional a
\[
-51t^2-160t-84,
\]
com raízes \(-42/17\) e \(-2/3\). A amostra investigada está no intervalo
\[
-\frac{13002}{6209}<t<-1,
\]
onde a raiz angular é interior e o ramo escolhido fornece \(S_0>0\). A condição adicional \(S_0<Q\), assim como a equação de energia sem quadratura, é verificada ponto a ponto pelo script; não é promovida aqui a uma prova global para todo o intervalo.

## 4. Verificação numérica reproduzível

O novo verificador calcula \(S_0(t)\) pela fórmula radical, testa o polinômio e substitui a solução na equação de energia original. Para os onze valores da Etapa 131, compara também \(\lambda_*\) com os valores anteriormente publicados.

A derivada \(N_L'(0)\) ainda é calculada diretamente a partir dos vértices no verificador da Etapa 131. Assim, eliminamos a busca numérica de \(S_0\) no ponto de fatorização, mas ainda não eliminamos \(S_0\) da expressão completa de \(N_L'(0)\).

## 5. Resultado e limites

**Redução algébrica:** a variável on-shell \(S_0\) satisfaz um quadrático explícito em \(t\), e o ramo relevante possui expressão radical fechada.

**Verificação numérica:** o ramo radical reproduz as onze soluções físicas da Etapa 131 e satisfaz a equação original de energia nos pontos testados.

**Ainda em aberto:** obter \(N_L'(0)\) como função algébrica explícita de \(t\), após substituir \(S_0(t)\), e provar que não possui zeros no intervalo físico. A amostra de sinais não é certificado de positividade/negatividade em todo o contínuo.

**Escopo:** continua sendo o canal longitudinal; não há conclusão nova sobre a amplitude total.

## 6. Próxima etapa

Substituir a expressão radical de \(S_0(t)\) nas derivadas dos vértices, simplificar \(N_L'(0)\) em termos de \(t\) e \(\sqrt{-51t^2-160t-84}\), e procurar uma fatorização ou uma desigualdade algébrica que controle seu sinal no intervalo admissível.
