# Integração numérica do fundo e dos modos escalares: potencial quadrático

**Data:** 15/12/2026  
**Natureza:** experimento numérico de referência para um campo escalar canônico homogêneo em FLRW plano. Não é uma simulação do mecanismo nano-oscilante.  
**Unidades:** \(M_{\rm Pl}=1\), \(m=1\), tempo e comprimentos em unidades de \(m^{-1}\).  
**Condições iniciais:** \(a(0)=1\), \(\chi(0)=1\), \(\dot\chi(0)=0\), ramo em expansão.

## 1. Sistema de fundo

Para \(V=\tfrac12m^2\chi^2\), integramos
\[
\dot a=aH,\qquad
\dot\chi=\pi,\qquad
\dot\pi=-3H\pi-m^2\chi,
\]
com a restrição de Friedmann
\[
H=\sqrt{\frac{\pi^2+m^2\chi^2}{6M_{\rm Pl}^2}}.
\]
A evolução também deve satisfazer
\[
\dot H=-\frac{\pi^2}{2M_{\rm Pl}^2}.
\]

## 2. Equação dos modos

Usamos a perturbação de campo \(Q_k\) em gauge espacialmente plano:
\[
\ddot Q_k+3H\dot Q_k+
\left(\frac{k^2}{a^2}+M_Q^2\right)Q_k=0,
\]
onde
\[
M_Q^2=m^2-\frac{1}{M_{\rm Pl}^2a^3}
\frac{d}{dt}\left(\frac{a^3\pi^2}{H}\right).
\]
A forma expandida implementada é
\[
M_Q^2=m^2-\frac{1}{M_{\rm Pl}^2}
\left(3\pi^2+\frac{2\pi\dot\pi}{H}
-\frac{\pi^2\dot H}{H^2}\right).
\]
A formulação permanece utilizável nos pontos de retorno \(\pi=0\), desde que \(H\ne0\), ao contrário da variável comóvel \(\mathcal R\), que se torna singular nessa escolha de coordenadas quando \(\dot\chi=0\).

## 3. Experimento de referência

Integramos de \(t=0\) a \(t=30\), com tolerâncias relativas e absolutas de \(10^{-9}\) ou menores, para modos com \(k\in\{0,1,3,10\}\). Para comparar amplitudes, fixamos condições iniciais ilustrativas \(Q_k(0)=1\), \(\dot Q_k(0)=0\). Elas não representam uma escolha de estado quântico nem um espectro primordial.

Resultados da execução de referência:

| Grandeza | Resultado |
|---|---:|
| \(\min M_Q^2\) | aproximadamente \(-0.49615\) |
| instante do mínimo | \(t\approx0.94\) |
| \(\max M_Q^2\) | aproximadamente \(1.88593\) |
| instante do máximo | \(t\approx2.99\) |
| \(Q_{k=0}(30)\) | aproximadamente \(-0.97331\) |
| \(Q_{k=1}(30)\) | aproximadamente \(-0.36819\) |
| \(Q_{k=3}(30)\) | aproximadamente \(0.07526\) |
| \(Q_{k=10}(30)\) | aproximadamente \(-0.07113\) |

O valor temporariamente negativo de \(M_Q^2\) é um intervalo de massa efetiva negativa, que pode amplificar certos modos de comprimento de onda grande. Neste experimento, com as condições iniciais escolhidas, o modo homogêneo atingiu amplitude máxima de aproximadamente \(1.2305\) a partir de amplitude inicial unitária. Isso é crescimento transitório moderado nesta janela, não evidência de estabilidade global nem de instabilidade catastrófica.

## 4. Interpretação e limites

1. O fundo oscila e expande; a taxa de Hubble e a massa efetiva variam no tempo.
2. O termo \(M_Q^2\) não é simplesmente \(m^2\): inclui o acoplamento gravitacional ao fundo.
3. Uma região com \(M_Q^2<0\) não basta, isoladamente, para declarar instabilidade. O termo de gradiente \(k^2/a^2\), o amortecimento \(3H\dot Q_k\), a duração do intervalo e as condições iniciais também importam.
4. Os resultados são adimensionais e dependem da normalização escolhida. Não foi atribuída uma escala física a \(m\), nem identificado \(m^{-1}\) com um nanômetro.
5. Não calculamos espectro de potência, condições quânticas iniciais, backreaction das perturbações, não linearidades ou compatibilidade observacional.
6. O modelo continua homogêneo no fundo. Nenhum padrão espacial nano foi gerado.

**Conclusão limitada:** para um conjunto explícito de condições iniciais, a integração numérica revela uma massa efetiva variável, com intervalo transitório negativo, e evolução finita dos modos testados. A estabilidade deve ser estudada por varredura de parâmetros, modos e condições iniciais, não inferida de um único exemplo.

## 5. Reprodutibilidade

O script [integracao_numerica_modos_escalar_flrw.py](../verificadores/integracao_numerica_modos_escalar_flrw.py) usa NumPy e SciPy. Ele verifica a restrição de Friedmann, integra o fundo e os quatro modos e imprime os extremos de \(M_Q^2\) e as amplitudes finais. O resultado numérico não substitui prova analítica.
