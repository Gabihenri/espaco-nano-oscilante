# Etapa 148 — simetria de reflexão e paridade exata

## Resultado principal

Seja
\[
F(z)=\left.\frac{\partial}{\partial\theta}V(\theta,z)\right|_{\theta=0}.
\]
Na extensão analítica assinada
\[
y(z)=\frac{4z\sqrt{1+3z^2}}{1+7z^2},
\]
a construção satisfaz
\[
\boxed{V(\theta,-z)=-V(-\theta,z)}
\]
e, portanto,
\[
\boxed{F(-z)=F(z).}
\]
Assim, todos os coeficientes ímpares da série de Taylor de (F) em (z=0) são exatamente nulos, desde que (F) seja analítica nessa vizinhança.

## Demonstração

Considere a reflexão ortogonal
\[
R=\operatorname{diag}(1,-1,1),\qquad R^TR=I.
\]
As funções cinemáticas (t,x,S_0,R_0) dependem apenas de (z^2), enquanto (y) é ímpar. Como
\[
\dot S(z)=
\frac{bPS_0(z)y(z)}{aR_0(z)-b(Q-S_0(z)-x(z))},
\]
temos (dot S(-z)=-dot S(z)).

Escrevendo (s(z,\theta)=(S_0+\dot S\theta)\,\operatorname{Rot}(\theta)(x,y,0)), usa-se
\[
R\operatorname{Rot}(-\theta)=\operatorname{Rot}(\theta)R
\]
para obter
\[
s(-z,\theta)=R s(z,-\theta).
\]
Também (q(-z)=Rq(z)) e (p=Rp). Logo os três vetores de onda transformam-se por reflexão:
\[
p(-z,\theta)=Rp(z,-\theta),\quad
m_r(-z,\theta)=Rm_r(z,-\theta),\quad
q_i(-z,\theta)=Rq_i(z,-\theta).
\]
As energias são invariantes, pois dependem de normas e de quantidades pares em (z).

Para as polarizações, com (J(v_x,v_y)=(-v_y,v_x)), vale (JR=-RJ). Portanto:
\[
e_p(-z,\theta)=Re_p(z,-\theta),
\]
\[
e_{m_r}(-z,\theta)=-Re_{m_r}(z,-\theta),
\]
\[
e_i(-z,\theta)=Re_i(z,-\theta).
\]
Atribuímos os sinais (sigma_p=+1), (sigma_{m_r}=-1), (sigma_i=+1).

Na definição matricial
\[
A_j=i(k_je_j^T+e_jk_j^T),\qquad
D_{jk}=C_{jk}(e_je_k^T+e_ke_j^T),
\]
com (C_{jk}=\omega_j\omega_k-k_j\cdot k_k), a reflexão preserva (C_{jk}), e
\[
A_j\longmapsto \sigma_j R A_jR^T,\qquad
D_{jk}\longmapsto \sigma_j\sigma_k R D_{jk}R^T.
\]
Cada parcela do vértice é uma combinação de
\[
\operatorname{tr}(A_i)\operatorname{tr}(D_{jk})
\quad\text{e}\quad
\operatorname{tr}(A_iD_{jk}).
\]
Como (R^TR=I), os traços são invariantes por conjugação. O fator de sinal de cada parcela é
\[
\sigma_i\sigma_j\sigma_k
=\sigma_p\sigma_{m_r}\sigma_i=-1.
\]
Logo o vértice completo troca de sinal:
\[
V(\theta,-z)=-V(-\theta,z).
\]
Derivando em \(\theta\), o sinal adicional da regra da cadeia cancela o sinal negativo:
\[
F(-z)=F(z).
\]
A demonstração não depende de truncagem em série.

## Cuidado com o ramo da raiz

Para (z>0), a geometria física usa (y=\sqrt{1-x^2}). Mas
\[
\sqrt{1-x(z)^2}=|z|\frac{4\sqrt{1+3z^2}}{1+7z^2}.
\]
Essa expressão não é analítica em (z=0). A extensão analítica apropriada para uma série bilateral é a ramificação assinada
\[
y(z)=z\frac{4\sqrt{1+3z^2}}{1+7z^2}.
\]
Ela coincide com o ramo físico para (z>0). A série de Taylor deve ser calculada nessa extensão, não diretamente com a raiz não assinada.

## Verificação computacional independente

O novo script testa numericamente a identidade do vértice para valores positivos e negativos de (z), em dois valores de \(\theta\), verifica (F(-z)=F(z)) e calcula coeficientes até ordem oito com 80 dígitos. Os coeficientes ímpares até ordem sete ficam abaixo da tolerância numérica.

A execução numérica é uma checagem da implementação; a paridade decorre da demonstração algébrica acima.

## Classificação

- **Demonstrado:** identidade de reflexão do vértice e paridade exata de (F), sob as definições e a extensão analítica declaradas.
- **Demonstrado:** todos os coeficientes ímpares da série de Taylor de (F) são nulos, condicionado à analiticidade local.
- **Verificado numericamente:** identidade para amostras de (z,\theta), e coeficientes até ordem sete.
- **Ainda não obtido:** formas simbólicas fechadas de (c_4,c_6,c_8).

## Consequência para as etapas anteriores

Os valores (c_3\simeq0) e (c_5\simeq0) da Etapa 146 deixam de ser apenas coincidências numéricas: a simetria explica seu anulamento exato. Entretanto, o cálculo numérico original da Etapa 146 deve ser interpretado com a ressalva do ramo (|y|). O novo verificador explicita a extensão assinada e é a referência correta para Taylor bilateral.
