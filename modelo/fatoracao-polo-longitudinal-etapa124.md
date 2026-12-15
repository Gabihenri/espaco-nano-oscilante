# Etapa 124 — fatoração exata e curva de polo longitudinal

## 1. Identidade exata on-shell

Na carta da Etapa 123, sejam \(\mathbf q\) o momento incidente de módulo \(Q\) e \(\mathbf s\) o momento final longitudinal. A conservação de energia é
\[
b|\mathbf r|+a|\mathbf s|=a(P+Q).
\]
Para o canal interno \((0,2)|(1,3)\),
\[
\Omega=b|\mathbf r|-aP=a(Q-|\mathbf s|),
\qquad \mathbf Q_{\rm int}=\mathbf q-\mathbf s.
\]
Logo,
\[
\begin{aligned}
D_L&=\Omega^2-a^2|\mathbf q-\mathbf s|^2\\
&=a^2[(Q-|\mathbf s|)^2-|\mathbf q-\mathbf s|^2]\\
&=\boxed{-2a^2Q|\mathbf s|(1-\cos\vartheta)},
\end{aligned}
\]
onde \(\vartheta=\angle(\mathbf q,\mathbf s)\). A identidade é exata, não uma expansão local.

Para \(Q>0\), \(|\mathbf s|>0\), temos \(D_L=0\) se e somente se \(\vartheta=0\): os dois vetores são paralelos e têm o mesmo sentido. O caso antiparalelo não zera o denominador.

## 2. Parametrização da curva degenerada

Escrevemos
\[
\mathbf q=Q(\cos\delta,\sin\delta),\qquad
\mathbf s=\lambda(\delta)\mathbf q,\qquad \lambda>0.
\]
A conservação de energia reduz-se a uma equação escalar:
\[
b\left|(-P,0)+(1-\lambda)\mathbf q\right|
+a\lambda Q=a(P+Q).
\]
A solução local é única perto de
\[
\lambda(0)=
\frac{a(P+Q)-b(P-Q)}{Q(a+b)}
=0.76907032936367029448\ldots.
\]
Assim, a curva exata que zera \(D_L\) é uma curva física on-shell na carta bidimensional. Sua tangente em \(\delta=0\) coincide com a direção nula \(y=t_0\delta\) da Hessiana da Etapa 123. A supressão aparente de sexta ordem ao longo da reta tangente decorre de aproximar essa curva por sua tangente linear.

## 3. Numerador longitudinal na curva

Mantemos os parâmetros EFT e as polarizações externas da Etapa 122: as duas pernas iniciais longitudinais, a perna final associada a \(-r\) transversal no plano e a perna associada a \(-s\) longitudinal. O produto dos vértices cúbicos é calculado diretamente de \(F^{(3)}\), sem inserir amplitudes finais.

Na curva exata:
\[
V_L(\delta)=-i\,0.01321048641341704756\ldots\,\delta
+O(\delta^2),
\]
\[
V_R(\delta)=-i\,0.006428307\ldots+O(\delta^2),
\]
e, portanto,
\[
\boxed{
N_L(\delta)=V_LV_R
=-0.00008492106436507215984\ldots\,\delta
+O(\delta^2).
}
\]
A derivada foi calculada com 70 dígitos. Valores de \(N_L/\delta\) para sinais positivos e negativos de \(\delta\) convergem ao mesmo coeficiente.

Consequentemente, para cada \(\delta\ne0\) suficientemente pequeno na curva, \(D_L=0\) e \(N_L\ne0\). A troca longitudinal tem um polo de fatorização genuíno nessas configurações. O resíduo em relação à variável \(D_L\), com a convenção \(\mathcal M_L=-N_L/D_L\), é \(-N_L\), não nulo para \(\delta\ne0\), embora tenda a zero quando a curva chega ao ponto especial \(\delta=0\).

## 4. Relação com a divergência da Etapa 122

Não há contradição com o resultado \(\mathcal M_L\sim C/y\) ao longo da curva \(\delta=0\) da Etapa 122. Essa trajetória se aproxima do ponto especial pela direção transversal à curva exata de polos; nela, \(D_L=O(y^2)\) e \(N_L=O(y)\), de modo que \(D_L\mathcal M_L\to0\).

Na curva exata de polos, ao contrário, o denominador é exatamente zero e o numerador é genericamente não nulo. O ponto \(\delta=0\) é especial porque um dos vértices cúbicos se anula ali. A geometria local contém, portanto, uma curva de fatorização cujo resíduo se anula no ponto de interseção com a trajetória singular da Etapa 122.

Os canais cruzados e o contato permanecem regulares perto do ponto de referência: seus denominadores são não nulos no ponto (Etapa 121), logo continuam não singulares numa vizinhança suficientemente pequena. Não podem cancelar um polo isolado de \(1/D_L\) com numerador não nulo.

## 5. Verificação reproduzível

O script \`verificadores/verificar_fatoracao_polo_etapa124.py\`:
- compara a expressão direta do denominador com a fatoração geométrica em pontos on-shell genéricos;
- resolve \(\lambda(\delta)\) na curva exata;
- verifica \(D_L=0\) nessa curva;
- constrói os dois vértices a partir da ação cúbica e calcula o produto;
- verifica o coeficiente linear do numerador em \(\delta\), incluindo os dois lados da curva.

Usa mpmath com 70 dígitos. A checagem é numérica de alta precisão, não uma prova formal por aritmética intervalar.

## 6. Classificação

**Identidade algébrica exata:** fatoração de \(D_L\) em termos do ângulo entre \(\mathbf q\) e \(\mathbf s\), sob conservação de energia.

**Demonstrado numericamente para os parâmetros e polarizações declarados:** existe uma curva on-shell exata com \(D_L=0\); o produto dos vértices tem derivada não nula em \(\delta=0\), logo é não nulo em pontos próximos da curva com \(\delta\ne0\). A troca longitudinal tem polo de fatorização genuíno nessas configurações.

**Ainda em aberto:** expressão fechada de \(\lambda(\delta)\), prova analítica do coeficiente do numerador, classificação global da superfície de polos, outros canais/polarizações e correções de loop.

**Não afirmado:** universalidade em toda a EFT, violação de unitariedade ou originalidade. O resultado é restrito ao processo, parâmetros e polarizações especificados.

## 7. Próxima etapa

Obter uma expressão algébrica exata ou uma redução simbólica do coeficiente linear \(N_L'(0)\), identificar quais combinações de \(c_1,c_2\) o controlam e verificar se seu não anulamento é estável sob pequenas variações dos parâmetros EFT.
