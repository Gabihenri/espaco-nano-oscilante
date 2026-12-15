# Etapa 125 — dependência dos coeficientes EFT no numerador do polo

## 1. Pergunta

A Etapa 124 identificou uma curva on-shell de polos longitudinais e encontrou \(N_L'(0)\ne0\) para um ponto específico do espaço EFT. Nesta etapa isolamos a dependência do numerador nos coeficientes \(c_1,c_2\), mantendo fixos a cinemática, as velocidades e as polarizações.

## 2. Estrutura algébrica

Cada vértice cúbico é linear em \(c_1,c_2\). Na cinemática da Etapa 124, a avaliação independente dos dois operadores dá os mesmos coeficientes para as derivadas/valores relevantes:
\[
V_L'(0)=-iA(c_1+c_2),\qquad
V_R(0)=-iB(c_1+c_2),
\]
com
\[
A=2.00300523421579323512464234748\ldots,
\]
\[
B=0.974675154314419418314641461631\ldots.
\]
A igualdade das contribuições dos dois operadores foi verificada numericamente por avaliação separada nas bases \((c_1,c_2)=(1,0)\) e \((0,1)\), a 70 dígitos. Como \(V_L(0)=0\), a regra do produto fornece:
\[
\boxed{
N_L'(0)=V_L'(0)V_R(0)
=-AB(c_1+c_2)^2.
}
\]
Numericamente, \(AB=1.95227943575186808130058087917\ldots\).

Esta é uma redução algébrica numérica na cinemática declarada; não apresentamos ainda uma demonstração simbólica fechada para \(A,B\) em radicais.

## 3. Ponto EFT de referência e estabilidade local

No ponto usado anteriormente:
\[
c_1=0.01528335767468035010538\ldots,
\]
\[
c_2=-0.00868802472808964772145\ldots,
\]
\[
c_1+c_2=0.00659533294659070238393\ldots.
\]
Logo:
\[
N_L'(0)=-0.0000849210643650721598386784\ldots,
\]
reproduzindo a Etapa 124.

Mantendo um coeficiente fixo e variando o outro, obtemos:
| Variação | \(N_L'(0)\) |
|---|---:|
| referência | \(-8.4921064365072\times10^{-5}\) |
| \(c_1\) +1% | \(-8.8902415660713\times10^{-5}\) |
| \(c_1\) −1% | \(-8.1030916154524\times10^{-5}\) |
| \(c_2\) +1% | \(-8.2698472050731\times10^{-5}\) |
| \(c_2\) −1% | \(-8.7173128982317\times10^{-5}\) |
| ambos +10% | \(-1.0275448788174\times10^{-4}\) |

Portanto, o não anulamento é estável sob pequenas variações independentes de \(c_1\) e \(c_2\) ao redor do ponto de referência.

## 4. Conjunto de cancelamento

Na redução obtida, o coeficiente linear se anula quando
\[
c_1+c_2=0.
\]
Isso é uma condição especial de codimensão um no plano de parâmetros \((c_1,c_2)\), não uma identidade geral da teoria. Sobre essa reta, esta etapa apenas conclui que o termo linear em \(\delta\) desaparece; não determina a primeira ordem não nula do numerador.

A expressão também mostra que, para qualquer ponto suficientemente próximo da referência que não esteja na reta \(c_1+c_2=0\), o coeficiente \(N_L'(0)\) permanece não nulo.

## 5. Verificação

O script \`verificadores/verificar_dependencia_EFT_etapa125.py\` calcula os vértices diretamente a partir da forma cúbica, separa os operadores \((1,0)\) e \((0,1)\), compara a expressão quadrática prevista com a derivada do produto e verifica seis pontos EFT, incluindo perturbações independentes de 1% e uma variação conjunta de 10%.

Cálculos com mpmath a 70 dígitos. Trata-se de verificação numérica de alta precisão, não de prova simbólica formal ou execução em CI.

## 6. Classificação

**Redução algébrica numérica nesta cinemática:** \(N_L'(0)=-AB(c_1+c_2)^2\).

**Verificado numericamente:** \(A,B\ne0\); o coeficiente não se anula no ponto EFT de referência nem nas perturbações testadas.

**Condição de cancelamento do termo linear:** \(c_1+c_2=0\), para a configuração e polarizações estudadas.

**Em aberto:** fórmulas exatas para \(A,B\), comportamento de ordens superiores sobre a reta de cancelamento, dependência de \(P,Q,a,b\), outras polarizações/canais e correções quânticas.

**Não afirmado:** estabilidade global no espaço EFT, universalidade ou originalidade.

## 7. Próxima etapa

Derivar \(A\) e \(B\) em forma fechada para \(P,Q,a,b\) e determinar o primeiro termo não nulo do numerador na reta especial \(c_1+c_2=0\).
