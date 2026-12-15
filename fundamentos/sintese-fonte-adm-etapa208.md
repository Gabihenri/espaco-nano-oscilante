# Síntese provisória da fonte tensorial ADM — Etapa 208

**Objetivo:** reunir os blocos já auditados nas Etapas 203–207 sem declarar prematuramente a equivalência com a ação cúbica.

## 1. Equação de partida e convenções

Usamos \(E_{ij}=-K_{ij}\):
\[
(\partial_t-\mathcal L_\beta)E_{ij}
=D_iD_jN-N\,{}^{(3)}R_{ij}
-NEE_{ij}+2NE_{ik}E^k{}_j
+\kappa N\left[S_{ij}-\frac12h_{ij}(S-\rho)\right].
\]
A métrica espacial está em gauge espacialmente plano no setor escalar de primeira ordem, com \(\gamma_{ij}^{(2)}\) separado como tensor TT. O projetor é aplicado no vetor de saída \(\mathbf k=\mathbf p+\mathbf q\ne0\).

## 2. Blocos quadráticos já identificados

Defina
\[
\mathcal L^{(2)}_{ij}
=\beta_1^k\partial_kE^{(1)}_{ij}
+E^{(1)}_{ik}\partial_j\beta_1^k
+E^{(1)}_{kj}\partial_i\beta_1^k,
\]
com
\[
\beta_1^k=a^{-2}\partial_k\chi_1,\qquad
E^{(1)}_{ij}=-\partial_i\partial_j\chi_1-a^2H\alpha_1\delta_{ij}.
\]
Este bloco entra com sinal positivo ao isolar \(\partial_tE_{ij}\), pois \(\partial_tE_{ij}=\mathcal L_\beta E_{ij}+\cdots\).

Defina \(X_i{}^j=-a^{-2}\partial_i\partial^j\chi_1-H\alpha_1\delta_i{}^j\). O bloco quadrático dos produtos de curvatura extrínseca, com índices inferiores, é
\[
\mathcal B^{(2)}_{ij}
=a^2\left[
2(X^2)_{ij}-(\operatorname{tr}X)X_{ij}
+H\alpha_1X_{ij}
\right].
\]

Para o escalar canônico,
\[
\mathcal S^{(2)}_{ij,\mathrm{TT}}
=\Lambda_{ij}{}^{lm}[\partial_lQ\,\partial_mQ].
\]
A parte isotrópica de \(S_{ij}\) e o termo \(-\tfrac12h_{ij}(S-\rho)\) não contribuem ao TT escalar quadrático no gauge adotado. Como \(N=1+\alpha_1+\cdots\), \(N S_{ij}\) tem a mesma contribuição anisotrópica nessa ordem.

Os resultados das Etapas 206 e 207 são
\[
\Lambda(D_iD_jN)^{(2)}=0,\qquad
\Lambda[-N\,{}^{(3)}R_{ij}]_{\mathrm{esc}^2}=0.
\]
O Ricci linear em \(\gamma_{ij}^{(2)}\) permanece no operador tensorial, não na fonte.

## 3. Fonte ADM consolidada — expressão provisória

Com todos os blocos escritos com índices inferiores e projetados no modo de saída:
\[
\boxed{
\mathcal J^{(2)}_{ij,\mathrm{TT}}
=\Lambda_{ij}{}^{lm}
\left[
\mathcal L^{(2)}_{lm}
+\mathcal B^{(2)}_{lm}
+\kappa\,\partial_lQ\,\partial_mQ
\right].
}
\]
A expressão é a soma dos blocos quadráticos explicitamente calculados até aqui. Ela **não é ainda a fonte ADM completa certificada**: é necessário auditar a expansão de todos os termos lineares em \(\gamma^{(2)}\), as restrições de segunda ordem, a definição precisa de \(E_{ij}^{(2)}\), possíveis termos de fronteira e a normalização final.

A conversão dimensional sugerida pela parte cinética \(E_{ij}^{TT}\simeq a^2\dot\gamma_{ij}/2\) é um fator \(2/a^2\). Entretanto, a equação completa também recebe termos lineares em \(\gamma\) dos produtos \(NEE_{ij}\), do lapse e do shift. Portanto não fixamos nesta etapa uma equação final \(\ddot\gamma+3H\dot\gamma+\cdots=(2/a^2)\mathcal J\) sem rederivar conjuntamente o operador linear.

## 4. Comparação com a ação cúbica: protocolo

A Etapa 201 reduziu a ação \(hQQ\) a
\[
L_3(t)=A(t)h_s(t)+B(t)\dot h_s(t),
\]
e obteve, na normalização então adotada,
\[
\ddot h_s+3H\dot h_s+\frac{k^2}{a^2}h_s
=\frac{8\kappa}{a^3}\left[A-\frac{dB}{dt}\right].
\]
A comparação válida exige:
1. projetar ambos os lados no mesmo tensor de polarização e no mesmo modo de saída;
2. usar as mesmas amplitudes Fourier e convenção de soma sobre pares ordenados;
3. derivar o operador linear tensorial diretamente da equação ADM completa;
4. converter a fonte geométrica com a mesma normalização da ação;
5. comparar as séries temporais e seus limites de convergência, não apenas picos ou valores em um instante.

A expressão \(2\mathcal J/a^2\) é somente uma hipótese de normalização a ser testada, não um resultado estabelecido nesta etapa.

## 5. O que já sabemos e o que falta

**Derivado bloco a bloco:** matéria anisotrópica, Lie do shift, produtos de \(E_{ij}\), hessiano do lapse e Ricci espacial no gauge escolhido.

**Verificado em testes locais/CI anteriores:** identidades TT e kernels de Fourier dos blocos individuais.

**Ainda aberto:** fechamento da equação ADM em segunda ordem, restrições de segunda ordem, consistência de todos os sinais/fatores de \(a\), equivalência com a ação cúbica e comparação quantitativa independente.

A conclusão desta etapa é uma organização auditável dos resultados existentes, não uma alegação de confirmação do modelo físico.
