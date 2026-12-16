# Generalização C1: pesos espectrais e correlações entre modos

**Estado:** identidade analítica para o tensor direcional proxy; extensão ao tensor de tensão físico ainda em aberto.

## 1. Tensor ponderado

Para direções unitárias \(\mathbf n_a\) e pesos positivos \(w_a\), defina \(p_a=w_a/\sum_b w_b\), com \(\sum_a p_a=1\), e
\[
Q_{ij}=\sum_a p_a\left(n_{ai}n_{aj}-\frac13\delta_{ij}\right),
\qquad R=\|Q\|_F.
\]
Introduzimos o número efetivo de modos
\[
N_{\rm ef}=\frac{1}{\sum_a p_a^2}
=\frac{(\sum_a w_a)^2}{\sum_a w_a^2}.
\]

## 2. Modos independentes e isotrópicos

Para cada direção uniforme em \(S^2\), \(A_a=\mathbf n_a\mathbf n_a^T-I/3\) satisfaz \(\mathbb E[A_a]=0\) e \(\mathbb E\|A_a\|_F^2=2/3\). A independência anula os termos cruzados:
\[
\mathbb E[R^2]
=\sum_a p_a^2\mathbb E\|A_a\|_F^2
=\frac23\sum_a p_a^2
=\boxed{\frac{2}{3N_{\rm ef}}}.
\]
Logo, o expoente de escala depende do crescimento de \(N_{\rm ef}\), não necessariamente do número bruto de modos. Para pesos aproximadamente iguais, \(N_{\rm ef}\simeq N\); para espectro concentrado, \(N_{\rm ef}\ll N\).

## 3. Correlações angulares

Sem assumir independência, mas mantendo marginais isotrópicas:
\[
\mathbb E[R^2]=\frac23\sum_a p_a^2
+2\sum_{a<b}p_ap_b c_{ab},
\qquad
c_{ab}=\mathbb E[(\mathbf n_a\cdot\mathbf n_b)^2]-\frac13.
\]
O termo \(c_{ab}\) mede a correlação quadrupolar entre as direções. Ele é zero para pares independentes isotrópicos, positivo para alinhamento e pode ser negativo para correlações preferencialmente ortogonais. Esta fórmula é uma identidade para o proxy e não pressupõe uma lei cosmológica.

## 4. Experimento numérico

Script: `verificadores/C1_pesos_correlacoes.py`; CI: `.github/workflows/C1-pesos-correlacoes.yml`.
- Caso A: 32 modos independentes com pesos geométricos \(w_a=0.72^a\); compara RMS com \(\sqrt{2/(3N_{ef})}\).
- Caso B: 32 contribuições organizadas em 16 pares de direções idênticas; compara com 16 direções independentes efetivas e com a previsão ingênua que contaria 32 modos independentes.
- Semente fixa 20261217; 5000 réplicas; tolerância de 3%.

## 5. Interpretação física e refutação

**DEMONSTRADO no proxy:** as fórmulas acima decorrem da álgebra do tensor e das hipóteses estatísticas indicadas.

**CONJECTURA física:** se os modos escalares do Espaço Nano-Oscilante tiverem pesos espectrais desiguais ou correlações quadrupolares persistentes, a anisotropia residual será governada por \(N_{ef}\) e pelos termos \(c_{ab}\), não pelo número bruto de modos.

**Consequência observável:** medir a razão entre a norma da parte sem traço e o traço do tensor de tensão médio em função do cutoff espectral, calculando simultaneamente \(N_{ef}\) e a matriz \(c_{ab}\).

**Refutação:** a hipótese de redução ao tensor ponderado falha se a tensão física incluir contribuições não decomponíveis em quadrupolos direcionais, termos de interação dominantes, ou correlações temporais/métricas que não sejam capturadas por \(c_{ab}\).

## 6. Limitações

Este teste não contém amplitudes de campo dinâmicas, derivadas temporais, potencial, expansão FLRW, vínculos de Einstein, renormalização ou backreaction. Não estabelece estabilidade cosmológica, gravidade emergente ou escala nanométrica. É uma generalização matemática controlada do benchmark C1, a ser confrontada depois com o tensor de tensão obtido de soluções de campo explícitas.
