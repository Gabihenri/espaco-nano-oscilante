# Reconstrução da base quadrática comum escalar–tensorial — Etapa 252

## 1. Objetivo e escolha de parametrização

Esta etapa constrói uma base quadrática de referência para os graus físicos \(Q\) e \(h_g\), no mesmo gauge espacialmente plano usado nas Etapas 191, 196 e 200. Não se combina a ação da parametrização por pullback \(h_{ij}=a^2J^TJ\) da Etapa 38: aquela parametrização descreve variáveis espaciais de deslocamento e tem uma questão de compatibilidade de gauge explicitamente pendente; não é a mesma base de perturbações \((Q,\gamma_{ij})\).

Usamos:
\[
\gamma_{ij}=\frac12e_{ij}h_g,\qquad
e_{ij}e_{ij}=1,\quad k_i e_{ij}=0,\quad e_{ii}=0.
\]
A normalização é por uma coordenada modal real; o mesmo volume espacial e a mesma convenção de projeção devem ser aplicados aos setores escalar e tensorial. Fatores de caixa, média cossenoidal e pares conjugados não são reintroduzidos de modo independente.

## 2. Setor escalar quadrático

Da Etapa 191:
\[
S_Q^{(2)}=\frac12\int dt\,d^3x\,a^3
\left[\dot Q^2-\frac{(\nabla Q)^2}{a^2}-M_Q^2Q^2\right],
\]
\[
M_Q^2=V_{,\phi\phi}
-\frac{\kappa}{a^3}\frac{d}{dt}
\left(\frac{a^3\dot{\bar\phi}^{\,2}}H\right).
\]
Para um modo de número de onda \(k\), a frequência efetiva é
\[
\Omega_Q^2=\frac{k^2}{a^2}+M_Q^2.
\]
A ação escalar não contém fantasma cinético no regime em que a redução linear foi derivada; \(M_Q^2<0\) em certos intervalos continua permitindo crescimento taquiônico de modos longos.

## 3. Setor tensorial quadrático

A normalização da Etapa 191 é
\[
S_T^{(2)}=\frac1{8\kappa}\int dt\,d^3x\,a^3
\left[\dot\gamma_{ij}\dot\gamma_{ij}
-\frac{\partial_\ell\gamma_{ij}\partial_\ell\gamma_{ij}}{a^2}\right].
\]
Com \(\gamma_{ij}=e_{ij}h_g/2\) e \(e_{ij}e_{ij}=1\):
\[
\boxed{
S_{h_g}^{(2)}=\frac1{32\kappa}\int dt\,d^3x\,a^3
\left[\dot h_g^2-\frac{k^2}{a^2}h_g^2\right].
}
\]
A equação livre é \(\ddot h_g+3H\dot h_g+(k^2/a^2)h_g=0\), consistente com as Etapas 192 e 200.

## 4. Bloco quadrático conjunto e Hessiano de velocidades

Para uma coordenada modal real:
\[
L^{(2)}_{\rm comum}
=\frac{a^3}{2}\dot Q^2
-\frac{a^3}{2}\Omega_Q^2Q^2
+\frac{a^3}{32\kappa}\dot h_g^2
-\frac{a^3}{32\kappa}\frac{k^2}{a^2}h_g^2.
\]
Na base de velocidades \((\dot Q,\dot h_g)\), a Hessiana é
\[
\boxed{
W^{(2)}=
\begin{pmatrix}
a^3&0\\
0& a^3/(16\kappa)
\end{pmatrix}.
}
\]
Para \(a>0\) e \(\kappa>0\), os dois autovalores são positivos. Não há mistura cinética escalar–tensorial na ação quadrática de GR com escalar canônico e fundo isotrópico, nessa base.

## 5. Relação com os vértices cúbicos

A Etapa 200 fornece o funcional \(hQQ\), e as Etapas 244–251 organizaram sua contribuição modal como \(h_gA+B\dot h_g\). Esses termos são cúbicos: sua Hessiana de velocidades é linear nas amplitudes de perturbação. Eles corrigem a matriz acima em ordem de campo, mas não alteram a Hessiana do vácuo \(Q=h_g=0\).

A Etapa 250 encontrou, para o funcional modal restrito de dois slots, os elementos mistos:
\[
W_{Q_pQ_q}^{(3)}
=h_g(g_{21}+g_{22})K_pK_q\dot{\bar\phi}^{\,2},
\]
\[
W_{Q_ph}^{(3)}=b_2A_qQ_qK_p\dot{\bar\phi},\qquad
W_{Q_qh}^{(3)}=b_1A_pQ_pK_q\dot{\bar\phi}.
\]
Eles devem ser somados ao bloco quadrático somente depois de fixar a mesma normalização modal e a soma de Fourier. Não podem ser interpretados isoladamente como Hessiana física total.

## 6. Limite decisivo: o Hessiano total ainda não foi obtido

A ação cúbica escalar da Etapa 196 contém termos com \(\dot Q\), \(\dot\chi\) implicitamente após substituição das restrições e produtos escalares. A ação \(hQQ\) da Etapa 200 acrescenta outras entradas. Para o Hessiano total em uma truncagem consistente ainda faltam:
- projetar a ação escalar cúbica completa na mesma base de modos reais;
- somar os canais ordenados e conjugados sem duplicar a medida;
- incluir todos os vértices cúbicos relevantes à truncagem, e justificar a exclusão dos setores \(Qhh\) e \(hhh\) se a pergunta for a dinâmica conjunta completa;
- decidir se lapse e shift são eliminados antes da Hessiana ou mantidos como variáveis auxiliares, mantendo a mesma ordem de perturbação;
- conferir fronteiras e termos proporcionais às restrições sob a mesma convenção.

A Hessiana \(W^{(2)}\) é, portanto, a Hessiana livre de referência, não uma prova de não degenerescência do sistema interagente em amplitudes finitas.

## 7. Classificação

**Demonstrado:** normalização do setor escalar e tensorial quadrático na base espacialmente plana; conversão de \(\gamma_{ij}\) para \(h_g\); Hessiana livre diagonal e positiva para \(a,\kappa>0\); equações livres com \(c_s^2=c_T^2=1\).

**Não demonstrado:** Hessiana interagente completa; estabilidade não linear; positividade global em amplitudes finitas; ausência de degenerescências após incluir restrições e todos os vértices; compatibilidade FLRW global da hipótese Espaço Nano-Oscilante.

**Em aberto:** construir a Hessiana reduzida interagente com todos os setores e a medida Fourier consistente.

## 8. Verificação

Executar:
\`python verificadores/base-quadratica-comum-Q-h-etapa252.py\`.
