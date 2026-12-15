# Dependência angular da amplitude \(TT\to TT\) — etapa 48

## 1. Escopo

Continuamos a EFT local de sólidos:
\[
F=-\frac12 I_1+\frac{c_1}{\Lambda_{\rm EFT}^4}I_1^2+
\frac{c_2}{\Lambda_{\rm EFT}^4}I_2,
\]
no fundo local \(B_0=b\mathbf1\), com gravidade dinâmica e expansão cosmológica congeladas durante o espalhamento.

Benchmark:
\[
c_1=\frac12,\quad c_2=1,\quad \Lambda_{\rm EFT}^4=100b,
\quad Z=\frac9{10},
\]
\[
c_T^2=\frac{43}{45},\qquad c_L^2=\frac{13}{15}.
\]
A análise é árvore, sem loops nem operadores com derivadas superiores.

## 2. Cinemática angular e polarizações

No centro de massa:
\[
\mathbf k_1=k(1,0,0),\quad \mathbf k_2=-\mathbf k_1,
\]
\[
\mathbf k_3=k(\cos\theta,\sin\theta,0),\quad
\mathbf k_4=-\mathbf k_3.
\]
As quatro polarizações são mantidas em
\[
\mathbf e_1=\mathbf e_2=\mathbf e_3=\mathbf e_4=\hat z.
\]
Como todos os momentos espaciais permanecem no plano \(xy\), essa escolha é transversal para todo \(\theta\). As energias externas são \(\omega=c_Tk\).

Defina
\[
c=\cos\theta,\quad A=2c_1c_T^2+c_2,\quad B=2c_1+c_2.
\]

## 3. Contato angular

Para pernas todas entrando, os produtos cinemáticos são:
\[
s_{12}=s_{34}=(1+c_T^2)k^2,
\]
\[
s_{13}=s_{24}=(c-c_T^2)k^2,\quad
s_{14}=s_{23}=-(c+c_T^2)k^2.
\]
Usando o vértice quártico da etapa 46:
\[
\boxed{
\mathcal M_{\rm contato}(c)=
\frac{8(c_1+c_2)}{\Lambda_{\rm EFT}^4Z^2}
k^4[(1+c_T^2)^2+2(c^2+c_T^4)].
}
\]
No benchmark:
\[
\boxed{
\frac{b\,\mathcal M_{\rm contato}}{k^4}
=\frac{8(675c^2+1907)}{18225}.
}
\]

## 4. Trocas longitudinais angulares

O vértice cúbico completo é o da etapa 47. Para um par externo transversal \(a,b\), com polarizações \(\hat z\), a corrente interna é
\[
J_I=\frac{iq_{\rm phys}}{\Lambda_{\rm EFT}^4Z^{3/2}}
[8c_1s_{ab}Q_I+4c_2(s_{bi}k_{aI}+s_{ai}k_{bI})].
\]
Para o canal \(t\), \(\mathbf Q_t=\mathbf k_1-\mathbf k_3\), \(\Omega_t=0\), e
\[
|\mathbf Q_t|^2=2k^2(1-c).
\]
A corrente fica paralela a \(\mathbf Q_t\):
\[
J_t\propto[A-Bc]\,\mathbf Q_t.
\]
O propagador transversal não contribui; o longitudinal tem denominador
\[
D_{L,t}=-2c_L^2k^2(1-c).
\]
O fator \(|\mathbf Q_t|^2\) do produto das correntes cancela o fator \(1-c\) do denominador. Para \(c\ne1\), o resultado é
\[
\boxed{
\mathcal M_t(c)=
\frac{16b}{\Lambda_{\rm EFT}^8Z^3c_L^2}
(A-Bc)^2k^4.
}
\]
Para o canal \(u\), substitui-se \(c\mapsto-c\):
\[
\boxed{
\mathcal M_u(c)=
\frac{16b}{\Lambda_{\rm EFT}^8Z^3c_L^2}
(A+Bc)^2k^4.
}
\]
O canal \(s\) tem momento espacial interno nulo e corrente nula nesta configuração; portanto \(\mathcal M_s=0\).

O limite \(c\to\pm1\) das expressões cruzadas é finito, mas o modo interno tem momento espacial nulo exatamente no ponto colinear. Nesses pontos, o projetor longitudinal isolado não está definido; os valores apresentados são limites de ângulos não colineares, não uma prescrição independente para o modo homogêneo.

## 5. Amplitude total no benchmark

No ponto escolhido:
\[
A=\frac{88}{45},\qquad B=2.
\]
Assim:
\[
\boxed{
\frac{b\,\mathcal M_t}{k^4}
=\frac{32(45c-44)^2}{6396975},
}
\]
\[
\boxed{
\frac{b\,\mathcal M_u}{k^4}
=\frac{32(45c+44)^2}{6396975}.
}
\]
Somando:
\[
\boxed{
\frac{b\,\mathcal M_{\rm troca}}{k^4}
=\frac{64(2025c^2+1936)}{6396975}.
}
\]
A amplitude árvore completa para essa família de polarizações é:
\[
\boxed{
\frac{b\,\mathcal M_{\rm total}(c)}{k^4}
=\frac{8(50625c^2+136969)}{1279395}.
}
\]

## 6. Consequências quantitativas

A amplitude é par em \(c=\cos\theta\), como esperado pela simetria de troca \(t\leftrightarrow u\). É mínima em \(c=0\), isto é, \(\theta=90^\circ\), e cresce monotonamente com \(c^2\).

| Ângulo | Contato \(b\mathcal M_c/k^4\) | Trocas \(b\mathcal M_e/k^4\) | Total |
|---:|---:|---:|---:|
| \(90^\circ\) | 0,837092 | 0,019369 | 0,856461 |
| \(0^\circ\) ou \(180^\circ\), limite | 1,133388 | 0,039629 | 1,173017 |

A fração troca/contato varia de aproximadamente \(2,31386\%\) a \(3,49648\%\) no intervalo angular. Portanto, as trocas não dominam o contato neste canal, mas também não podem ser omitidas em uma análise quantitativa.

## 7. O que este resultado não prova

A amplitude acima é uma única entrada diagonal da matriz de espalhamento, para quatro polarizações transversais específicas e um plano de espalhamento. Ela não fornece:
- amplitudes \(LL\to LL\), \(LT\to LT\) ou conversões \(TT\leftrightarrow LL\);
- a matriz completa em espaço de polarizações;
- uma decomposição em ondas parciais já normalizada para as velocidades distintas;
- unitariedade perturbativa, cutoff físico ou controle de loops;
- estabilidade cosmológica com gravidade dinâmica.

A análise angular de uma única polarização não é suficiente para declarar o maior autovalor de espalhamento.

## 8. Próxima etapa

Construir a matriz de amplitudes \(2\to2\) para estados longitudinais e transversais no centro de massa, começando por \(LL\to LL\) e \(TT\to LL\). A matriz completa, com fatores de fluxo e densidade de estados apropriados a \(c_L\ne c_T\), é o objeto necessário para uma análise de unitariedade.
