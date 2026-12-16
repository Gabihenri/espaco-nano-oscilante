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


## Resultados da execução CI 49701192451

Execução concluída com sucesso; cinco testes passaram. Os logs completos foram inspecionados. Comparação com Arb a 70 dígitos, para escalas de amplitude e partições temporais:

| Escala | Células | Gershgorin | LDL^T |
|---:|---:|---:|---:|
| 4 | 16 | 16/16 | 0/16 |
| 4 | 32 | 32/32 | 0/32 |
| 4 | 64 | 64/64 | 0/64 |
| 8 | 16 | 9/16 | 0/16 |
| 8 | 32 | 21/32 | 0/32 |
| 8 | 64 | 44/64 | 0/64 |
| 12 | 16 | 6/16 | 0/16 |
| 12 | 32 | 15/32 | 0/32 |
| 12 | 64 | 31/64 | 0/64 |
| 16 | 16 | 4/16 | 0/16 |
| 16 | 32 | 11/32 | 0/32 |
| 16 | 64 | 23/64 | 0/64 |

O LDL sem pivoteamento não certificou nenhuma célula da Hessiana intervalar testada e não ampliou a cobertura de Gershgorin. O controle sintético SPD de dimensão 3, no qual Gershgorin falha e LDL certifica, passou; também passaram identidade, exemplo com pivô não positivo, validação de forma e partição temporal. Assim, a implementação demonstra utilidade em um caso sintético controlado, mas não obteve ganho no domínio cosmológico analisado.

A ausência de certificação LDL é inconclusiva: pode decorrer de dependências e largura dos pivôs intervalares, não demonstra autovalor negativo nem instabilidade.

CI: https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49701192451
