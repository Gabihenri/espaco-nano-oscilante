# Vértice direto tensor–escalar–escalar — Etapa 199

**Data:** 15/12/2026  
**Modelo de fundo:** GR plana + escalar canônico minimamente acoplado.  
**Gauge:** espacialmente plana para o setor escalar; tensor transversal e sem traço.  
**Escopo:** contribuição direta do gradiente da matéria escalar, isolada dos demais vértices gravitacionais.

## 1. Auditoria e cautela física

A literatura de perturbações cosmológicas de segunda ordem mostra que acoplamentos escalar–escalar podem gerar componentes vetoriais e tensoriais. Nakamura (2007) deriva as equações de Einstein de segunda ordem e discute essa geração por acoplamento de modos. A revisão de ondas gravitacionais induzidas por escalares apresenta a projeção TT e a equação tensorial obtida por variação da ação. Entretanto, a interpretação das ondas geradas em segunda ordem pode depender do gauge; Tomikawa e Kobayashi (2020) quantificam diferenças entre gauges, e Ota, Macpherson e Coulton (2022) discutem uma projeção TT covariante baseada na curvatura extrínseca.

Referências:
- Nakamura, K. (2007), *Second-Order Gauge Invariant Cosmological Perturbation Theory*, Progress of Theoretical Physics 117, 17–74. DOI: 10.1143/PTP.117.17.
- Domènech, G. (2021), *Scalar Induced Gravitational Waves Review*, Universe 7, 398.
- Tomikawa, K. & Kobayashi, T. (2020), *Gauge dependence of gravitational waves generated at second order from scalar perturbations*, Phys. Rev. D 101, 083529.
- Ota, A., Macpherson, H. J. & Coulton, W. R. (2022), *Covariant transverse-traceless projection for secondary gravitational waves*, Phys. Rev. D 106, 063521.

## 2. Expansão da métrica e vértice direto

Escrevemos
\[
h_{ij}^{\rm espacial}=a^2(\delta_{ij}+\gamma_{ij}),\qquad
\partial_i\gamma_{ij}=0,\qquad \gamma_{ii}=0.
\]
Na ordem necessária,
\[
(h^{-1})^{ij}=a^{-2}(\delta_{ij}-\gamma_{ij}+\cdots),\qquad
\sqrt{h}=a^3+O(\gamma^2).
\]
O termo de gradiente da ação de um escalar canônico é
\[
S_{\rm grad}=-\frac12\int dt\,d^3x\,N\sqrt h\,h^{ij}
\partial_iQ\partial_jQ.
\]
Tomando $N=1$ apenas para isolar o vértice direto de matéria, obtemos
\[
\boxed{S_{\gamma QQ}^{\rm direto}=
\frac12\int dt\,d^3x\,a\,\gamma_{ij}\partial_iQ\partial_jQ.}
\]
A ação tensorial quadrática, com esta normalização de $\gamma_{ij}$, é
\[
S_{\gamma}^{(2)}=\frac{1}{8\kappa}\int dt\,d^3x\,a^3
\left[\dot\gamma_{ij}\dot\gamma_{ij}
-\frac{\partial_\ell\gamma_{ij}\partial_\ell\gamma_{ij}}{a^2}\right].
\]
Para uma polarização $e_{ij}^{s}$ normalizada por $e_{ij}^{s}e_{ij}^{s'}=\delta_{ss'}$, escrevemos $\gamma_{ij}=h_s e_{ij}^{s}$. A variação da ação quadrática mais o vértice direto dá
\[
\boxed{\ddot h_s+3H\dot h_s+\frac{k^2}{a^2}h_s
=\frac{2\kappa}{a^2}e_{ij}^{s}[\partial_iQ\partial_jQ]_{\mathbf k}.}
\]
Esta é apenas a contribuição do vértice direto $hQQ$. Não afirmamos que seja a fonte tensorial completa da teoria ADM no gauge adotado: termos com lapse/shift e as demais restrições de Einstein ainda precisam ser derivados e combinados.

## 3. Projeção TT em uma tríade planar

Para $\mathbf k=\mathbf p+\mathbf q$, com os vetores no plano $xy$, definimos
\[
\hat{\mathbf k}=\frac{\mathbf k}{|\mathbf k|},\quad
\mathbf e_1=\frac{(-k_y,k_x,0)}{|\mathbf k|},\quad
\mathbf e_2=(0,0,1),
\]
\[
e^+_{ij}=\frac{e_{1i}e_{1j}-e_{2i}e_{2j}}{\sqrt2},\qquad
e^\times_{ij}=\frac{e_{1i}e_{2j}+e_{2i}e_{1j}}{\sqrt2}.
\]
As duas polarizações são simétricas, transversais, sem traço, ortogonais entre si e têm norma unitária. Como $\mathbf p,\mathbf q$ são planares, $e^\times_{ij}p_iq_j=0$ nesta escolha de base, enquanto a polarização $+$ pode ser excitada.

Para modos reais $Q=A(t)\cos(\mathbf p\cdot\mathbf x)+B(t)\cos(\mathbf q\cdot\mathbf x)$, o coeficiente cosseno na soma $\mathbf k=\mathbf p+\mathbf q$ é
\[
[\ e^s_{ij}\partial_iQ\partial_jQ\ ]_{\cos(\mathbf k\cdot\mathbf x)}
=-A B\,e^s_{ij}p_iq_j.
\]
Logo, a fonte direta usada no integrador é
\[
S_s(t)=-\frac{2\kappa}{a^2}A(t)B(t)e^s_{ij}p_iq_j.
\]

## 4. Experimento numérico

Fundo: $H_c=0.3$, $H_0=0.2$, $T=\kappa=a_0=1$. Modos-pais iniciados em $t=-3$ com amplitude $10^{-3}$ e velocidade nula; integração até $t=3$. Os modos escalares evoluem pela equação linear do fundo da Etapa 190. A resposta tensorial começa com $h_s=\dot h_s=0$.

| Ângulo | $\mathbf p$ | $\mathbf q$ | $e^+_{ij}p_iq_j$ | $\max|S_+|$ | $\max|h_+|$ |
|---:|---:|---:|---:|---:|---:|
| $90^\circ$ | $(2,0,0)$ | $(0,1,0)$ | $-0.565685425$ | $1.723877903\\,10^{-5}$ | $2.274242084\\,10^{-7}$ |
| $45^\circ$ | $(2,0,0)$ | $(1,1,0)$ | $-0.282842713$ | $8.619389515\\,10^{-6}$ | $7.934294571\\,10^{-8}$ |

A polarização cruzada foi nula, como previsto pela geometria planar. As amplitudes máximas tensorais são respostas clássicas normalizadas do vértice direto, não amplitudes observacionais.

## 5. Verificações

O verificador automatizado testa:
1. simetria, transversalidade, traço, ortogonalidade e normalização da base TT;
2. anulação da polarização cruzada para os vetores planares;
3. não anulação da polarização $+$;
4. dependência angular da fonte e da resposta;
5. finitude e pequena magnitude da resposta no experimento;
6. convergência temporal ao reduzir o passo de $0.02$ para $0.01$.

A execução de CI passou nos seis testes.

## 6. Conclusões e limites

**Derivado:** vértice direto $hQQ$ da parte de gradiente da ação do escalar, sua contribuição à equação tensorial e a projeção TT para a tríade planar.

**Verificado numericamente:** a fonte direta e a resposta $h_+$ são não nulas e variam com o ângulo; a polarização cruzada se anula para os modos planares escolhidos.

**Em aberto:** fonte tensorial completa em gauge espacialmente plana, termos gravitacionais de lapse/shift, setor vetorial, independência de gauge e definição de observável. Não calculamos espectro estocástico, energia de ondas gravitacionais, backreaction nem escala física/nanométrica.

## 7. Reprodução

\`python verificadores/vertice-direto-tensor-escalar-etapa199.py\`
