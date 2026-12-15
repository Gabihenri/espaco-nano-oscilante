# Interação cúbica no setor vetorial: primeiro vértice e limites

**Etapa 23 — expansão controlada da matéria além da ordem quadrática.**

## 1. Objetivo e escopo

A positividade dos termos quadráticos não garante que a teoria permaneça perturbativa. Nesta etapa isolamos um vértice cúbico de matéria no setor vetorial, sem alegar que isso constitua a ação cúbica completa do sistema Einstein–matéria.

Usamos o gauge espacial vetorial já adotado, com métrica espacial não perturbada:
\[
ds^2=a^2[-d\eta^2+\delta_{ij}(dx^i+S^i d\eta)(dx^j+S^j d\eta)],
\quad \partial_iS_i=0,
\]
e
\[
\chi^I=q(x^I+\pi^I),\quad \partial_i\pi_i=0.
\]
Para esta expansão, \(S_i\) e \(\pi_i\) são de primeira ordem.

## 2. Expansão exata da parte cinética da matéria

A densidade lagrangiana é
\[
\mathcal L_m=\frac{a^2}{2}\sum_I
\left[
\left(\chi^{I\prime}-S^j\partial_j\chi^I\right)^2
-\delta^{ij}\partial_i\chi^I\partial_j\chi^I
\right].
\]
Como
\[
\chi^{I\prime}=q\pi^{I\prime},\qquad
\partial_j\chi^I=q(\delta_j^I+\partial_j\pi^I),
\]
definimos
\[
A_i=\pi_i'-S_i,\qquad
B_i=S^j\partial_j\pi_i.
\]
Então a combinação temporal é exatamente
\[
\chi^{i\prime}-S^j\partial_j\chi^i
=q(A_i-B_i).
\]
Até terceira ordem:
\[
\frac{a^2q^2}{2}(A_i-B_i)^2
=\frac{a^2q^2}{2}A_iA_i
-a^2q^2A_iS^j\partial_j\pi_i+O(4).
\]
A parte espacial contém uma constante, um termo linear proporcional a \(\partial_i\pi_i\), que se anula pela condição transversal, e o termo quadrático \((\partial_j\pi_i)^2\). Não há termo cúbico puramente de matéria espacial nesta parametrização.

Logo, o vértice cúbico isolado é
\[
\boxed{
S_{m,V}^{(3)}=-q^2\int d\eta d^3x\,a^2
(\pi_i'-S_i)S_j\partial_j\pi_i.
}
\]

## 3. O que este vértice permite concluir

O termo é cúbico e mistura:
- velocidade relativa entre deslocamento e shift, \(\pi_i'-S_i\);
- shift auxiliar \(S_j\);
- gradiente espacial do deslocamento, \(\partial_j\pi_i\).

Ele mostra que a dinâmica vetorial não é exatamente um oscilador livre quando se consideram amplitudes finitas. Entretanto, isoladamente, não determina se a interação é forte, se produz instabilidade ou se altera a propagação: para isso é necessário eliminar o shift consistentemente na ordem seguinte e incluir as interações gravitacionais com perturbações escalares e tensoriais.

## 4. Substituição de ordem inferior do shift

A solução linear do shift é
\[
S_i^{(1)}(\mathbf k)=
\frac{q^2}{q^2+M_{\rm Pl}^2k^2/2}\,
\pi_i^{\prime(1)}(\mathbf k).
\]
Inseri-la no vértice cúbico fornece uma contribuição cúbica efetiva não local no espaço, porque o fator de resposta depende de \(k\). Essa substituição é válida para obter a ação efetiva até terceira ordem: correções de segunda ordem do shift multiplicam a equação de primeira ordem do shift e não contribuem ao valor da ação cúbica on-shell em relação à variável auxiliar.

No espaço de Fourier, a convolução contém o fator de kernel
\[
\mathcal R(k)=\frac{q^2}{q^2+M_{\rm Pl}^2k^2/2}
=\frac{16\pi Gq^2}{k^2+16\pi Gq^2}.
\]
A interação efetiva depende, portanto, da escala espacial. Para \(k^2\gg16\pi Gq^2\), o shift é suprimido por \(\mathcal R(k)\ll1\). Para \(k^2\ll16\pi Gq^2\), a resposta tende a \(S_i\simeq\pi_i'\), embora o limite homogêneo exija tratamento separado.

## 5. Limitações decisivas

Este cálculo **não** é a ação cúbica completa:
- não inclui perturbações escalares do lapse e da métrica espacial;
- não inclui tensores gravitacionais;
- não inclui a solução de segunda ordem de todas as restrições ADM;
- não determina escala de strong coupling nem taxa de espalhamento;
- não prova estabilidade não linear.

Em particular, o gauge usado fixa o vetor espacial da métrica, mas não elimina os setores escalares e tensoriais que podem ser gerados por produtos de modos vetoriais. A consistência não linear exige mantê-los.

## 6. Próxima tarefa

Construir a expansão ADM completa até terceira ordem, incluindo lapse, shift, métrica espacial e três campos, resolver as restrições de primeira e segunda ordem e só então obter os vértices efetivos físicos. Antes de qualquer estimativa de cutoff, canonizar os modos com o coeficiente \(K_V(k)\) e verificar a dependência em \(k\) da normalização.
