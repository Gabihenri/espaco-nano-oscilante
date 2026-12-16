# Avaliação numérica da Hessiana truncada QQQ + hQQ — Etapa 254

## 1. Pergunta e escopo

A Etapa 253 construiu a Hessiana simbólica de uma truncagem que reúne a ação cúbica escalar \(QQQ\) e o vértice tensor–escalar–escalar \(hQQ\). Aqui avaliamos essa matriz em uma configuração planar concreta, usando os coeficientes geométricos explícitos da Etapa 245.

O resultado é um teste quantitativo de uma truncagem finita. Não é a Hessiana da teoria cosmológica completa e não deve ser interpretado como prova de estabilidade não linear global.

## 2. Tríade e normalização real

Escolhemos:
\[
\mathbf p=(2,0,0),\quad
\mathbf q=(0,1,0),\quad
\mathbf r=(-2,-1,0),\quad
\mathbf g=\mathbf p+\mathbf q=-\mathbf r.
\]
Logo:
\[
p^2=4,\quad q^2=1,\quad r^2=g^2=5,
\]
\[
\mathbf p\cdot\mathbf q=0,\quad
\mathbf p\cdot\mathbf r=-4,\quad
\mathbf q\cdot\mathbf r=-1.
\]
A tríade é não colinear e satisfaz \(p+q+r=0\). O modo tensorial \(h_g\) e o modo escalar \(Q_r\) têm o mesmo módulo de onda, mas são coordenadas independentes; o tensor absorve o momento \(\mathbf g=\mathbf p+\mathbf q\).

Para tornar explícita a realidade de Fourier, usamos modos reais ortonormais
\[
f_{\mathbf k}(\mathbf x)=\sqrt2\cos(\mathbf k\cdot\mathbf x),
\qquad \langle f_{\mathbf k}^2\rangle=1.
\]
Para a tríade não degenerada:
\[
\langle f_p f_q f_r\rangle
=\langle f_g f_p f_q\rangle=\frac1{\sqrt2}.
\]
Esse fator comum multiplica os dois vértices cúbicos. Assim, a Hessiana livre conserva exatamente a normalização modal da Etapa 252.

## 3. Fundo e amplitudes

Usamos o fundo da Etapa 196 em \(t=0\), com
\[
H_c=0.3,\quad H_0=0.2,\quad T=\kappa=a_0=1.
\]
Então:
\[
a=1,\quad H=0.3,\quad
\dot{\bar\phi}=\sqrt{2/5},
\]
\[
V=0.07,\quad
V_\phi=-\frac{0.36}{\sqrt{2/5}},\quad
V_{\phi\phi}=1.6,\quad
V_{\phi\phi\phi}=\frac{0.9}{\sqrt{2/5}}.
\]
As restrições lineares são aplicadas em cada modo:
\[
A_k=\frac{\kappa\dot{\bar\phi}}{2H},\quad
K_k=\frac{\kappa a^2}{2Hk^2},\quad
W_k=V_\phi+\frac{\kappa V\dot{\bar\phi}}H,
\]
\[
\alpha_k=A_kQ_k,\qquad
\chi_k=K_k(\dot{\bar\phi}\dot Q_k+W_kQ_k).
\]
As amplitudes avaliadas são:
\[
Q_p=0.020,\quad Q_q=-0.015,\quad Q_r=0.010,\quad h_g=0.008.
\]
A Hessiana cúbica neste truncamento depende das amplitudes de campo; as velocidades não precisam ser fixadas para essa avaliação.

## 4. Coeficientes do canal tensorial

Os dois ordenamentos \((p,q)\) e \((q,p)\) foram reconstruídos pelas contrações ADM da Etapa 245. Em \(t=0\):
\[
m_{pq}=m_{qp}=\frac{\sqrt2}{5}\dot{\bar\phi}
\approx0.1788854382,
\]
\[
g_{1,pq}=g_{1,qp}=-\frac{2\sqrt2}{5}H
\approx-0.1697056275,
\]
\[
g_{2,pq}=-\frac{\sqrt2}{10}\approx-0.1414213562,
\qquad
g_{2,qp}=-\frac{2\sqrt2}{5}\approx-0.5656854249,
\]
\[
b_{pq}=b_{qp}=-\frac{\sqrt2}{10}\approx-0.1414213562.
\]
Os dois canais permanecem separados até a soma. Não foi introduzido fator adicional por troca de slots; o fator \(1/\sqrt2\) decorre exclusivamente da projeção real normalizada da tríade.

## 5. Hessiana calculada

Na base
\[
\mathbf v=(\dot Q_p,\dot Q_q,\dot Q_r,\dot h_g),
\]
o bloco livre é
\[
W^{(2)}=\operatorname{diag}(1,1,1,1/16).
\]
A contribuição escalar cúbica avaliada, antes do fator comum \(1/\sqrt2\), é
\[
W_{QQQ}^{(3)}\approx
\begin{pmatrix}
0&-0.0199106371&0.0154600241\\
-0.0199106371&0&-0.0192079088\\
0.0154600241&-0.0192079088&0
\end{pmatrix}.
\]
A contribuição tensor–escalar, na base de quatro velocidades, é
\[
W_{hQQ}^{(3)}\approx
\begin{pmatrix}
0&-0.0015713484&0&0.0005892557\\
-0.0015713484&0&0&-0.0031426968\\
0&0&0&0\\
0.0005892557&-0.0031426968&0&0
\end{pmatrix}.
\]
Portanto:
\[
W_{\rm trunc}=W^{(2)}
+\frac1{\sqrt2}\left(W_{QQQ}^{(3)}+W_{hQQ}^{(3)}\right),
\]
e numericamente:
\[
\boxed{
W_{\rm trunc}\approx
\begin{pmatrix}
1&-0.0151900576&0.0109318879&0.0004166667\\
-0.0151900576&1&-0.0135820425&-0.0022222222\\
0.0109318879&-0.0135820425&1&0\\
0.0004166667&-0.0022222222&0&0.0625
\end{pmatrix}.
}
\]
Os autovalores são:
\[
\lambda(W_{\rm trunc})\approx
(0.0624945765,\;0.9842333026,\;0.9892243636,\;1.0265477573),
\]
e
\[
\det W_{\rm trunc}\approx6.2461778773\times10^{-2}.
\]
Assim, **neste ponto específico da truncagem**, a matriz é positiva definida.

## 6. Sensibilidade ao longo de um raio de amplitudes

Escalamos simultaneamente as quatro amplitudes de campo por \(\lambda\), mantendo a geometria e o fundo:
\[
(Q_p,Q_q,Q_r,h_g)\mapsto
\lambda(Q_p,Q_q,Q_r,h_g).
\]
O menor autovalor encontrado foi:

| \(\lambda\) | Menor autovalor |
|---:|---:|
| 0 | 0.0625000000 |
| 0.5 | 0.0624986407 |
| 1 | 0.0624945765 |
| 2 | 0.0624784010 |

A matriz permanece positiva ao longo desse raio amostrado. Isso não demonstra positividade para todas as amplitudes, geometrias, polarizações ou modos; tampouco a extrapolação para amplitudes grandes pertence ao regime perturbativo controlado.

## 7. Classificação

**Demonstrado numericamente nesta truncagem:** a construção dos dois blocos a partir das expressões anteriores; simetria da Hessiana; recuperação do bloco livre; positividade definida no ponto de amplitudes escolhido; positividade nos quatro valores amostrados de \(\lambda\).

**Não demonstrado:** positividade global da Hessiana interagente; estabilidade não linear; ausência de degenerescências para outras tríades ou polarizações; equivalência após todas as integrações por partes e fronteiras; soma completa sobre modos conjugados e rede de Fourier; inclusão dos vértices \(Qhh\), \(hhh\) e demais setores necessários à dinâmica conjunta.

**Conclusão restrita:** a interação \(QQQ+hQQ\), nessa tríade de \(90^\circ\), nesse fundo e nas amplitudes testadas, não destrói a positividade cinética do bloco livre. Não se infere daí uma propriedade global do Espaço Nano-Oscilante nem compatibilidade FLRW completa.

## 8. Reprodução

\`python verificadores/avaliacao-hessiana-truncada-QQQ-hQQ-etapa254.py\`.
