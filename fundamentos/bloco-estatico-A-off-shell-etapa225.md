# Auditoria off-shell do bloco estático A — Etapa 225

## 1. Pergunta e escopo

A pergunta é se o bloco estático
\[
A=A_{\rm dir}+A_{\rm shift}+A_{\rm grav}
\]
da ação reproduz, modo a modo, a soma geométrica
\[
S_{\rm geom}=S_{\rm Lie}+S_{\rm ext}+S_{\rm mat}
\]
antes de usar as equações de movimento escalares. A comparação usa exatamente os kernels de Fourier publicados na Etapa 214 e mantém os modos assinados e os fatores de Fourier.

Esta etapa não inclui \(-\dot B\), não usa EOM escalares, não usa equações de fundo e não faz integração por partes temporal ou espacial. Assim, o objeto auditado é a diferença pontual dos coeficientes de Fourier do bloco estático.

## 2. Definições mantidas

Para cada modo escalar \(\mathbf r\):
\[
\beta^i_{\mathbf r}=\frac{i r_i}{a^2}\chi_{\mathbf r},\quad
E_{ij,\mathbf r}=r_ir_j\chi_{\mathbf r}-a^2H\alpha_{\mathbf r}\delta_{ij},\quad
X_{ij,\mathbf r}=\frac{r_ir_j}{a^2}\chi_{\mathbf r}-H\alpha_{\mathbf r}\delta_{ij}.
\]

A parte geométrica é a soma dos kernels de Lie, extrínseco e matéria da Etapa 214, contraídos com a mesma polarização TT unitária. A parte variacional é calculada diretamente a partir de \(A_{\rm dir}\), \(A_{\rm shift}\) e \(A_{\rm grav}\), com
\[
S_{\rm ação,A}=\frac{8\kappa}{a^3}A.
\]

A diferença definida no verificador é
\[
\Delta_A=S_{\rm Lie}+S_{\rm ext}+S_{\rm mat}
-\frac{8\kappa}{a^3}
(A_{\rm dir}+A_{\rm shift}+A_{\rm grav}).
\]
Todos os pares e triplas obedecem ao fechamento de Fourier. Os modos \(\pm\mathbf p,\pm\mathbf q\) e os tensores \(\pm(\mathbf p+\mathbf q)\) recebem os coeficientes de Fourier de campos cossenoidais, isto é, metade da amplitude real em cada sinal.

## 3. Resultado simbólico antes das restrições

Usando \(\mathbf p=(2,0,0)\), \(\mathbf q=(0,1,0)\) e polarização TT da saída \(\mathbf p+\mathbf q\), a geometria de 90° fornece:
\[
S_{\rm Lie}=\frac{8\sqrt2H}{5a^2}(\alpha_p\chi_q+\alpha_q\chi_p),
\quad
S_{\rm ext}=-\frac{4\sqrt2}{a^4}\chi_p\chi_q,
\]
\[
S_{\rm mat}=\frac{8\sqrt2\kappa}{5a^2}Q_pQ_q.
\]
Os coeficientes da ação são:
\[
A_{\rm dir}=\frac{\sqrt2a}{10}Q_pQ_q,\quad
A_{\rm shift}=\frac{\sqrt2a\dot{\bar\phi}}{10}
(Q_p\chi_q+Q_q\chi_p),
\]
\[
A_{\rm grav}=-\frac{\sqrt2}{20a\kappa}
(4Ha^2\alpha_p\chi_q+4Ha^2\alpha_q\chi_p+5\chi_p\chi_q).
\]

Para a geometria de 45°, com \(\mathbf p=(2,0,0)\), \(\mathbf q=(1,1,0)\):
\[
S_{\rm Lie}=\frac{4\sqrt2}{5a^4}
(Ha^2\alpha_p\chi_q+Ha^2\alpha_q\chi_p+2\chi_p\chi_q),
\quad
S_{\rm ext}=-\frac{28\sqrt2}{5a^4}\chi_p\chi_q,
\]
\[
S_{\rm mat}=\frac{4\sqrt2\kappa}{5a^2}Q_pQ_q.
\]
E
\[
A_{\rm dir}=\frac{\sqrt2a}{20}Q_pQ_q,\quad
A_{\rm shift}=\frac{\sqrt2a\dot{\bar\phi}}{20}
(Q_p\chi_q+Q_q\chi_p),
\]
\[
A_{\rm grav}=-\frac{\sqrt2}{20a\kappa}
(2Ha^2\alpha_p\chi_q+2Ha^2\alpha_q\chi_p+5\chi_p\chi_q).
\]

O termo direto continua sendo um controle independente: coincide exatamente com o vértice direto validado nas etapas anteriores. O resíduo estático não é causado por esse bloco.

## 4. Diferença explícita

Antes de impor lapse:
\[
\Delta_A^{90}=\frac{2\sqrt2}{5a^4}\left[
8Ha^2(\alpha_p\chi_q+\alpha_q\chi_p)
+2a^2\kappa Q_pQ_q
-2a^2\kappa\dot{\bar\phi}(Q_p\chi_q+Q_q\chi_p)
-5\chi_p\chi_q\right].
\]
Para 45°:
\[
\Delta_A^{45}=\frac{2\sqrt2}{5a^4}\left[
4Ha^2(\alpha_p\chi_q+\alpha_q\chi_p)
+a^2\kappa Q_pQ_q
-a^2\kappa\dot{\bar\phi}(Q_p\chi_q+Q_q\chi_p)
-5\chi_p\chi_q\right].
\]

A restrição linear de lapse é
\[
\alpha_k=\frac{\kappa\dot{\bar\phi}}{2H}Q_k.
\]
Após essa substituição, os resíduos ficam:
\[
\Delta_{A,\alpha}^{90}=\frac{2\sqrt2}{5a^4}
[2a^2\kappa Q_pQ_q+
2a^2\kappa\dot{\bar\phi}(Q_p\chi_q+Q_q\chi_p)
-5\chi_p\chi_q],
\]
\[
\Delta_{A,\alpha}^{45}=\frac{2\sqrt2}{5a^4}
[a^2\kappa Q_pQ_q+
a^2\kappa\dot{\bar\phi}(Q_p\chi_q+Q_q\chi_p)
-5\chi_p\chi_q].
\]

## 5. Restrição de shift e fundo

O verificador também substitui, sem impor EOM:
\[
\chi_k=\frac{\kappa a^2}{2Hk^2}
(\dot{\bar\phi}\dot Q_k+V_\phi Q_k+2V\alpha_k).
\]
Os resíduos resultantes continuam expressões polinomiais não nulas nos dados de modo e nas quantidades de fundo independentes. Não foram usadas as equações de Friedmann/Raychaudhuri nem a EOM de \(Q_k\) para simplificá-los.

Portanto, **as restrições lineares de lapse e shift, por si sós, não estabelecem a identidade estática** para as duas tríades testadas. Isso não demonstra que a diferença seja irredutível: uma redução adicional pode depender das equações de fundo, de uma identidade funcional de Euler–Lagrange, de redefinição de variável ou de integrações por partes espaciais.

## 6. Classificação

- **Demonstrado simbolicamente no escopo das duas tríades:** expressões exatas de cada bloco geométrico e variacional, e a diferença \(\Delta_A\) antes e depois das restrições lineares.
- **Controle preservado:** o vértice direto coincide exatamente.
- **Não demonstrado:** que \(\Delta_A\) seja proporcional às EOM, que desapareça usando as equações de fundo, ou que seja uma divergência espacial.
- **Em aberto:** identidade funcional completa ADM–ação, incluindo os blocos \(A\) e \(B\), as equações de fundo e todos os termos de fronteira.

## 7. Reprodução

O verificador verificadores/bloco-estatico-A-off-shell-etapa225.py usa SymPy, enumera as triplas ordenadas e exige cinco testes simbólicos. A CI correspondente instala somente SymPy e executa o arquivo. Nenhum coeficiente é calibrado numericamente.

A conclusão é deliberadamente restrita aos kernels e às duas geometrias examinadas; não constitui uma conclusão sobre a consistência física global do modelo.
