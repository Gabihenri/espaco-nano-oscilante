# Canonização vetorial e diagnóstico de interação cúbica

**Etapa 24 — normalização canônica dependente do número de onda.**

## 1. Ponto de partida

Tomamos como hipótese de trabalho a ação vetorial quadrática reduzida anteriormente:
\[
S_{V,2}=\frac12\int d\eta\frac{d^3k}{(2\pi)^3}a^2
\left[K_V(k)|\pi_i'|^2-q^2k^2|\pi_i|^2\right],
\]
com
\[
K_V(k)=\frac{q^2k^2}{k^2+\mu^2},\qquad
\mu^2=16\pi Gq^2.
\]
O parâmetro \(\mu\) tem dimensão de número de onda comóvel na normalização adotada.

A solução linear do shift é
\[
S_i(\mathbf k)=R(k)\pi_i'(\mathbf k),\qquad
R(k)=\frac{\mu^2}{k^2+\mu^2}.
\]

## 2. Variável canônica

Para cada modo transversal, definimos
\[
\boxed{v_i(\eta,\mathbf k)=a(\eta)\sqrt{K_V(k)}\,\pi_i(\eta,\mathbf k).}
\]
Como \(K_V\) não depende do tempo,
\[
\pi_i'=\frac{v_i'-\mathcal Hv_i}{a\sqrt{K_V(k)}}.
\]
A ação cinética torna-se canônica. Após integração por partes, a ação livre para cada polarização tem a forma
\[
S_{V,2}=\frac12\int d\eta\frac{d^3k}{(2\pi)^3}
\left[
|v_i'|^2-
\left(k^2+\mu^2-\frac{a''}{a}\right)|v_i|^2
\right],
\]
onde usamos \(q^2k^2/K_V=k^2+\mu^2\).

A frequência efetiva do oscilador canônico é, portanto,
\[
\Omega_V^2(k,\eta)=k^2+\mu^2-\frac{a''}{a}.
\]
A positividade de \(k^2+\mu^2\) não basta, por si só, para provar positividade de \(\Omega_V^2\) em qualquer fundo e época; o termo geométrico \(-a''/a\) deve ser mantido.

## 3. Vértice cúbico após eliminar o shift linear

O vértice de matéria identificado na etapa 23 é
\[
S_{m,V,3}=-q^2\int d\eta d^3x\,a^2
(\pi_i'-S_i)S_j\partial_j\pi_i.
\]
Substituindo as soluções lineares do shift nos fatores de primeira ordem:
\[
\pi_i'-S_i=(1-R(k))\pi_i',
\qquad S_j=R(k)\pi_j'.
\]
No espaço de Fourier, com \(\mathbf k_1+\mathbf k_2+\mathbf k_3=0\), o integrando contém esquematicamente
\[
-q^2a^2
\left[(1-R_1)\pi_i'(\mathbf k_1)\right]
\left[R_2\pi_j'(\mathbf k_2)\right]
\left[ik_{3j}\pi_i(\mathbf k_3)\right].
\]
A substituição da variável canônica dá o fator global
\[
\boxed{
-\frac{q^2}{a}
\frac{(1-R_1)R_2\,ik_{3j}}
{\sqrt{K_1K_2K_3}}
(v_i'-\mathcal Hv_i)_1
(v_j'-\mathcal Hv_j)_2v_i{}_3
}
\]
integrado sobre os três momentos e com a conservação de momento. A expressão é esquemática quanto à simetrização dos rótulos, mas exibe os fatores de normalização e o kernel de resposta. A ação cúbica efetiva completa pode conter outros vértices e contribuições das restrições de segunda ordem.

## 4. Regimes assintóticos do coeficiente cinético

### Regime de alta frequência espacial: \(k\gg\mu\)

\[
K_V\simeq q^2,\qquad R(k)\simeq\frac{\mu^2}{k^2}.
\]
A variável transversal tem normalização aproximadamente independente de \(k\), e a resposta do shift é suprimida.

### Regime de baixa frequência espacial: \(0<k\ll\mu\)

\[
K_V\simeq\frac{k^2}{16\pi G},\qquad R(k)\simeq1.
\]
A normalização canônica tende a zero como \(k\to0\). A variável \(\pi_i\) torna-se mal condicionada nessa parametrização para modos de onda muito longa. Isso indica necessidade de tratar cuidadosamente o limite infravermelho; não constitui, isoladamente, prova de forte acoplamento físico, pois pode refletir degenerescência de variável/gauge.

## 5. O que podemos e não podemos chamar de escala de forte acoplamento

A canonização mostra que os coeficientes dos vértices dependem dos três momentos, através de \(K_V(k)\) e \(R(k)\). Portanto, não existe neste cálculo um único acoplamento constante que permita ler diretamente um cutoff universal.

Para determinar uma escala de forte acoplamento física, seria necessário:
1. obter a ação cúbica completa, incluindo gravidade, lapse e todos os setores;
2. definir observáveis ou amplitudes entre modos canônicos;
3. calcular amplitudes/loops ou estabelecer um critério quantitativo de quebra da expansão perturbativa;
4. controlar a dependência em momento e o limite infravermelho;
5. especificar a validade da teoria efetiva e seus operadores de ordem superior.

Não atribuímos, nesta etapa, um valor numérico a \(\Lambda_{\rm sc}\).

## 6. Implicação para a escala nanométrica

Se um comprimento físico \(\lambda_{\rm phys}\) for escolhido, o número de onda físico é \(k_{\rm phys}=2\pi/\lambda_{\rm phys}\), e o número de onda comóvel é \(k=a k_{\rm phys}\). A comparação relevante é entre \(k\) e \(\mu=\sqrt{16\pi G}\,|q|\), não entre o comprimento nanométrico e um parâmetro sem conversão de unidades.

Sem fixar a amplitude física \(q/a\) (ou, equivalentemente, a densidade de fundo) e sem uma ação efetiva completa, não se pode concluir se o regime de 1 nm é fracamente ou fortemente acoplado.

## 7. Classificação

**Derivado condicionalmente:** normalização canônica \(v=a\sqrt{K_V}\pi\), frequência canônica e dependência em momento do vértice de matéria após substituição do shift linear.

**Em aberto:** ação cúbica completa, escala de forte acoplamento, validade quantitativa em 1 nm e estabilidade não linear.

O resultado mais importante desta etapa é metodológico: a positividade quadrática encontrada anteriormente não autoriza, sozinha, uma afirmação de controle perturbativo em escala nanométrica.
