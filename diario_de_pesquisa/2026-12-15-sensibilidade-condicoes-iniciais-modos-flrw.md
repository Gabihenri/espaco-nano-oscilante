# Sensibilidade dos modos às condições iniciais clássicas

**Data:** 15/12/2026

Investigamos se a amplificação dos modos depende da escolha \(Q_k(0)=1,\dot Q_k(0)=0\). Para cada \(k\), integramos duas soluções fundamentais: \((u,\dot u)(0)=(1,0)\) e \((v,\dot v)(0)=(0,m)\), com \(m=1\). Definimos a norma clássica inicial \(A^2+B^2=1\) para \(Q=A u+B v\).

## Resultado

O ganho máximo de amplitude possível nessa norma para \(k=0\), nas amplitudes \(\chi_0=0.5,1,2,3\), foi 1.191863, 1.583699, 2.645756 e 3.807887. Para \(k=1\), os ganhos foram 1, 1, 2.004883 e 3.369830. Para \(k=3,10\), a amplitude não excedeu 1 na malha de avaliação.

A escolha de fase inicial anterior não maximiza necessariamente a amplitude. A resposta depende dos dados iniciais, além do fundo.

## Testes e ressalvas

- O script integra as soluções fundamentais simultaneamente.
- Três configurações numéricas são comparadas; diferença grosseira–refinada exigida abaixo de \(2\times10^{-6}\).
- Norma de dados iniciais é uma convenção clássica, não estado de vácuo quântico.
- Máximos estimados em malha temporal; sem prova contínua/global.
- Não há espectro primordial, backreaction, estabilidade não linear ou escala nanométrica inferida.
- CI a confirmar após publicação.

## Próximo passo

Construir a formulação quântica canônica dos modos, derivar o Wronskiano e identificar condições de estado inicial admissíveis antes de relacionar amplificações clássicas a observáveis.
