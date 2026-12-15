# Registro: integração numérica do fundo e dos modos escalares

**Data:** 15/12/2026  
**Pergunta:** como evoluem perturbações escalares lineares em um fundo FLRW concreto com potencial quadrático?

## Configuração

Unidades adimensionais \(M_{\rm Pl}=m=1\), com \(a(0)=1\), \(\chi(0)=1\), \(\dot\chi(0)=0\), ramo em expansão. Integramos o fundo de \(t=0\) a \(t=30\) e os modos \(k=0,1,3,10\), com \(Q_k(0)=1\), \(\dot Q_k(0)=0\). Estas condições dos modos são apenas ilustrativas, não representam estado quântico inicial.

## Resultado numérico

- A restrição de Friedmann foi satisfeita na malha de amostragem, com resíduo máximo \(2.8\times10^{-17}\).
- A massa efetiva atingiu \(M_Q^2\approx-0.49615\) em \(t\approx0.94\) e \(M_Q^2\approx1.88593\) em \(t\approx2.99\).
- Valores finais aproximados: \(Q_0(30)=-0.97331\), \(Q_1(30)=-0.36819\), \(Q_3(30)=0.07526\), \(Q_{10}(30)=-0.07113\).
- O modo homogêneo atingiu amplitude máxima aproximada de 1.2305 durante a janela.

A massa efetiva negativa é transitória. Ela pode favorecer crescimento de modos longos, mas não prova por si só instabilidade: gradiente, amortecimento, duração e condições iniciais participam da evolução. Para o exemplo testado, não aparece crescimento ilimitado na janela escolhida.

## Teste

O script usa NumPy e SciPy, integra fundo e modos, e verifica o resíduo da restrição de Friedmann. A integração equivalente foi executada localmente; o resíduo máximo foi da ordem de \(10^{-17}\). Ainda não há execução registrada no GitHub Actions.

## Limitações

Não foi calculado espectro quântico, backreaction, não linearidade, varredura de parâmetros ou correspondência física da escala \(m\). O fundo é homogêneo; não foram gerados modos espaciais nano. Os resultados não estabelecem estabilidade global nem sustentam uma explicação para energia escura.

## Artefatos

- [Estudo teórico e resultados](../fundamentos/integracao-numerica-modos-escalar-flrw.md)
- [Script numérico](../verificadores/integracao_numerica_modos_escalar_flrw.py)

## Próximo passo

Fazer uma varredura controlada em \(m/H_0\), amplitude inicial e números de onda, testar convergência com tolerâncias e passo máximo e separar crescimento transitório de instabilidade persistente.
