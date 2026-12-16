# Fatoração intervalar LDL^T — Etapa 271

## Objetivo
Comparar o critério suficiente de Gershgorin com uma fatoração \(LDL^T\) sem pivoteamento, executada integralmente em bolas Arb, para a Hessiana truncada das etapas anteriores.

## Critério
Para uma matriz simétrica real \(W\), uma fatoração \(W=LDL^T\) com todos os pivôs diagonais de \(D\) estritamente positivos implica \(W\succ0\). Aqui cada operação é realizada em Arb e cada pivô só é aceito quando seu limite inferior externo é estritamente positivo. Um pivô intervalar que contém zero produz resultado inconclusivo; não prova indefinição.

## Validação de controle
O verificador inclui uma matriz simétrica positiva definida em que Gershgorin não certifica positividade, mas os pivôs LDL são positivos. Também testa a matriz identidade e um exemplo com pivô não positivo. Esses controles validam a lógica algorítmica em dimensão pequena; não substituem a auditoria do modelo cosmológico.

## Experimento
Comparar, em cada célula temporal, se Gershgorin e LDL certificam positividade para \(s=4,8,12,16\), com 16, 32 e 64 células, precisão Arb de 70 dígitos.

## Limites
A fatoração sem pivoteamento pode falhar em certificar uma matriz positiva definida por causa de pivôs intervalares largos ou dependências. A Hessiana intervalar herdada também tem dependências entre entradas. A conclusão positiva é um certificado suficiente; a falha do método é inconclusiva. O resultado permanece restrito à Hessiana truncada e não implica estabilidade dinâmica completa.
