# Etapa 126 — reta de cancelamento e comportamento do numerador

## 1. Estado inicial e escopo

Branch `main`; HEAD inicial verificado: `3bdb451fc28041146845280d6937b41c28008989`. Foram relidos os três artefatos da Etapa 125 e seu verificador.

A pergunta desta etapa é o que ocorre na reta EFT especial
\[
c_1+c_2=0,
\]
na qual a Etapa 125 encontrou o cancelamento de \(N_L'(0)\). Mantemos a cinemática, as polarizações e a parametrização da curva exata de polos da Etapa 124.

Não reivindicamos aqui uma classificação para outras polarizações, canais ou pontos do espaço de fase.

## 2. Geometria da curva: derivadas de \(\lambda\)

A curva de polo é parametrizada por
\[
\mathbf q=Q(\cos\delta,\sin\delta),\qquad
\mathbf s=\lambda(\delta)\mathbf q,
\]
e a conservação de energia é
\[
F(\lambda,\delta)=
b\sqrt{[-P+(1-\lambda)Q\cos\delta]^2+
[(1-\lambda)Q\sin\delta]^2}
+a\lambda Q-a(P+Q)=0.
\]

No ponto \(\delta=0\), a solução é
\[
\lambda_0=\frac{a(P+Q)-b(P-Q)}{Q(a+b)}.
\]
Como \(F_\lambda(\lambda_0,0)=Q(a+b)\ne0\), o teorema da função implícita garante uma solução local analítica. A diferenciação implícita fornece
\[
\boxed{\lambda'(0)=0,\qquad
\lambda''(0)=\frac{Pb(a-b)}{2Qa(a+b)}.}
\]
Para \(a=1/\sqrt3, b=4/5, P=1,Q=0.7\):
\[
\lambda''(0)=-0.1599927690069078863976\ldots.
\]
Isso confirma que a curva exata tem curvatura não nula nessa carta, embora sua tangente seja horizontal na coordenada radial \(\lambda\).

## 3. Teste da reta \(c_1+c_2=0\)

Escrevemos os vértices como contribuições dos dois operadores:
\[
V= c_1 V_{(1,0)}+c_2 V_{(0,1)}.
\]
Na curva on-shell de polo, para a configuração de polarizações já fixada, os cálculos de alta precisão mostram que o vértice do lado direito recebe contribuições iguais dos operadores:
\[
V_{R,(1,0)}(\delta)=V_{R,(0,1)}(\delta)
\]
nos pontos testados, incluindo valores positivos e negativos de \(\delta\). Portanto, numericamente,
\[
V_R(\delta)=(c_1+c_2)\,W_R(\delta)
\]
nessa configuração. Na reta \(c_1+c_2=0\), o vértice direito é nulo nos pontos testados e o produto de fatorização \(N_L=V_LV_R\) também se anula.

Para \((c_1,c_2)=(1,-1)\), a expansão numérica do vértice esquerdo é
\[
V_L(\delta)=-i\,0.12518782713848707719529\ldots\,\delta^3
+O(\delta^4).
\]
A ausência dos termos constante, linear e quadrático foi testada por diferenciação numérica de alta precisão. Os valores de \(V_L(\delta)/\delta^3\) em três escalas convergem ao coeficiente acima.

**Cuidado lógico:** os dados sustentam fortemente a fatoração \(V_R\propto c_1+c_2\), mas a identidade para todo \(\delta\) ainda não foi provada simbolicamente. Assim, o cancelamento de \(N_L\) na reta é classificado nesta etapa como evidência numérica de alta precisão, não como teorema global.

## 4. O que isso significa para o polo

Fora da reta de cancelamento, a Etapa 125 encontrou \(N_L'(0)\ne0\), estável sob pequenas perturbações independentes dos coeficientes no ponto de referência. Na reta especial, os testes desta etapa indicam que o vértice direito se anula ao longo da curva e, portanto, não há resíduo longitudinal não nulo para este canal e estas polarizações nos pontos testados.

Isso não remove o zero do denominador:
\[
D_L=-2a^2Q|\mathbf s|(1-\cos\angle(\mathbf q,\mathbf s)).
\]
Distingue-se, portanto, a existência cinemática da superfície \(D_L=0\) da existência de um polo efetivo com numerador de fatorização não nulo. A segunda depende também dos vértices.

Não inferimos que a amplitude total seja regular em toda a reta especial: outros canais, contato, outras polarizações e outros pontos requerem análise própria. Tampouco extrapolamos para loops.

## 5. Limitação da forma fechada

A expressão fechada de \(\lambda''(0)\) foi obtida por diferenciação implícita. A derivação fechada dos coeficientes \(A\) e \(B\) da Etapa 125 em função geral de \(a,b,P,Q\) não foi concluída. Os valores de \(A,B\) permanecem resultados numéricos para os parâmetros de referência. Não os apresentamos como fórmulas universais.

## 6. Classificação

- **Demonstrado analiticamente:** existência local da curva \(\lambda(\delta)\) por função implícita, desde que \(Q(a+b)\ne0\); fórmulas de \(\lambda_0\), \(\lambda'(0)\) e \(\lambda''(0)\).
- **Verificado numericamente em alta precisão:** igualdade das contribuições dos dois operadores para \(V_R\) nos pontos testados; cancelamento do vértice direito na reta \(c_1+c_2=0\); início cúbico de \(V_L\) para \((1,-1)\).
- **Em aberto:** prova simbólica de \(V_R=(c_1+c_2)W_R\) ao longo da curva; expressão fechada geral de \(A,B\); comportamento da amplitude total na reta especial, outros canais/polarizações e loops.
- **Não afirmado:** cancelamento universal do polo na EFT, unitariedade ou originalidade.

## 7. Próxima etapa

Tentar reduzir simbolicamente o vértice direito sobre a curva \(D_L=0\), usando as relações on-shell antes de especializar os parâmetros. Se a identidade \(V_R\propto c_1+c_2\) for provada, determinar seu domínio exato; caso contrário, localizar o primeiro termo não nulo que sobreviva na reta especial.
