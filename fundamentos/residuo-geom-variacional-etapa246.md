# Resíduo geométrico–variacional completo nas tríades 90° e 45° — Etapa 246

## 1. Pergunta e convenções

Esta etapa avalia, nas duas geometrias de controle, o resíduo não direto da Etapa 242:
\[
\Delta_{\rm nd}=\frac{2}{a^2}J_{\rm nd}
-\frac{8\kappa}{a^3}(A_{\rm shift}+A_{\rm grav}-\dot B).
\]
Foram mantidas a polarização \(e^+=(u\otimes u-v\otimes v)/\sqrt2\), a convenção \(\gamma_{ij}=e_{ij}h_g/2\), os vetores \(g=p+q\), e os dois ordenamentos \((p,q)\) e \((q,p)\). O modo conjugado é contabilizado apenas na forma prescrita pelas Etapas 233–238.

O cálculo é off-shell: \(\alpha_p,\alpha_q,\chi_p,\chi_q\) e suas primeiras derivadas são tratados como dados independentes até a aplicação explícita das restrições lineares no vértice matéria–shift.

## 2. Kernels geométricos

Foram implementados diretamente:
\[
J_{\rm nd}=\Lambda_g\sum_{\rm ord}[L(p,q)+a^2K(p,q)],
\]
com
\[
L_{ij}=-\frac{p\cdot q}{a^2}\chi_pE_{ij}(q)
-\frac{q_jq_k}{a^2}\chi_qE_{ik}(p)
-\frac{q_iq_k}{a^2}\chi_qE_{kj}(p),
\]
\[
K_{ij}=2X_i{}^m(p)X_{mj}(q)
-\operatorname{tr}X(p)X_{ij}(q)+H\alpha_pX_{ij}(q),
\]
\[
E_{ij}(p)=p_ip_j\chi_p-a^2H\alpha_p\delta_{ij},\quad
X_i{}^j(p)=p_ip_j\chi_p/a^2-H\alpha_p\delta_i{}^j.
\]

No lado variacional, cada ordenamento usa:
\[
A_{\rm shift}=-\frac{a\dot{\bar\phi}}2e_{ij}r_is_jQ_r\chi_s,
\]
\[
A_{\rm grav}=\frac{a^3}{2\kappa}
[4H\alpha_r\operatorname{tr}\widehat R_s+
2\operatorname{tr}(S_0(r)\widehat R_s)\chi_r
-2\operatorname{tr}S_0(r)\operatorname{tr}\widehat R_s\chi_r]\chi_s,
\]
e
\[
B=-\frac a{4\kappa}e_{ij}s_is_j\alpha_r\chi_s.
\]
A substituição \(Q_r=2H\alpha_r/(\kappa\dot{\bar\phi})\) é feita somente no termo matéria–shift. Para a derivada temporal, \(\dot a=Ha\), e todos os fatores dinâmicos de \(B\) são diferenciados:
\[
\dot B=\sum_{\rm ord}\left[
\dot b\,\alpha_r\chi_s+
b\,\dot\alpha_r\chi_s+
b\,\alpha_r\dot\chi_s\right],\qquad \dot b=Hb.
\]

## 3. Resultado exato

Defina
\[
P=\alpha_p\chi_q+\alpha_q\chi_p,\qquad
\dot P=\dot\alpha_p\chi_q+\alpha_p\dot\chi_q+
\dot\alpha_q\chi_p+\alpha_q\dot\chi_p.
\]
O resíduo completo obtido pela contração TT é:
\[
\boxed{\Delta_{\rm nd}^{90}
=\frac{4\sqrt2}{5a^2}(HP-\dot P)}
\]
e
\[
\boxed{\Delta_{\rm nd}^{45}
=\frac{2\sqrt2}{5a^2}(HP-\dot P)}.
\]
Logo, para estas duas tríades:
\[
\Delta_{\rm nd}^{90}=2\Delta_{\rm nd}^{45}.
\]

A igualdade é uma identidade algébrica para os kernels e convenções explicitados, sem usar a EOM escalar. O resíduo não é identicamente nulo no espaço de jatos independentes. Ele depende do operador temporal \((\partial_t-H)P\).

## 4. Auditoria dos coeficientes gravitacionais

Os coeficientes \((g_1,g_2)\) por ordenamento calculados independentemente são:

| Geometria | Ordenamento | \(g_1\) | \(g_2\) |
|---|---|---|---|
| 90° | \((p,q)\) | \(-2\sqrt2 Ha/(5\kappa)\) | \(-\sqrt2/(10a\kappa)\) |
| 90° | \((q,p)\) | \(-2\sqrt2 Ha/(5\kappa)\) | \(-2\sqrt2/(5a\kappa)\) |
| 45° | \((p,q)\) | \(-\sqrt2 Ha/(5\kappa)\) | \(-\sqrt2/(5a\kappa)\) |
| 45° | \((q,p)\) | \(-\sqrt2 Ha/(5\kappa)\) | \(-3\sqrt2/(10a\kappa)\) |

A assimetria de \(g_2\) entre os slots não pode ser removida antes da soma ordenada. Os coeficientes \(C\), \(m\) e \(b\) mantêm os valores da Etapa 245.

## 5. O que cancela e o que permanece

Após combinar os blocos, os termos algébricos estáticos proporcionais a \(\chi_p\chi_q\) e a \(\alpha_p\chi_q+\alpha_q\chi_p\) cancelam no resíduo, mas permanece o setor derivativo proveniente de \(\dot B\). O cancelamento não depende de impor \(\mathcal E_k=0\).

A forma \(HP-\dot P\) é um resíduo de fonte, não uma prova automática de equivalência de ações por termo de fronteira. Para essa conclusão seria necessário comparar os funcionais integrados, a normalização temporal e as variações de fronteira. Tampouco se pode concluir que o resíduo desapareça on-shell: as restrições lineares não implicam \(HP=\dot P\) sem condições adicionais.

## 6. Classificação

**Demonstrado nesta etapa:** resíduo geométrico–variacional exato nas duas tríades de controle, com ambos os ordenamentos e derivada temporal completa de \(B\); razão exata \(2:1\) entre os resíduos 90° e 45°.

**Não demonstrado:** nulidade off-shell ou on-shell; equivalência das ações por fronteira; identidade para outras geometrias, toda a rede de Fourier ou modo tensorial zero; compatibilidade FLRW global.

**Em aberto:** reescrever \(P\) pelas restrições em \(Q,\dot Q\), testar a relação do operador \((\partial_t-H)P\) com as EOM sem as impor prematuramente, e auditar se a diferença pode ser representada por um funcional de fronteira admissível na normalização covariante completa.

## 7. Reprodução

\`python verificadores/residuo-geom-variacional-etapa246.py\`
