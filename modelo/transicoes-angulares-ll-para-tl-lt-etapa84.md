# Etapa 84 — transições angulares LL para TL/LT

## Benchmark e convenções

\[
c_T^2=43/45,\quad c_L^2=13/15,\quad
c_1=1/2,\quad c_2=1,\quad
\Lambda_{\rm EFT}^4=100b,\quad Z=9/10.
\]
Defina \(c=\cos\theta\), \(s=\sqrt{1-c^2}\), \(n=(c,s,0)\), \(t=(-s,c,0)\). Para as transições LL para par misto:
\[
r/k=\frac{2c_L}{c_T+c_L}.
\]
Os momentos finais são antiparalelos e têm módulo \(r\); as frequências são proporcionais às velocidades próprias de cada ramo.

## Resultado angular

O cálculo direto do gerador de vértices da etapa 54 dá:
\[
\boxed{\mathcal M(LL\to TL_t)=\mathcal M(LL\to LT_t).}
\]
A expressão comum pode ser escrita de forma compacta como
\[
\mathcal M_t(c)=\frac{32c}{236925\sqrt{1-c^2}}\,
\frac{P_{10}(c)}{Q_6(c)},
\]
onde \(R=\sqrt{1677}\) e
\[
\begin{aligned}
P_{10}(c)={}&(237147505554960000R+9711472670934606000)c^{10}\\
&+(19428874029508086000+474439789806840000R)c^9\\
&+(84630306722740272R+3465711816426729792)c^8\\
&-(305417992013248608R+12507164989331393628)c^7\\
&-(45793157479088160843+1118221481089996920R)c^6\\
&-(1931539410806140668R+79098721887472004016)c^5\\
&+(19421785907686701084+474294947775120381R)c^4\\
&+(118003518081546011148+2881572073948911408R)c^3\\
&+(881833013738685980R+36114996182715204183)c^2\\
&-(1119054597290258772R+45826499651903007024)c\\
&-22920865070866352616-559682925935758913R,
\end{aligned}
\]
\[
\begin{aligned}
Q_6(c)={}&(120805099603344R+4947112642262544)c^6\\
&+(9897245455887504+241683949722384R)c^5\\
&-(4947393592426896+120811960213776R)c^4\\
&-(483529193669652R+19801096082431092)c^3\\
&-(4953155850894849+120952665750969R)c^2\\
&+(9903850970638404+241845252305764R)c\\
&+120959534962801R+4953437135206841.
\end{aligned}
\]
Para as polarizações transversais fora do plano:
\[
\boxed{\mathcal M(LL\to TL_z)=\mathcal M(LL\to LT_z)=0.}
\]

## Auditoria

O verificador monta os vértices cúbico e quártico e soma os canais \(s,t,u\). Os quatro processos reversos são calculados separadamente. SymPy confirma:
- conservação de energia e momento em cada processo;
- reciprocidade entre processo direto e reverso;
- igualdade exata dos dois canais no plano;
- zeros exatos fora do plano.

## Zeros e polos: classificação conservadora

A expressão no plano contém um fator explícito \(c\), portanto \(c=0\) é zero, desde que \(Q_6(0)\ne0\), o que se verifica pelo termo constante positivo. A forma também apresenta fator \(1/\sqrt{1-c^2}\); a expressão derivada em coordenadas genéricas não deve ser avaliada diretamente nos pontos colineares \(c=\pm1\). O polinômio \(Q_6\) ainda requer uma análise certificada de raízes no intervalo físico. Não afirmamos aqui ausência de polos internos.

## Classificação

**Demonstrado:** os dois canais coplanares LL→TL_t e LL→LT_t coincidem; os canais fora do plano são nulos; a expressão coplanar exata e a reciprocidade foram reproduzidas pelo gerador.

**Em aberto:** certificação das raízes de \(Q_6\), tratamento dos limites colineares, blocos angulares restantes e normalização multicanal. Nenhuma projeção em ondas parciais ou conclusão de unitariedade é feita.
