# Convergência numérica da varredura de modos escalares em FLRW

**Data:** 15/12/2026  
**Escopo:** teste de sensibilidade numérica do campo escalar canônico com potencial quadrático. Não representa ainda o mecanismo nano-oscilante.

## 1. Objetivo

Verificar se os sinais de \(M_Q^2\) e a amplificação de \(Q_k\) observados na varredura anterior são artefatos da tolerância do integrador ou do passo temporal.

Unidades \(M_{\rm Pl}=m=1\), \(t\in[0,30]\), \(a(0)=1\), \(\dot\chi(0)=0\), \(Q_k(0)=1\), \(\dot Q_k(0)=0\). Foram usados \(\chi_0=0.5,1,2,3\) e \(k=0,1,3,10\). A massa efetiva é
\[
M_Q^2=1-\frac{1}{a^3}\frac{d}{dt}\left(\frac{a^3\dot\chi^2}{H}\right)
\]
nas unidades adotadas.

## 2. Configurações numéricas

| Configuração | rtol | atol | passo máximo |
|---|---:|---:|---:|
| Grosseira | \(10^{-7}\) | \(10^{-9}\) | 0,04 |
| Nominal | \(10^{-9}\) | \(10^{-11}\) | 0,01 |
| Refinada | \(10^{-11}\) | \(10^{-13}\) | 0,005 |

Os extremos são procurados em malha uniforme de 12.001 pontos no intervalo. Portanto, os extremos tabulados continuam sendo estimativas discretas; o refinamento do integrador não elimina por completo o erro de localização do extremo.

## 3. Resultados refinados

| \(\chi_0\) | mínimo \(M_Q^2\) | instante \(t\) | máximo \(M_Q^2\) |
|---:|---:|---:|---:|
| 0,5 | +0,0416403817 | 0,865 | 1,6837950296 |
| 1,0 | −0,4961579782 | 0,945 | 1,8859343612 |
| 2,0 | −0,8955388725 | 1,070 | 1,9550463621 |
| 3,0 | −0,9766072196 | 1,110 | 1,9576258312 |

A classificação do sinal não muda entre as três configurações: para \(\chi_0=0.5\), o mínimo permanece positivo; para \(\chi_0=1,2,3\), permanece negativo.

### Amplificação máxima refinada de \(|Q_k|\)

| \(\chi_0\) | \(k=0\) | \(k=1\) | \(k=3\) | \(k=10\) |
|---:|---:|---:|---:|---:|
| 0,5 | 1,000000 | 1,000000 | 1,000000 | 1,000000 |
| 1,0 | 1,230499 | 1,000000 | 1,000000 | 1,000000 |
| 2,0 | 2,449495 | 1,824899 | 1,000000 | 1,000000 |
| 3,0 | 3,674235 | 3,240784 | 1,000000 | 1,000000 |

## 4. Diferenças coarse–refined

Em todos os 16 pares \((\chi_0,k)\), as diferenças de amplificação máxima ficaram abaixo de \(2\times10^{-6}\). A diferença entre o mínimo de \(M_Q^2\) nas configurações grosseira e refinada ficou abaixo de \(2\times10^{-6}\) para todas as quatro amplitudes. A execução automatizada calcula e testa esses limites.

Os valores da publicação anterior, obtidos em uma malha de 3.001 pontos, eram aproximações discretas. Esta análise usa uma malha quatro vezes mais densa e substitui aqueles valores por estimativas mais precisas dos extremos; a conclusão qualitativa não muda.

## 5. Verificação

O script também monitora a restrição de Friedmann
\[
H^2-\frac{\dot\chi^2+\chi^2}{6}=0
\]
com resíduo máximo exigido inferior a \(10^{-10}\). Como \(H\) é reconstruído pela própria restrição algébrica, esse controle é uma verificação interna de consistência, não uma validação independente da dinâmica.

**Critério automatizado:** diferenças coarse–refined inferiores a \(2\times10^{-6}\) para o mínimo de \(M_Q^2\) e para as amplificações máximas de todos os modos.

## 6. Interpretação e limites

A estabilidade dos resultados perante essas três configurações sustenta que os sinais e amplificações relatados não são artefatos grosseiros do passo ou das tolerâncias testadas. Não prova estabilidade matemática global, convergência para qualquer intervalo, independência de condições iniciais, validade de teoria material ou compatibilidade com dados cosmológicos.

As condições iniciais dos modos são clássicas e arbitrárias, não um estado quântico. Não há backreaction, espectro primordial, não linearidades nem conversão para unidades SI. Nenhuma escala nanométrica é inferida.

## 7. Reprodutibilidade

Script: [convergencia_modos_escalar_flrw.py](../verificadores/convergencia_modos_escalar_flrw.py). Dependências: NumPy e SciPy. Executar:
\`python verificadores/convergencia_modos_escalar_flrw.py\`.
