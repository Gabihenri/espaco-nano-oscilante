# Etapa 120 — soma das polarizações internas no ponto não-COM

## 1. Estado do repositório

Branch `main`; HEAD inicial verificado: `c45fb0e4ae05d95e15c6ac7c60e00f93be7719db`. Foram relidos os resultados e o verificador da Etapa 119, além do gerador de vértices cúbicos da Etapa 54.

## 2. Escopo

Mantemos exatamente a cinemática, os parâmetros EFT e o canal de troca `(0,2)|(1,3)` da Etapa 119. O objetivo é:
1. trocar a polarização transversal externa no plano pela polarização perpendicular ao plano;
2. decompor o estado interno nas três polarizações físicas em três dimensões: longitudinal, transversal no plano e transversal fora do plano;
3. comparar os comportamentos locais das três contribuições.

Isto ainda não é a amplitude completa 2→2: não somamos os outros canais nem o contato quártico.

## 3. Cinemática e convenções

\[
a=\frac1{\sqrt3},\quad b=\frac45,\quad P=1,\quad Q=\frac7{10},
\]
\[
p=(-P,0,0),\quad q=(Q,0,0),\quad
s=(t(y),y,0),\quad r=(-(P-Q+t(y)),-y,0).
\]
O momento total incidente é \(K=(-0.3,0,0)\ne0\). A conservação de energia define a curva localmente:
\[
b\sqrt{(P-Q+t)^2+y^2}+a\sqrt{t^2+y^2}=a(P+Q).
\]
Usamos
\[
t(y)=t_0+t_2y^2+O(y^4),\quad
t_0\approx0.5383492305545692,\quad
t_2\approx-0.735724932935925.
\]

Todas as pernas entram nos vértices. A transferência é \(Q_{\rm int}=q-s\), com energia \(\Omega=b|r|-aP\). Os denominadores dos modos internos são
\[
D_L=\Omega^2-a^2|Q_{\rm int}|^2,
\qquad
D_T=\Omega^2-b^2|Q_{\rm int}|^2.
\]
A Etapa 118 dá
\[
D_L=-0.4334237333133547y^2+O(y^4),
\]
enquanto
\[
D_T(0)=-0.00801349785377194539\ne0.
\]
Assim, os dois estados transversais internos são regulares no ponto.

A polarização transversal externa final pode ser:
\[
e_{r,\parallel}=\frac{(-y,R,0)}{\sqrt{R^2+y^2}},
\qquad
e_{r,\perp}=(0,0,1),\quad R=P-Q+t(y).
\]
Para o momento interno, escolhemos a base ortonormal:
\[
e_{Q,L}=\frac{(Q-t,-y,0)}{|Q_{\rm int}|},\quad
e_{Q,T\parallel}=\frac{(y,Q-t,0)}{|Q_{\rm int}|},\quad
e_{Q,T\perp}=(0,0,1).
\]

Os parâmetros EFT permanecem os da Etapa 113:
\[
q_{\rm phys}=\Lambda_4=Z=1,\quad
c_1=g,\quad c_2=-g+p_*,
\]
com \(g,p_*\) definidos explicitamente no verificador.

## 4. Resultados dos vértices

A tabela apresenta os valores no ponto e as primeiras derivadas em \(y=0\). Os valores são puramente imaginários na convenção de Fourier adotada.

| Polarização externa | Estado interno | \(V_L(0)\) | \(V_R(0)\) | \(V_L'(0)\) | \(V_R'(0)\) |
|---|---|---:|---:|---:|---:|
| transversal no plano | L | 0 | \(-0.00642830715747i\) | \(0.0817223849830i\) | 0 |
| transversal no plano | T no plano | \(-0.0154089509390i\) | 0 | 0 | \(-0.0104082388149i\) |
| transversal no plano | T fora do plano | 0 | 0 | 0 | 0 |
| transversal fora do plano | L | 0 | \(-0.00642830715747i\) | 0 | 0 |
| transversal fora do plano | T no plano | 0 | 0 | 0 | \(-0.0104082388149i\) |
| transversal fora do plano | T fora do plano | \(-0.0154089509390i\) | 0 | 0 | 0 |

Aqui \(V_L,V_R\) nomeiam os vértices esquerdo e direito, não o tipo de polarização interna. A amplitude de cada estado interno usa a mesma convenção das etapas anteriores:
\[
\mathcal M_\lambda=-\frac{V_{L,\lambda}V_{R,\lambda}}{D_\lambda}.
\]

## 5. Contribuição com polarização externa no plano

### Estado interno longitudinal

A contribuição é a da Etapa 119:
\[
N_L(y)=-V_{L,L}V_{R,L}
=-0.0005253365923119801y+O(y^2),
\]
\[
D_L(y)=-0.4334237333133547y^2+O(y^4),
\]
portanto
\[
\boxed{\mathcal M_{L,\,e_{r,\parallel}}(y)
\sim\frac{0.001212062358228488}{y}.}
\]

### Estado interno transversal no plano

O denominador não se anula. Como
\[
V_{L,T\parallel}(0)=-0.01540895093899672i,
\quad
V_{R,T\parallel}(0)=0,
\]
\[
V'_{R,T\parallel}(0)=-0.01040823881487545i,
\]
a contribuição começa linearmente:
\[
\boxed{\mathcal M_{T\parallel,\,e_{r,\parallel}}(y)
=-0.02001373734495811y+O(y^2).}
\]
Ela não pode cancelar o termo \(1/y\).

### Estado interno transversal fora do plano

Ambos os vértices se anulam para esta combinação de polarizações coplanares:
\[
V_{L,T\perp}=V_{R,T\perp}=0.
\]
A contribuição deste estado é nula.

**Conclusão para a polarização externa no plano:** somar os três estados internos não cancela a divergência \(1/y\) deste canal. Os estados transversais dão apenas uma contribuição regular (linear ou nula).

## 6. Polarização externa perpendicular ao plano

Quando \(e_r=e_{r,\perp}\), cada estado interno tem pelo menos um vértice nulo:
- para o estado interno L ou T no plano, o vértice esquerdo contém uma única polarização fora do plano e se anula;
- para o estado interno T fora do plano, o vértice direito contém uma única polarização fora do plano e se anula.

A razão é a estrutura tensorial do vértice cúbico: com todos os momentos no plano \(xy\), uma contração com exatamente uma polarização \(z\) não pode formar escalar não nulo. Portanto, neste canal e nesta configuração coplanar,
\[
\boxed{\mathcal M_{\lambda,\,e_{r,\perp}}=0
\quad (\lambda=L,T\parallel,T\perp).}
\]
Isto é uma regra de seleção deste canal, não uma afirmação sobre os canais cruzados ou a amplitude completa.

## 7. Verificação numérica independente

Foi usado cálculo em 50 dígitos com `mpmath`, a partir da expressão tensorial do vértice cúbico da Etapa 54. O verificador:
- calcula os vértices para as seis combinações de polarização externa/interna;
- diferencia numericamente com precisão arbitrária em \(y=0\);
- verifica os zeros e os coeficientes locais;
- confirma \(D_T(0)\ne0\);
- compara o coeficiente singular longitudinal com a Etapa 119.

A curva é representada até ordem \(y^2\), suficiente para os valores e primeiras derivadas usados nesta etapa. Não se afirma execução em GitHub Actions/CI.

## 8. Classificação e limites

**Demonstrado para este ponto, canal e parâmetros:** a contribuição longitudinal singular permanece para a polarização externa no plano após somar os três estados internos; o estado transversal interno no plano é \(O(y)\); o transversal fora do plano é nulo; para a polarização externa fora do plano, os três produtos de vértices se anulam neste canal.

**Em aberto:** canais cruzados, contato quártico, amplitudes com outras escolhas de estados externos, deformações não coplanares e soma física completa.

**Não afirmado:** divergência da amplitude total, ausência de cancelamento entre canais, universalidade ou originalidade do comportamento.

## 9. Próxima etapa

Construir os canais cruzados \((0,3)|(1,2)\) e \((0,1)|(2,3)\), com suas transferências, bases internas e denominadores próprios, para verificar se algum deles possui singularidade na mesma configuração. Depois, incluir o contato quártico e somar todos os diagramas antes de interpretar o limite físico.

## 10. Referências metodológicas

Mantêm-se as referências de amplitudes já registradas nas Etapas 113 e 119:
- S. Badger et al., “On-Shell Techniques for Tree-Level Amplitudes”, *Scattering Amplitudes in Quantum Field Theory*, LNP 1021 (2024), DOI: https://doi.org/10.1007/978-3-031-46987-9_2.
- A. Brandhuber, J. Plefka e G. Travaglini, “The SAGEX review on scattering amplitudes Chapter 1: Modern fundamentals of amplitudes”, *J. Phys. A* 55 (2022) 443002, DOI: https://doi.org/10.1088/1751-8121/ac8254.

São referências metodológicas, não uma auditoria bibliográfica exaustiva da EFT específica. Nenhuma reivindicação de originalidade é feita.
