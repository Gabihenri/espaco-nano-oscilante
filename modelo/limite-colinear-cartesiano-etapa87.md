# Etapa 87 — limite colinear em componentes cartesianas

## Objetivo

Investigar a divergência de \(\mathcal M(LL\to TL_t)\) sem inferir sua natureza a partir da expressão angular isolada. O cálculo foi refeito diretamente com os vértices cartesianos do gerador da etapa 54, mantendo a base
\[
n=(c,s,0),\qquad t=(-s,c,0),\qquad s=\sqrt{1-c^2}.
\]

Benchmark mantido:
\[
c_T^2=43/45,\quad c_L^2=13/15,\quad
c_1=1/2,\quad c_2=1,\quad \Lambda_{\rm EFT}^4=100b,\quad Z=9/10.
\]

## Amplitude cartesiana e limite

A recomputação direta da soma do contato e dos canais \(s,t,u\) reproduz uma expressão da forma
\[
\mathcal M_t(c)=
\frac{c}{\sqrt{1-c^2}}\,
\frac{18040-440\sqrt{1677}}{81}\,
\frac{\widehat P_6(c)}{\widehat Q_2(c)},
\]
onde \(\widehat P_6\) e \(\widehat Q_2\) são exatamente os polinômios mónicos da etapa 86. A expressão é obtida diretamente do gerador, e não da transcrição da etapa 84.

Os limites exatos são
\[
\boxed{
\lim_{c\to1^-}\sqrt{1-c^2}\,\mathcal M_t(c)
=\frac{56416}{135}-\frac{53728\sqrt{1677}}{5265}
}
\]
e
\[
\boxed{
\lim_{c\to-1^+}\sqrt{1-c^2}\,\mathcal M_t(c)
=-\frac{56416}{135}+\frac{53728\sqrt{1677}}{5265}.
}
\]
O primeiro coeficiente vale aproximadamente \(-2.9648149212\times10^{-4}\), não zero. Logo a amplitude realmente diverge como \((1-c^2)^{-1/2}\) no limite colinear deste benchmark. O coeficiente é pequeno, mas a divergência é assintótica e não deve ser confundida com a tendência em ângulos ainda não suficientemente próximos dos extremos.

## Origem: polo de troca longitudinal

A decomposição por diagramas localiza a singularidade:

- Em \(c\to1^-\), o canal \(t\) contém um propagador longitudinal interno com denominador
\[
D_{L,t}=\Omega_t^2-c_L^2|\mathbf Q_t|^2
=\frac{13\sqrt{1677}-507}{15}(c-1).
\]
- Em \(c\to-1^+\), o canal \(u\) contém o propagador longitudinal correspondente:
\[
D_{L,u}= -\frac{13\sqrt{1677}-507}{15}(c+1).
\]
- Os denominadores transversais não se anulam nos extremos:
\[
D_T(\pm1)=\frac{-3358+82\sqrt{1677}}{45}
\ne0.
\]
- O contato e o canal \(s\) não contribuem ao coeficiente singular. O canal \(t\) fornece todo o limite em \(c\to1\), e o canal \(u\) fornece todo o limite em \(c\to-1\).

Portanto, a divergência não é causada por uma singularidade da escolha da base transversal: \(t=(-s,c,0)\) tem limite regular e unitário nos dois extremos. Ela coincide com uma condição de ressonância on-shell do modo longitudinal trocado no canal \(t\) ou \(u\). O denominador longitudinal se anula linearmente em \(1\mp c\), enquanto o numerador projetado também se anula parcialmente; a razão total deixa a divergência residual \(1/s\).

## Interpretação e limites da conclusão

**Demonstrado para o benchmark e o canal estudado:** a expressão angular singular é reproduzida pelo cálculo cartesiano; sua origem está no propagador longitudinal interno on-shell em cinemática colinear; a base transversal não é singular; o coeficiente assintótico é não nulo.

**Ainda não demonstrado:** se a singularidade persiste após incluir largura/autoenergia do modo interno, correções de ordem superior, efeitos de duração finita dos pacotes de onda ou uma formulação apropriada de estados assintóticos. Também não se conclui que a divergência seja uma probabilidade infinita ou violação de unitariedade. Ela indica que a amplitude perturbativa de árvore, tomada exatamente nessa cinemática ressonante, não pode ser interpretada sem tratamento adicional.

## Próximo passo

Estudar a fatorização do polo longitudinal: calcular separadamente os dois vértices de três pontos no canal interno, verificar a ordem de anulação do resíduo e determinar se a singularidade é um polo simples de troca com resíduo não nulo ou uma degenerescência cinemática. Depois, avaliar o que a largura/autoenergia poderia regularizar, sem introduzir parâmetros fenomenológicos sem derivação.

## Classificação

**Demonstrado algebricamente:** limites colineares exatos e decomposição por canais no benchmark.

**Interpretação física provisória:** ressonância de troca longitudinal on-shell.

**Em aberto:** regularização física, correções radiativas e consistência da expansão perturbativa nessa região.

Não foram calculadas ondas parciais nem extraída conclusão de unitariedade.
