# Restrições ADM de segunda ordem e fechamento do setor TT — Etapa 210

## 1. Questão e convenções

A equação espacial de evolução não deve ser usada isoladamente. Para GR com escalar canônico, as restrições são
\[
{}^{(3)}R+E^2-E_{ij}E^{ij}=2\kappa\rho,
\qquad
D_j(E^j{}_i-\delta^j_iE)=\kappa j_i,
\]
com \(E_{ij}=-K_{ij}\) e \(j_i\) definido pela projeção normal-espacial do tensor de energia-momento, com sinal compatível com essa convenção.

No gauge espacialmente plano escalar de primeira ordem, escrevemos
\[
h_{ij}=a^2(\delta_{ij}+\gamma_{ij}^{(2)}+\cdots),\quad
N=1+\alpha_1+\alpha_2+\cdots,\quad
\beta_i=\partial_i\chi_1+\beta_i^{(2)}+\cdots,
\]
onde \(\gamma_{ij}^{(2)}\) é TT. A decomposição de segunda ordem do shift admite parte longitudinal e transversal.

## 2. O papel das restrições de primeira ordem

As soluções lineares já utilizadas na ação cúbica são
\[
\alpha_1=\frac{\kappa\dot{\bar\phi}}{2H}Q,
\qquad
\partial^2\chi_1=-\frac{\kappa a^2}{2H}
\left(\dot{\bar\phi}\dot Q+V_\phi Q+2V\alpha_1\right).
\]
Elas valem onde \(H\ne0\), com o modo homogêneo tratado separadamente. São necessárias para calcular os blocos quadráticos das Etapas 203–205; não se pode substituir \(\alpha_1,\chi_1\) por campos arbitrários ao avaliar a fonte física.

## 3. O que as restrições de segunda ordem podem acrescentar?

A restrição hamiltoniana é escalar. Ela determina combinações escalares de \(\alpha_2,\chi_2\) e dos produtos de primeira ordem; não contém uma equação independente para a polarização TT. A restrição de momento é vetorial e determina combinações longitudinais/transversais do shift de segunda ordem. Ela tampouco fornece uma equação tensorial TT independente.

Isso, por si só, não bastaria para concluir que as soluções de segunda ordem das restrições não entram na equação tensorial. É necessário examinar como aparecem na equação espacial de evolução.

### 3.1 Lapse de segunda ordem

No setor considerado, a contribuição linear em \(\alpha_2\) aos termos de evolução construídos sobre o fundo é proporcional a \(\delta_{ij}\), exceto pelo Hessiano:
\[
(D_iD_jN)_{\alpha_2}=\partial_i\partial_j\alpha_2.
\]
Para modo de saída \(\mathbf k\ne0\),
\[
\Lambda_{ij}{}^{lm}k_lk_m\alpha_{2,\mathbf k}=0,
\qquad
\Lambda_{ij}{}^{lm}\delta_{lm}=0.
\]
Portanto a solução explícita de \(\alpha_2\) não é necessária para a fonte TT nesta ordem.

### 3.2 Shift de segunda ordem

A contribuição de \(\beta_i^{(2)}\) à derivada de Lie sobre o fundo isotrópico é
\[
(\mathcal L_{\beta_2}E^{(0)})_{ij}
=2H\,\partial_{(i}\beta^{(2)}_{j)}.
\]
Em Fourier, para qualquer vetor \(\beta_j^{(2)}(\mathbf k)\), longitudinal ou transversal,
\[
\Lambda_{ij}{}^{lm}k_l\beta_m^{(2)}=0
\]
após simetrização dos índices. Assim, tanto a parte escalar quanto a vetorial do shift de segunda ordem desaparecem da projeção TT linear.

### 3.3 Correções isotrópicas de matéria

A densidade e a pressão de segunda ordem do escalar homogêneo perturbado entram nos termos proporcionais a \(h_{ij}\) ou \(\delta_{ij}\). Sua contribuição TT linear é nula. A tensão anisotrópica \(\partial_iQ\partial_jQ\), por outro lado, já é genuinamente de segunda ordem e permanece como bloco de matéria da Etapa 203.

### 3.4 Métrica espacial

A escolha de gauge fixa as perturbações escalares e vetoriais espaciais; o setor tensorial de segunda ordem permanece como \(\gamma_{ij}^{(2)}\). A contribuição linear desse tensor pertence ao operador derivado na Etapa 209. Não se deve reintroduzir uma perturbação escalar espacial de segunda ordem sem transformar simultaneamente todos os blocos e as condições de gauge.

## 4. Conclusão sobre o fechamento

Para \(\mathbf k\ne0\), no gauge e no modelo explicitados, as soluções de segunda ordem de lapse e shift não geram uma contribuição TT adicional na equação espacial de evolução: elas aparecem por Hessianos, gradientes simetrizados ou termos isotrópicos, todos anulados pelo projetor.

Consequentemente, as restrições de segunda ordem são necessárias para a consistência escalar/vetorial e para a propagação das restrições, mas **não acrescentam um novo bloco independente à fonte tensorial TT** nessa parametrização. Os campos de primeira ordem devem, contudo, satisfazer as restrições lineares já citadas.

A fonte parcial organizada na Etapa 208 permanece:
\[
\mathcal J_{ij,\mathrm{TT}}^{(2)}
=\Lambda_{ij}{}^{lm}\left[
\mathcal L^{(2)}_{lm}+\mathcal B^{(2)}_{lm}
+\kappa\partial_lQ\partial_mQ
\right],
\]
e sua inserção no operador da Etapa 209 usa o fator \(2/a^2\). Este resultado fecha apenas a possível contribuição de soluções de segunda ordem das restrições; **não prova que os blocos quadráticos de primeira ordem listados nas Etapas 203–207 sejam completos**. Ainda falta uma expansão independente termo a termo de toda a equação espacial, incluindo a auditoria das correções de índices e da conexão na métrica espacial, e uma comparação com a ação cúbica.

## 5. Zero mode e limites

O projetor TT definido por \(\hat k_i\) não existe para \(k=0\). O modo homogêneo das restrições determina parâmetros de fundo e deve ser tratado pela equação de Friedmann/condições de contorno, não por esta conclusão.

A conclusão também não é transferível automaticamente para outros gauges, matéria não canônica, acoplamentos não mínimos ou gravidade modificada.

## 6. Verificações

O verificador testa numericamente as identidades algébricas do projetor para:
- Hessiano de um escalar;
- gradiente simetrizado de vetor arbitrário, inclusive vetor transversal;
- termo isotrópico;
- simetria, transversalidade e traço nulo do resultado.

Esses testes verificam as identidades TT usadas na demonstração; não substituem uma derivação simbólica completa das equações ADM nem provam completude da fonte.
