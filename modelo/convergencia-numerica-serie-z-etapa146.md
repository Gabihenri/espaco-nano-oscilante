# Etapa 146 — convergência numérica da série em \(z\)

## Objetivo

Comparar a derivada angular de referência do vértice matricial com truncagens de ordens \(N=4,5,6,7\), para avaliar a estabilidade do coeficiente líder e o comportamento do erro de truncagem.

## Método

Foi usado o avaliador matricial \(3\times3\), com diferenciação angular por \`mp.diff\`, e expansão numérica em \(z=0\) por \`mp.taylor\`, a 80 dígitos. A função de referência mantém \(t=-1-z^2\) e a curva tangente on-shell já adotada nas etapas anteriores.

A aproximação de ordem \(N\) é:
\[
T_N(z)=\sum_{k=0}^{N-1}c_kz^k.
\]
O coeficiente quadrático numérico foi comparado ao valor algébrico já estabelecido:
\[
A=-\frac{1094656}{2645}+\frac{391424\sqrt3}{1587}.
\]

## Coeficientes numéricos

\[
c_0=0,\quad c_1=0,\quad c_2=iA,
\]
\[
c_3\simeq0,\qquad
c_4\simeq-89.8268996033472627103640165533524\,i,
\]
\[
c_5\simeq0,\qquad
c_6\simeq590.850722764921147556813111782462\,i.
\]

Os coeficientes ímpares \(c_3,c_5\) foram nulos dentro da precisão numérica de 80 dígitos. Isso é evidência numérica de paridade local, não uma demonstração simbólica de que todos os coeficientes ímpares se anulam.

## Erro absoluto das truncagens

| \(z\) | \(N=4\) | \(N=5\) | \(N=6\) | \(N=7\) |
|---:|---:|---:|---:|---:|
| 0,015 | \(4.5407671\cdot10^{-6}\) | \(6.7197264\cdot10^{-9}\) | \(6.7197264\cdot10^{-9}\) | \(1.0432621\cdot10^{-11}\) |
| 0,04 | \(2.2756316\cdot10^{-4}\) | \(2.3937002\cdot10^{-6}\) | \(2.3937002\cdot10^{-6}\) | \(2.64244\cdot10^{-8}\) |
| 0,09 | \(5.5961526\cdot10^{-3}\) | \(2.9739028\cdot10^{-4}\) | \(2.9739028\cdot10^{-4}\) | \(1.6612023\cdot10^{-5}\) |
| 0,17 | \(6.3129803\cdot10^{-2}\) | \(1.1894522\cdot10^{-2}\) | \(1.1894522\cdot10^{-2}\) | \(2.3671779\cdot10^{-3}\) |

## Leitura dos resultados

1. A inclusão do termo de ordem \(z^4\) reduz o erro em todos os pontos testados.
2. \(N=5\) e \(N=6\) produzem a mesma aproximação porque \(c_5\) é numericamente nulo; aumentar de \(N=5\) para \(N=6\) não acrescenta termo efetivo.
3. A primeira melhoria seguinte aparece em \(N=7\), que inclui \(c_6z^6\), e reduz novamente o erro em todos os pontos.
4. O erro cresce com \(z\), como esperado para uma série local truncada. Os testes não justificam extrapolar a aproximação para valores arbitrariamente grandes.

## Classificação

- **Verificado numericamente:** \(c_2/i\) coincide com o valor de \(A\) em 80 dígitos.
- **Verificado numericamente:** os coeficientes ímpares até \(z^5\) são compatíveis com zero na precisão utilizada.
- **Verificado numericamente:** a sequência de erros para \(N=4,5,6,7\) nos quatro valores testados.
- **Não demonstrado:** paridade exata de toda a série ou fórmula simbólica para \(c_4,c_6\).
- **Limite metodológico:** \`mp.taylor\` e \`mp.diff\` fornecem evidência numérica de alta precisão, não substituem uma expansão simbólica independente de ordem superior.

## Próxima etapa

Derivar simbolicamente os coeficientes \(c_4\) e \(c_6\) por recorrências de séries, sem pedir ao simplificador simbólico para reduzir toda a expressão de uma só vez. Em paralelo, investigar se a paridade observada decorre de uma simetria exata da parametrização \(t=-1-z^2\) e da curva angular.
