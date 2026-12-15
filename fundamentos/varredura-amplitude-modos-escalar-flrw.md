# Varredura de amplitude inicial e crescimento transitório dos modos escalares

**Data:** 15/12/2026  
**Natureza:** experimento numérico clássico de sensibilidade para um campo escalar canônico em FLRW plano. Não é uma simulação do mecanismo nano-oscilante.  
**Unidades:** \(M_{\rm Pl}=1\), \(m=1\). **Intervalo:** \(t\in[0,30]\).  
**Varredura:** \(\chi_0\in\{0.5,1,2,3\}\), \(k\in\{0,1,3,10\}\), com \(a_0=1\), \(\dot\chi_0=0\), \(Q_k(0)=1\), \(\dot Q_k(0)=0\).

## Pergunta e equações

O intervalo com \(M_Q^2<0\) e o crescimento dos modos persistem quando alteramos a amplitude inicial?

Para \(V(\chi)=m^2\chi^2/2\):
\[
H^2=\frac{\dot\chi^2+m^2\chi^2}{6M_{\rm Pl}^2},\qquad
\ddot\chi+3H\dot\chi+m^2\chi=0.
\]
A perturbação regular \(Q_k\) satisfaz
\[
\ddot Q_k+3H\dot Q_k+
\left(\frac{k^2}{a^2}+M_Q^2\right)Q_k=0,
\quad
M_Q^2=m^2-\frac{1}{M_{\rm Pl}^2a^3}
\frac{d}{dt}\left(\frac{a^3\dot\chi^2}{H}\right).
\]
Integração com tolerâncias relativas \(10^{-9}\), absolutas \(10^{-11}\), passo máximo \(0.01\). O máximo de \(|Q_k|\) é amostrado em 3001 pontos uniformes: é uma estimativa amostrada, não um limite rigoroso.

## Resultados

| \(\chi_0\) | \(H_0\) | mínimo de \(M_Q^2\) | instante | máximo de \(M_Q^2\) | instante |
|---:|---:|---:|---:|---:|---:|
| 0.5 | 0.204124 | 0.041660 | 0.86 | 1.683763 | 2.59 |
| 1.0 | 0.408248 | −0.496146 | 0.94 | 1.885934 | 2.99 |
| 2.0 | 0.816497 | −0.895539 | 1.07 | 1.954984 | 4.01 |
| 3.0 | 1.224745 | −0.976607 | 1.11 | 1.957590 | 5.15 |

\(M_Q^2<0\) não ocorre para \(\chi_0=0.5\), mas ocorre nas três amplitudes maiores. A região de massa efetiva negativa não é universal: depende do fundo e das condições iniciais.

### Máximo amostrado de \(|Q_k|\), com \(|Q_k(0)|=1\)

| \(\chi_0\) | \(k=0\) | \(k=1\) | \(k=3\) | \(k=10\) |
|---:|---:|---:|---:|---:|
| 0.5 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| 1.0 | 1.2305 | 1.0000 | 1.0000 | 1.0000 |
| 2.0 | 2.4495 | 1.8249 | 1.0000 | 1.0000 |
| 3.0 | 3.6742 | 3.2408 | 1.0000 | 1.0000 |

Valores iguais a 1 significam que, na malha amostrada, o modo não ultrapassou em módulo sua amplitude inicial. Não significam ausência de evolução: \(Q_k\) pode oscilar e terminar com sinal ou amplitude diferentes. Os valores finais são impressos pelo script.

## Verificação e interpretação

O resíduo da restrição de Friedmann fica na precisão de ponto flutuante (ordem \(10^{-17}\)). Como \(H\) é calculado pela própria restrição, esse teste verifica consistência da implementação, não valida independentemente a equação dinâmica.

O caso \(\chi_0=0.5\) não apresenta massa efetiva negativa no intervalo. Para \(\chi_0=1,2,3\), existe região transitória com \(M_Q^2<0\), e os modos de menor \(k\) são os que mais crescem nesta amostra. Quatro amplitudes não estabelecem uma lei geral. Gradiente, amortecimento, duração da região negativa e condições iniciais atuam conjuntamente.

A normalização clássica \(Q_k(0)=1,\dot Q_k(0)=0\) não é estado de vácuo quântico nem define espectro primordial. Não foram incluídos backreaction, não linearidades, outros campos, acoplamentos não mínimos ou restrições observacionais.

**Conclusão:** o crescimento transitório do primeiro exemplo não é universal. A varredura mostra dependência da amplitude inicial e do número de onda. Não permite afirmar estabilidade global nem conectar o resultado à escala nanométrica.

## Reprodutibilidade

Script: [varredura_amplitude_modos_escalar_flrw.py](../verificadores/varredura_amplitude_modos_escalar_flrw.py). Dependências: NumPy e SciPy. Executar com python verificadores/varredura_amplitude_modos_escalar_flrw.py.
