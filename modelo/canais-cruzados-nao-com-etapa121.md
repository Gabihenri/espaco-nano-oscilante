# Etapa 121 — canais cruzados no ponto não-COM

## 1. Estado inicial e escopo

Branch \`main\`; HEAD inicial verificado: \`d174ea98c85e4c774847e02de9990614b4ea65cb\`. Foram relidas as Etapas 119 e 120, o gerador de vértices cúbicos da Etapa 54 e os verificadores associados.

Objetivo: calcular os dois canais cruzados \`(0,3)|(1,2)\` e \`(0,1)|(2,3)\` na mesma configuração não-COM, com as três polarizações internas físicas. Não se calcula nesta etapa o contato quártico.

## 2. Cinemática e convenções

Mantemos
\[
a=\frac1{\sqrt3},\quad b=\frac45,\quad P=1,\quad Q_0=\frac7{10},
\]
\[
p=(-P,0,0),\quad q=(Q_0,0,0),\quad
s=(t(y),y,0),\quad r=(-(P-Q_0+t(y)),-y,0).
\]
A conservação de energia é
\[
b\sqrt{(P-Q_0+t)^2+y^2}
+a\sqrt{t^2+y^2}=a(P+Q_0).
\]
No ponto:
\[
t_0=0.5383492305545692061346892896\ldots,
\quad
t_2=-0.735724932935925\ldots,
\]
\[
t(y)=t_0+t_2y^2+O(y^4).
\]
Todas as pernas entram nos vértices:
\[
(k_0,k_1,k_2,k_3)=(p,q,-r,-s).
\]
As polarizações externas são \(L(p),L(q),T(r),L(s)\), com \(T(r)\) no plano \(xy\) ou ao longo de \(z\).

Para uma partição \((i,j)|(k,l)\), definimos sem ambiguidade
\[
\mathbf Q_{ij}=-(\mathbf k_i+\mathbf k_j),\qquad
\Omega_{ij}=-(\omega_i+\omega_j).
\]
O vértice esquerdo recebe \((k_i,k_j,(Q_{ij},\Omega_{ij}))\); o direito recebe as pernas complementares e \((-Q_{ij},-\Omega_{ij})\). A base interna é
\[
e_L=\frac{\mathbf Q}{|\mathbf Q|},\quad
e_{T\parallel}=\frac{(-Q_y,Q_x,0)}{|\mathbf Q|},\quad
e_{T\perp}=(0,0,1).
\]
Os denominadores são
\[
D_L=\Omega^2-a^2|\mathbf Q|^2,\qquad
D_T=\Omega^2-b^2|\mathbf Q|^2.
\]
A amplitude de cada estado interno segue a convenção anterior:
\[
\mathcal M_\lambda=-\frac{V_{L,\lambda}V_{R,\lambda}}{D_\lambda}.
\]

## 3. Denominadores dos canais cruzados

### Canal \((0,3)|(1,2)\)

No ponto \(y=0\):
\[
\mathbf Q_{03}=(P+t_0,0,0),\qquad
\Omega_{03}=a(t_0-P).
\]
Logo,
\[
D_L(0)=-0.717798974072758942\ldots,
\]
\[
D_T(0)=-1.44353126965142838\ldots.
\]

### Canal \((0,1)|(2,3)\)

Aqui a transferência é constante:
\[
\mathbf Q_{01}=-(p+q)=(P-Q_0,0,0),
\qquad \Omega_{01}=-a(P+Q_0).
\]
Portanto,
\[
D_L(0)=\frac{14}{15}=0.933333333333333333\ldots,
\]
\[
D_T(0)=0.905733333333333333\ldots.
\]

**Conclusão:** nenhum dos denominadores dos canais cruzados se anula no ponto. Os seis valores (dois canais, modos L/T e duas polarizações transversais com a mesma dispersão T) são estritamente diferentes de zero. Não há singularidade de propagador nesses canais nesta configuração.

## 4. Numeradores e amplitudes — polarização externa no plano

O vértice foi calculado diretamente pela expressão tensorial cúbica da Etapa 54. Para cada estado, definimos
\[
N_\lambda(y)=-V_{L,\lambda}(y)V_{R,\lambda}(y).
\]
Os resultados de primeira ordem são:

| Canal | Estado interno | \(D_\lambda(0)\) | \(N'_\lambda(0)\) | \(\lim_{y\to0}\mathcal M_\lambda/y\) |
|---|---|---:|---:|---:|
| \((0,3)|(1,2)\) | L | \(-0.7177989741\) | \(-0.01018489349345\) | \(+0.01418906109000\) |
| \((0,3)|(1,2)\) | T no plano | \(-1.4435312697\) | \(+0.0004775533608484\) | \(-0.0003308230108266\) |
| \((0,3)|(1,2)\) | T fora do plano | \(-1.4435312697\) | \(0\) | \(0\) |
| \((0,1)|(2,3)\) | L | \(+0.9333333333\) | \(+0.003018565592723\) | \(+0.003234177420775\) |
| \((0,1)|(2,3)\) | T no plano | \(+0.9057333333\) | \(0\) | \(0\) |
| \((0,1)|(2,3)\) | T fora do plano | \(+0.9057333333\) | \(0\) | \(0\) |

Assim, as contribuições não nulas começam linearmente:
\[
\mathcal M_{03,L}(y)=0.0141890610899961\,y+O(y^2),
\]
\[
\mathcal M_{03,T\parallel}(y)
=-0.0003308230108266\,y+O(y^2),
\]
\[
\mathcal M_{01,L}(y)=0.0032341774207751\,y+O(y^2).
\]
As demais contribuições são nulas por regra de seleção nesta geometria coplanar.

Em particular, **os dois canais cruzados são regulares e tendem a zero** para a polarização externa transversal no plano. Não podem cancelar o termo \(1/y\) do canal \((0,2)|(1,3)\), encontrado nas Etapas 119–120.

## 5. Polarização externa perpendicular ao plano

Com \(e_r=(0,0,1)\), cada partição tem pelo menos um vértice contendo exatamente uma polarização perpendicular ao plano dos momentos. Como os momentos e as demais polarizações estão em \(xy\), a contração escalar cúbica se anula nesse vértice.

Consequentemente,
\[
V_{L,\lambda}V_{R,\lambda}=0
\]
para os três estados internos em cada um dos dois canais cruzados. O resultado é uma regra de seleção da configuração coplanar e das polarizações escolhidas, não uma afirmação sobre cinemática não coplanar ou amplitude geral.

## 6. Verificação independente

O arquivo \`verificadores/verificar_canais_cruzados_nao_com_etapa121.py\`:
- calcula os vértices a partir da expressão tensorial cúbica da Etapa 54;
- constrói separadamente as duas partições e seus momentos/frequências internos;
- verifica os seis denominadores não nulos;
- diferencia os numeradores em \(y=0\) com 50 dígitos;
- testa as regras de seleção para as polarizações fora do plano;
- resolve também a equação de conservação de energia sem truncar \(t(y)\), em dois valores pequenos de \(y\), e confirma os coeficientes-limite de \(\mathcal M/y\).

A confirmação numérica com a curva on-shell resolvida diretamente concorda com os coeficientes locais. Não se afirma execução em GitHub Actions/CI.

## 7. Classificação e limites

**Demonstrado numericamente com alta precisão para os parâmetros, ponto, canais e polarizações declarados:** os denominadores cruzados são não nulos; as contribuições não nulas são \(O(y)\); os outros estados são anulados por regras de seleção; a polarização externa perpendicular ao plano zera ambos os canais.

**Implicação restrita:** os canais cruzados não cancelam a divergência \(1/y\) do canal \((0,2)|(1,3)\) nesta escolha de polarização externa no plano.

**Em aberto:** o contato quártico, a soma explícita de todos os diagramas de árvore, outras polarizações externas, deformações não coplanares e a análise em uma vizinhança cinemática mais geral.

**Não afirmado:** divergência universal, polo físico simples, resultado fora desta configuração ou originalidade.

## 8. Literatura metodológica

Mantêm-se as referências metodológicas de amplitudes já consultadas:
- S. Badger et al., “On-Shell Techniques for Tree-Level Amplitudes”, *Scattering Amplitudes in Quantum Field Theory*, LNP 1021 (2024), DOI: https://doi.org/10.1007/978-3-031-46987-9_2.
- A. Brandhuber, J. Plefka e G. Travaglini, “The SAGEX review on scattering amplitudes Chapter 1: Modern fundamentals of amplitudes”, *J. Phys. A* 55 (2022) 443002, DOI: https://doi.org/10.1088/1751-8121/ac8254.

Essas fontes dão contexto metodológico para canais de troca e fatorização; não constituem auditoria bibliográfica exaustiva da EFT específica. Nenhuma reivindicação de originalidade é feita.

## 9. Próxima etapa

Calcular o vértice quártico de contato diretamente do gerador da Etapa 54, na mesma configuração e polarizações. Em seguida, somar contato e os três canais de troca, explicitando a amplitude de árvore e o coeficiente líder no limite \(y\to0\).
