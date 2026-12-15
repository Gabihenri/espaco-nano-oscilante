# Linearização Einstein–Klein-Gordon em fundo inhomogêneo

**Estado:** derivação formal de primeira ordem. A aplicação ao triplo padrão periódico depende primeiro de construir um background que satisfaça as equações de ordem zero.

## 1. Expansão

Escreva
\[
g_{\mu\nu}=\bar g_{\mu\nu}+h_{\mu\nu},\qquad
\chi=\bar\chi+\delta\chi,
\]
com índices de \(h\) levantados pela métrica de fundo. Defina \(h=\bar g^{\mu\nu}h_{\mu\nu}\) e \(h^{\mu\nu}=\bar g^{\mu\alpha}\bar g^{\nu\beta}h_{\alpha\beta}\).

Para o campo canônico,
\[
T_{\mu\nu}=\nabla_\mu\chi\nabla_\nu\chi
-g_{\mu\nu}\left[\frac12(\nabla\chi)^2+V(\chi)\right].
\]

## 2. Perturbação do tensor de energia-momento

Defina
\[
X=\frac12g^{\alpha\beta}\partial_\alpha\chi\partial_\beta\chi.
\]
Sua variação de primeira ordem é
\[
\delta X=-\frac12h^{\alpha\beta}
\partial_\alpha\bar\chi\partial_\beta\bar\chi
+\bar\nabla^\alpha\bar\chi\,\bar\nabla_\alpha\delta\chi.
\]
Assim,
\[
\boxed{
\begin{aligned}
\delta T_{\mu\nu}={}&
\partial_\mu\delta\chi\,\partial_\nu\bar\chi
+\partial_\mu\bar\chi\,\partial_\nu\delta\chi\\
&-h_{\mu\nu}(\bar X+V(\bar\chi))
-\bar g_{\mu\nu}
[\delta X+V_{,\chi}(\bar\chi)\delta\chi].
\end{aligned}}
\]
Para vários campos independentes, somam-se as contribuições de cada campo.

## 3. Perturbação da equação de Klein-Gordon

A equação de fundo é
\[
\bar\Box\bar\chi-V_{,\chi}(\bar\chi)=0.
\]
Em primeira ordem:
\[
\boxed{
\begin{aligned}
0={}&\bar\Box\delta\chi
-V_{,\chi\chi}(\bar\chi)\delta\chi
-h^{\mu\nu}\bar\nabla_\mu\bar\nabla_\nu\bar\chi\\
&-\left(\bar\nabla_\mu h^{\mu\nu}
-\frac12\bar\nabla^\nu h\right)
\bar\nabla_\nu\bar\chi.
\end{aligned}}
\]
Essa forma é covariante e deixa explícito que as perturbações métricas são fontes para a perturbação do campo quando o background tem gradientes ou aceleração.

## 4. Equação gravitacional linearizada

A primeira ordem das equações de Einstein é
\[
\boxed{
\delta G_{\mu\nu}[h]+\Lambda h_{\mu\nu}
=8\pi G\,\delta T_{\mu\nu}[h,\delta\chi].
}
\]
As componentes \(00\) e \(0i\) contêm vínculos (Hamiltoniano e momento); não são equações de evolução independentes que possam ser descartadas. Os dados iniciais devem satisfazer esses vínculos e sua propagação deve ser verificada.

## 5. Condição indispensável: background válido

As equações acima pressupõem que o termo de ordem zero já satisfaça
\[
\bar G_{\mu\nu}+\Lambda\bar g_{\mu\nu}
=8\pi G\bar T_{\mu\nu},
\qquad
\bar\Box\bar\chi-V_{,\chi}(\bar\chi)=0.
\]
Se o ansatz de ondas estacionárias for apenas uma solução aproximada de Klein-Gordon em FLRW fixo e não satisfizer a equação gravitacional de fundo, a linearização não é uma análise de estabilidade em torno de uma solução. O resíduo de ordem zero precisa ser calculado e controlado, ou deve-se primeiro encontrar uma solução de fundo autoconsistente.

## 6. Periodicidade espacial e acoplamento de Fourier

Se o background for periódico, os coeficientes das equações lineares dependem de \(\mathbf x\). A transformada de Fourier não diagonaliza o operador. Para um fundo com rede recíproca \(\mathbf G\), um modo de perturbação com quase-momento \(\mathbf q\) deve ser expandido como
\[
\delta\chi(\mathbf x,t)=
\sum_{\mathbf G}\delta\chi_{\mathbf q+\mathbf G}(t)
e^{i(\mathbf q+\mathbf G)\cdot\mathbf x},
\]
e analogamente para as variáveis métricas. Os coeficientes periódicos conectam modos cujos vetores de onda diferem por vetores da rede recíproca. Isso é uma estrutura do tipo Bloch/Floquet; não se deve estudar cada \(k\) isoladamente.

## 7. Conclusão

A estrutura formal das equações acopladas está definida. Ainda não há operador de estabilidade calculado para o triplo padrão, porque falta um background periódico que resolva, ao menos aproximadamente com erro controlado, as equações de Einstein e Klein-Gordon. O próximo passo correto é construir esse background ou quantificar o resíduo antes de integrar perturbações.
