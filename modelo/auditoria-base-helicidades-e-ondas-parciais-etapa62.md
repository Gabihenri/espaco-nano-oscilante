# Etapa 62 — auditoria da base de helicidades e projeção em ondas parciais

## 1. Motivo da auditoria

A matriz da etapa 61 é uma matriz angular \(4\times4\) numa sub-base de polarizações lineares. Ela é recíproca, mas não é a matriz completa de canais de dois fônons. Projetá-la diretamente em ondas parciais e interpretar seus autovalores como teste de unitariedade seria prematuro.

Cada modo tem três polarizações: transversal \(T_+\), longitudinal \(L\equiv T_0\), transversal \(T_-\). Uma base ordenada de pares tem \(3\times3=9\) canais:
\[
(T_+,T_+),(T_+,T_0),(T_+,T_-),
(T_0,T_+),(T_0,T_0),(T_0,T_-),
(T_-,T_+),(T_-,T_0),(T_-,T_-).
\]
O verificador lista os canais e calcula \(\lambda=\lambda_1-\lambda_2\).

## 2. Relação com a base linear

Para cada direção de momento, o espaço de polarização é tridimensional: duas direções transversais e uma longitudinal. O produto tensorial contém nove estados ordenados. Na sub-base linear usada nas etapas 58–61, os estados TT simétricos foram:
\[
TT_{yy},\quad TT_{zz},\quad
TT_{yz}^{(+)}=\frac{TT_{yz}+TT_{zy}}{\sqrt2}.
\]
Juntamente com \(LL\), isso dá quatro estados.

Faltam cinco direções independentes na base ordenada linear:
\[
TT_{yz}^{(-)}=\frac{TT_{yz}-TT_{zy}}{\sqrt2},
\]
e os quatro canais mistos
\[
T_yL,\quad T_zL,\quad LT_y,\quad LT_z.
\]
A simetrização de Bose relaciona amplitudes sob troca das partículas e inversão dos momentos. Ela deve ser imposta no espaço angular completo; não justifica apagar canais sem derivar as relações e os setores de paridade orbital correspondentes.

## 3. Projeção helicoidal

Para uma amplitude em base helicoidal, definimos
\[
\lambda=\lambda_1-\lambda_2,\qquad
\lambda'=\lambda_3-\lambda_4.
\]
Uma convenção usual para a expansão é
\[
\mathcal M_{\lambda'\lambda}(\theta)
=16\pi\sum_{J\ge\max(|\lambda|,|\lambda'|)}
(2J+1)a^J_{\lambda'\lambda}
d^J_{\lambda\lambda'}(\theta),
\]
com a inversa
\[
a^J_{\lambda'\lambda}
=\frac{1}{32\pi}\int_{-1}^{1}d(\cos\theta)\,
d^J_{\lambda\lambda'}(\theta)
\mathcal M_{\lambda'\lambda}(\theta).
\]
Esses fatores correspondem à convenção acima; outras normalizações de estados e de amplitude podem deslocar fatores globais. \(d^J_{mm'}\) são as matrizes pequenas de Wigner.

A matriz das etapas 59–61 está em polarizações lineares dependentes do plano de espalhamento. Antes da projeção, precisamos construir as matrizes de mudança de base \(U_{\rm in/out}(\theta)\) e transformar:
\[
\mathcal M^{(h)}(\theta)
=U_{\rm out}^{\dagger}(\theta)
\mathcal M^{(\mathrm{lin})}(\theta)
U_{\rm in}(\theta).
\]
Como a matriz linear disponível não contém os nove canais, esta transformação completa ainda não pode ser realizada.

## 4. Velocidades distintas e espaço de fase

Para dispersões lineares \(E_a=c_a p\), \(E_b=c_b p\), o fator radial de espaço de fase de dois corpos tem dependência:
\[
\rho_{ab}\propto
\frac{p^2}{E_aE_b(c_a+c_b)}
=\frac{1}{c_ac_b(c_a+c_b)}.
\]
Em particular, para velocidades iguais:
\[
\rho_{aa}\propto\frac{1}{2c_a^3}.
\]
Os fatores globais, convenções relativísticas de normalização e fatores \(1/2!\) de estados idênticos devem ser tratados de modo uniforme. O peso \(c^{-3}\) usado anteriormente capta a dependência para pares de velocidade igual, mas não basta para os canais mistos \(TL\).

Na formulação multicanal, a matriz de ondas parciais deve ser ponderada pelos fatores de espaço de fase. Uma forma simétrica é usar \(\rho^{1/2}a^J\rho^{1/2}\), depois de fixar a normalização exata dos estados e a convenção de unitariedade.

## 5. Resultado da etapa

**Demonstrado nesta auditoria:**
- existem nove canais ordenados de pares de polarização;
- a base \(4\times4\) da etapa 61 omite cinco direções independentes da base linear ordenada;
- os índices helicoidais são \(\lambda_1-\lambda_2\);
- para velocidades distintas, o peso radial depende de \(1/[c_ac_b(c_a+c_b)]\), e não apenas de \(c^{-3}\).

**Ainda em aberto:**
- construir \(U_{\rm in/out}\) com convenções contínuas de fase;
- calcular amplitudes para \(TT_{yz}^{(-)}\), \(TL\) e \(LT\);
- impor Bose e paridade em cada setor \(J\);
- projetar todos os canais com \(d^J_{mm'}\);
- fixar fatores de fluxo e estados idênticos antes de qualquer teste de unitariedade.

## 6. Próxima etapa

Calcular os cinco setores ausentes diretamente do gerador de vértices, verificar reciprocidade e relações de Bose, e só então construir a matriz helicoidal completa para projeção em ondas parciais.
