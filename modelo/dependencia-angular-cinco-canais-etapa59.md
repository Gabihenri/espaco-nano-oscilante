# Etapa 59 — dependência angular em cinco canais

## 1. Objetivo e convenções

A partir do gerador simbólico de vértices da etapa 54, calculamos a dependência em (c=\cos\theta) para cinco amplitudes árvore. Não foram usadas amplitudes angulares pré-calculadas.

Benchmark:
\[
c_1=\frac12,\quad c_2=1,\quad \Lambda_{\rm EFT}^4=100b,
\quad Z=\frac9{10},
\]
\[
c_T^2=\frac{43}{45},\qquad c_L^2=\frac{13}{15},
\qquad p/k=c_T/c_L=\sqrt{1677}/39.
\]
Tomamos (b=k=1). Os momentos iniciais estão em (\pm\hat x); os finais físicos em (\pm\hat n), com
\[
\hat n=(\cos\theta,\sin\theta,0),\quad
\hat t=(-\sin\theta,\cos\theta,0).
\]
As polarizações transversais no plano acompanham (\hat t), as fora do plano são (\hat z), e as longitudinais acompanham (\pm\hat n). As pernas finais são cruzadas para dentro dos vértices.

## 2. Método para propagadores internos

Em cada canal (s,t,u), os três componentes cartesianas do vértice cúbico foram gerados. Para (Q\ne0), a soma dos modos internos foi feita por projetores:
\[
P_L=\frac{QQ^T}{Q^2},\qquad P_T=I-P_L,
\]
\[
\frac{P_L}{\Omega^2-c_L^2Q^2}
+\frac{P_T}{\Omega^2-c_T^2Q^2}.
\]
O canal (s), com (Q=0), foi tratado pela soma cartesiana degenerada, cujo denominador comum é (\Omega^2). Assim, não foi necessário escolher uma base transversal singular em (Q=0).

## 3. Cinco amplitudes angulares

Em unidades (k^4/b), o cálculo SymPy fornece:

\[
\boxed{\mathcal M_{TT_{zz}\to TT_{zz}}(c)
=\frac{8(50625c^2+136969)}{1279395}}
\]

\[
\boxed{\mathcal M_{TT_{yy}\to TT_{yy}}(c)
=\frac{8(222750c^4+476645c^2+238607)}{6396975}}
\]

\[
\boxed{\mathcal M_{TT_{zz}\to LL}(c)
=-\frac{8(61865505c^4+71243676c^2-133586405)}
{2132325(1677c^2-1681)}}
\]

\[
\boxed{\mathcal M_{TT_{yy}\to LL}(c)
=\frac{8(2993021138250c^8-3829980704745c^6
-10763907640543c^4+21066310928993c^2-9465468537603)}
{27720225(1677c^2-1681)^2}}
\]

\[
\boxed{\mathcal M_{LL\to LL}(c)
=\frac{14792(24750c^4+74045c^2+23447)}{1081088775}}
\]

## 4. Auditoria no ângulo de 90 graus

Em (c=0), as cinco expressões reproduzem exatamente as entradas correspondentes da matriz etapa 58:
\[
\begin{aligned}
M_{zz,zz}(0)&=1095752/1279395,\\
M_{yy,yy}(0)&=1908856/6396975,\\
M_{zz,L}(0)&=-5213128/17485065,\\
M_{yy,L}(0)&=-1155047336/1194812775,\\
M_{L,L}(0)&=346828024/1081088775.
\end{aligned}
\]
O verificador testa essas cinco identidades simbolicamente.

Os denominadores (1677c^2-1681) e seu quadrado não se anulam no intervalo físico (c\in[-1,1]), pois (1677c^2\le1677<1681). Logo essas expressões não apresentam polo real no intervalo angular físico.

## 5. Escopo e limitações

**Demonstrado:** cinco amplitudes árvore com dependência angular exata no benchmark, incluindo contato e trocas (s,t,u), com propagadores longitudinais/transversais internos e tratamento separado do canal (Q=0).

**Ainda não demonstrado:** matriz completa em todos os estados de polarização/helicidade, amplitudes mistas restantes, projeção em ondas parciais, normalização completa de estados idênticos e canais com velocidades distintas, ou unitariedade perturbativa. A base usada é uma base linear de polarizações dependente do plano de espalhamento; a projeção final deve tratar a rotação de polarização e a representação angular de forma consistente.

## 6. Próxima etapa

Completar a matriz angular incluindo estados transversais mistos e conversões adicionais. Só depois construir os elementos de ondas parciais, com convenções explícitas de Bose, fluxo e densidade de estados.
