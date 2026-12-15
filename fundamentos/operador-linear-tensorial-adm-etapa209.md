# Auditoria do operador linear tensorial na equação ADM — Etapa 209

## 1. Escopo e convenções

Partimos da equação ADM com \(E_{ij}=-K_{ij}\):
\[
(\partial_t-\mathcal L_\beta)E_{ij}
=D_iD_jN-N\,{}^{(3)}R_{ij}
-NEE_{ij}+2NE_{ik}E^k{}_j
+\kappa N\left[S_{ij}-\frac12h_{ij}(S-\rho)\right].
\]
Consideramos FLRW espacialmente plano, campo escalar canônico homogêneo no fundo, \(N=1\), e uma perturbação tensorial linear TT:
\[
h_{ij}=a^2(\delta_{ij}+\gamma_{ij}),\quad
\partial_i\gamma_{ij}=0,\quad\gamma_{ii}=0.
\]
Os escalares de primeira ordem não contribuem à projeção TT linear: Hessianos são longitudinais e termos proporcionais a \(\delta_{ij}\) são isotrópicos.

## 2. Expansão de \(E_{ij}\)

Da definição
\[
E_{ij}=\frac12\dot h_{ij}
\]
no setor tensorial linear:
\[
E_{ij}=a^2H\delta_{ij}
+a^2\left(H\gamma_{ij}+\frac12\dot\gamma_{ij}\right).
\]
O tensor misto é
\[
E_i{}^j=H\delta_i{}^j+\frac12\dot\gamma_i{}^j,
\qquad E=3H,
\]
pois a contribuição TT tem traço nulo.

Logo, a parte linear TT da derivada temporal é
\[
(\partial_tE_{ij})_{\rm TT}^{(1)}
=a^2\left[
\frac12\ddot\gamma_{ij}
+2H\dot\gamma_{ij}
+(2H^2+\dot H)\gamma_{ij}
\right].
\]

## 3. Expansão dos blocos do lado direito

### 3.1 Ricci espacial

Para \(\gamma_{ij}\) TT:
\[
\delta{}^{(3)}R_{ij}=-\frac12\partial^2\gamma_{ij}.
\]
Portanto
\[
(-N{}^{(3)}R_{ij})_{\rm TT}^{(1)}
=+\frac12\partial^2\gamma_{ij}.
\]

### 3.2 Produtos da curvatura extrínseca

Usando \(E=3H\) e \(E_i{}^j=H\delta_i{}^j+\dot\gamma_i{}^j/2\), mantendo os índices covariantes:
\[
(-NEE_{ij}+2NE_{ik}E^k{}_j)_{\rm TT}^{(1)}
=a^2\left[-H^2\gamma_{ij}+\frac12H\dot\gamma_{ij}\right].
\]
O termo \(H^2\gamma\) aparece porque a métrica usada para baixar o índice também contém \(\gamma_{ij}\); omiti-lo levaria a um operador incorreto.

### 3.3 Matéria homogênea

Para o escalar homogêneo,
\[
S_{ij}=h_{ij}\left(\frac12\dot{\bar\phi}^{\,2}-V\right),
\quad
S=3\left(\frac12\dot{\bar\phi}^{\,2}-V\right),
\quad
\rho=\frac12\dot{\bar\phi}^{\,2}+V.
\]
Assim,
\[
S_{ij}-\frac12h_{ij}(S-\rho)=Vh_{ij}.
\]
A contribuição tensorial linear é
\[
\left\{\kappa N[S_{ij}-\tfrac12h_{ij}(S-\rho)]\right\}_{\rm TT}^{(1)}
=\kappa a^2V\gamma_{ij}.
\]
Embora a parte isotrópica não gere uma fonte escalar TT quadrática, sua multiplicação pela perturbação tensorial linear participa do operador.

### 3.4 Hessiano, shift e lapse

O Hessiano linear \(D_iD_j\alpha_1=\partial_i\partial_j\alpha_1\) tem projeção TT nula para \(\mathbf k\ne0\). A derivada de Lie do shift de primeira ordem sobre \(E_{ij}^{(0)}\) é \(2H\partial_i\partial_j\chi_1\), também TT nula. Os fatores escalares de lapse multiplicando tensores isotrópicos de fundo permanecem escalares/isotrópicos nessa ordem.

## 4. Cancelamento pelo fundo FLRW

Igualando os termos lineares TT da equação ADM:
\[
\begin{aligned}
a^2[&\tfrac12\ddot\gamma+2H\dot\gamma
+(2H^2+\dot H)\gamma]\\
={}&\tfrac12\partial^2\gamma
+a^2[-H^2\gamma+\tfrac12H\dot\gamma+\kappa V\gamma].
\end{aligned}
\]
Reorganizando:
\[
\frac{a^2}{2}\left[
\ddot\gamma+3H\dot\gamma-a^{-2}\partial^2\gamma
\right]
+a^2(3H^2+\dot H-\kappa V)\gamma=0.
\]
Para um campo escalar canônico plano:
\[
3H^2=\kappa\left(\frac12\dot{\bar\phi}^{\,2}+V\right),
\qquad
\dot H=-\frac{\kappa}{2}\dot{\bar\phi}^{\,2}.
\]
Portanto
\[
3H^2+\dot H-\kappa V=0,
\]
e o termo proporcional a \(\gamma\) cancela exatamente. O operador tensorial linear fica
\[
\boxed{
\ddot\gamma_{ij}+3H\dot\gamma_{ij}
-\frac{\partial^2}{a^2}\gamma_{ij}.
}
\]
Em Fourier, \(-\partial^2\to k^2\).

## 5. Normalização da fonte quadrática

Se \(\mathcal J_{ij,\mathrm{TT}}^{(2)}\) denota a soma dos termos quadráticos do lado direito da equação ADM depois de isolar \(\partial_tE_{ij}\), então a parte tensorial linear do lado esquerdo é \(a^2/2\) vezes o operador de onda acima. Consequentemente, **com esta definição covariante de \(\mathcal J\)**:
\[
\boxed{
\ddot\gamma_{ij}+3H\dot\gamma_{ij}
-\frac{\partial^2}{a^2}\gamma_{ij}
=\frac{2}{a^2}\mathcal J_{ij,\mathrm{TT}}^{(2)}.
}
\]
A afirmação fixa o fator geométrico \(2/a^2\) para a fonte definida nesta convenção. Não demonstra ainda que a expressão parcial da Etapa 208 contenha todos os termos quadráticos: isso depende do fechamento das restrições e da auditoria dos blocos restantes.

## 6. Limites da conclusão

- O modo \(k=0\) não é projetado por \(\Lambda\); deve ser tratado separadamente.
- O resultado usa GR plana e escalar canônico minimamente acoplado. Outros setores de matéria alteram a relação de fundo e/ou a tensão anisotrópica.
- A restrição hamiltoniana e a de momento precisam ser satisfeitas em conjunto com a evolução.
- Esta etapa deriva o operador linear e a normalização da fonte geométrica definida; não estabelece equivalência numérica com a ação cúbica nem estabilidade completa.
