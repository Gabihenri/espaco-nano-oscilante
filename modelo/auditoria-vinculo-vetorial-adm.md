# Auditoria independente do setor vetorial: vínculo ADM e limites

**Etapa 22 — confronto entre ação reduzida e vínculo de momento de Einstein.**

## 1. Convenções ADM

Usamos
\[
ds^2=a^2\left[-d\eta^2+\delta_{ij}(dx^i+S^i d\eta)(dx^j+S^j d\eta)\right],
\quad \partial_iS_i=0,
\]
e
\[
\chi^I=q(x^I+\pi^I),\quad \partial_i\pi_i=0.
\]
A normalização é \(M_{\rm Pl}^2=(8\pi G)^{-1}\). Consideramos modos com \(k\ne0\).

O vínculo ADM de momento é
\[
D_j(K^j{}_i-\delta^j{}_iK)=8\pi G\,j_i,
\]
com \(j_i\) definido relativamente ao normal unitário e à convenção de sinal de \(K_{ij}\). Para evitar uma ambiguidade artificial de sinal, fixamos a convenção de curvatura extrínseca compatível com a parametrização \(dx^i+S^id\eta\) e com a ação quadrática abaixo.

## 2. Restrição vetorial

A parte vetorial de \(K^i{}_j\), na ordem linear, é proporcional a
\[
\delta K^i{}_j=-\frac{1}{2a}
(\partial^iS_j+\partial_jS^i).
\]
Como \(S_i\) é transversal, o vínculo de momento reduz, no espaço de Fourier, a uma relação algébrica entre o shift e o momento transversal da matéria. Na normalização da ação, essa relação é
\[
\boxed{
\left(q^2+\frac{M_{\rm Pl}^2k^2}{2}\right)S_i=q^2\pi_i'.
}
\]
Ela coincide com a equação obtida variando a ação quadrática antes da eliminação do shift.

A concordância não é uma segunda dinâmica independente: o shift é uma variável auxiliar e o vínculo ADM é precisamente sua equação de restrição. A verificação independente consiste em obter a mesma relação a partir da decomposição ADM e da fonte de momento transversal.

## 3. Ação reduzida e coeficiente cinético

A ação quadrática usada é
\[
S_V^{(2)}=\frac12\int d\eta\,d^3x\,a^2
\left[q^2(\pi_i'-S_i)^2
-q^2(\partial_j\pi_i)^2
+\frac{M_{\rm Pl}^2}{2}(\partial_jS_i)^2\right].
\]
Após eliminar o shift:
\[
S_{V,\rm eff}^{(2)}
=\frac12\int d\eta\frac{d^3k}{(2\pi)^3}a^2
\left[K_V(k)|\pi_i'|^2-q^2k^2|\pi_i|^2\right],
\]
\[
\boxed{
K_V(k)=\frac{q^2k^2}{k^2+16\pi Gq^2}.
}
\]
A equação de movimento é
\[
\pi_i''+2\mathcal H\pi_i'
+(k^2+16\pi Gq^2)\pi_i=0.
\]
A positividade de \(K_V\) e da frequência ao quadrado estabelece ausência de ghost e de instabilidade taquiônica nesse setor reduzido, para \(q\ne0,k\ne0\).

## 4. Limites singulares e interpretação

### Limite \(q\to0\)

\[
K_V\to0.
\]
O modo transversal \(\pi_i\) perde sua normalização cinética. Isso não é uma instabilidade com energia negativa: é a degenerescência esperada quando desaparece o gradiente de fundo que identifica os deslocamentos transversais como excitações físicas do meio. Não se deve extrapolar a equação reduzida para \(q=0\) como se persistisse um grau de liberdade vetorial canônico.

### Limite \(k\to0\)

\[
K_V\to0.
\]
O modo homogêneo não pertence ao mesmo problema de inversão do operador espacial que os modos \(k\ne0\). O shift homogêneo está ligado à escolha de coordenadas e às restrições globais; exige análise separada. Não se conclui instabilidade a partir do coeficiente que tende a zero.

### Limite de grandes números de onda

Para \(k^2\gg16\pi Gq^2\):
\[
K_V\to q^2,\qquad
\omega_V^2\simeq k^2+16\pi Gq^2.
\]
A velocidade de grupo tende a 1. A correção de baixa frequência é um gap efetivo dependente do background, não uma massa fundamental universal.

## 5. Resultado e classificação

**Fechado no nível quadrático para modos transversais não homogêneos:** a restrição vetorial ADM coincide com a equação auxiliar do shift; após sua eliminação, o coeficiente cinético é positivo e a frequência ao quadrado é positiva para \(q\ne0,k\ne0\).

**Ainda não demonstrado:** estabilidade não linear; ausência de acoplamentos patológicos em ordens superiores; validade em todos os setores simultaneamente; comportamento do modo homogêneo; comparação exaustiva com todas as convenções e normalizações da literatura.

O resultado não demonstra um estado físico nanométrico. Ele caracteriza a resposta linear de um benchmark cosmológico específico.
