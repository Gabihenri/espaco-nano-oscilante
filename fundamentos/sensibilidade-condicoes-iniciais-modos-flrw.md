# Sensibilidade dos modos escalares às condições iniciais clássicas

**Data:** 15/12/2026  
**Escopo:** campo escalar canônico em FLRW plano, \(V(\chi)=\chi^2/2\), nas unidades \(M_{\rm Pl}=m=1\). Não é ainda uma simulação do mecanismo nano-oscilante.

## 1. Pergunta

A amplificação dos modos relatada anteriormente depende da escolha \(Q_k(0)=1,\dot Q_k(0)=0\)? Para responder, integramos duas soluções fundamentais independentes da equação linear e examinamos todas as combinações lineares com uma normalização clássica explicitamente declarada.

## 2. Construção da matriz fundamental

Para cada fundo e número de onda \(k\), resolvemos
\[
\ddot Q_k+3H\dot Q_k+
\left(\frac{k^2}{a^2}+M_Q^2\right)Q_k=0.
\]
Sejam \(u_k\) e \(v_k\) as soluções com dados iniciais
\[
(u_k,\dot u_k)(0)=(1,0),\qquad
(v_k,\dot v_k)(0)=(0,m).
\]
Com \(m=1\), isso corresponde a \(\dot v_k(0)=1\). Qualquer solução é
\[
Q_k(t)=A u_k(t)+B v_k(t).
\]
Adotamos apenas para esta análise a norma de dados iniciais
\[
A^2+B^2=1,
\]
equivalente a \(\sqrt{Q_k(0)^2+(\dot Q_k(0)/m)^2}=1\). Para cada instante,
\[
\max_{A^2+B^2=1}|Q_k(t)|
=\sqrt{u_k(t)^2+v_k(t)^2}.
\]
O máximo temporal dessa expressão é o maior ganho de amplitude \(Q\) possível nessa norma inicial. A norma é uma convenção de comparação clássica; não é imposta por uma condição quântica ou por um observável.

## 3. Configuração

- Amplitudes de fundo: \(\chi_0=0.5,1,2,3\).
- Modos: \(k=0,1,3,10\).
- \(a(0)=1\), \(\dot\chi(0)=0\), ramo expansivo.
- Intervalo \(t\in[0,30]\), malha de avaliação com 12.001 pontos.
- Três configurações de integração: grosseira \((10^{-7},10^{-9},0.04)\), nominal \((10^{-9},10^{-11},0.01)\) e refinada \((10^{-11},10^{-13},0.005)\), na ordem \((rtol,atol,\Delta t_{\max})\).

## 4. Ganho máximo refinado

Cada entrada é \(\max_{t\in[0,30]}\sqrt{u_k(t)^2+v_k(t)^2}\), isto é, o maior \(|Q_k|\) possível entre dados iniciais de norma unitária na convenção declarada.

| \(\chi_0\) | \(k=0\) | \(k=1\) | \(k=3\) | \(k=10\) |
|---:|---:|---:|---:|---:|
| 0,5 | 1,191863 | 1,000000 | 1,000000 | 1,000000 |
| 1,0 | 1,583699 | 1,000000 | 1,000000 | 1,000000 |
| 2,0 | 2,645756 | 2,004883 | 1,000000 | 1,000000 |
| 3,0 | 3,807887 | 3,369830 | 1,000000 | 1,000000 |

Quando o ganho tabulado é 1, o máximo na malha ocorre em \(t=0\): nenhum dado inicial unitário nessa norma produziu \(|Q|>1\) durante a janela. Isso não implica que \(Q\) permaneça constante, nem controla a velocidade \(\dot Q\).

### Comparação entre duas escolhas de fase inicial

Para \(k=0\), os máximos separados das duas soluções fundamentais são:

| \(\chi_0\) | \(\max|u_0|\), dados \((1,0)\) | \(\max|v_0|\), dados \((0,1)\) | ganho para fase inicial otimizada |
|---:|---:|---:|---:|
| 0,5 | 1,000000 | 1,000000 | 1,191863 |
| 1,0 | 1,230499 | 1,000000 | 1,583699 |
| 2,0 | 2,449495 | 1,000000 | 2,645756 |
| 3,0 | 3,674235 | 1,000000 | 3,807887 |

Portanto, a condição \((Q,\dot Q/m)=(1,0)\) não maximiza necessariamente o crescimento. Uma combinação linear com fase inicial diferente pode produzir ganho maior. O resultado não deve ser confundido com uma instabilidade exponencial ilimitada: o intervalo é finito e o fundo é não estacionário.

## 5. Convergência e verificações

O script repete as integrações com as três configurações numéricas e exige diferença grosseira–refinada inferior a \(2\times10^{-6}\) para o ganho máximo de cada par \((\chi_0,k)\). A avaliação usa 12.001 instantes; os máximos são estimativas em malha, não limites analíticos contínuos.

A restrição de Friedmann é reconstruída algebricamente para \(H\); seu resíduo é um controle interno de implementação, não teste independente das equações de fundo. As duas soluções fundamentais são integradas simultaneamente no mesmo sistema linear.

## 6. Interpretação e limites

1. A amplificação depende tanto do fundo \(\chi_0\) quanto da fase/dados iniciais do modo.
2. Para \(k=0\), a otimização da fase inicial aumenta o ganho em relação à escolha anterior.
3. Para \(k=3,10\), não há amplificação de \(|Q|\) acima de 1 na norma inicial escolhida e na janela amostrada. Isso não é prova de estabilidade em qualquer norma ou para tempos arbitrários.
4. A norma \((Q,\dot Q/m)\) é dimensionalmente homogênea e conveniente, mas não única. Outra escala de referência para a velocidade altera o ganho numérico.
5. Não foram impostas condições de vácuo quântico, calculado espectro primordial, incluído backreaction ou testada estabilidade não linear.
6. Não há escala física atribuída a \(m\), nem conexão demonstrada com comprimentos nanométricos.

**Conclusão limitada:** a escolha de condições iniciais adotada no primeiro experimento não esgota a resposta linear. Em uma norma clássica explícita, existem combinações de fase inicial que amplificam mais a amplitude \(Q\), sobretudo nos modos de baixo \(k\). Isso motiva uma análise canônica/quantizada antes de qualquer inferência observacional.

## 7. Reprodutibilidade

Script: [sensibilidade_condicoes_iniciais_modos_flrw.py](../verificadores/sensibilidade_condicoes_iniciais_modos_flrw.py). Dependências: NumPy e SciPy.
