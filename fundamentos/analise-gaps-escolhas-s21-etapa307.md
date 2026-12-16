# Análise dos gaps e das escolhas adaptativas — Etapa 307

## 1. Objeto

Este documento formaliza a leitura quantitativa dos registros produzidos pelo verificador `etapa307_gaps_escolhas_s21.py`. A análise é restrita à execução com escala s=21, fases 0 a 4, 16 macrocélulas por fase e profundidade máxima 10.

Em cada decisão, a rotina avalia três candidatos. Denotando os scores ordenados por (S_{(1)}\geq S_{(2)}\geq S_{(3)}), o gap registrado é
\[
\Delta=S_{(1)}-S_{(2)}.
\]
O score é calculado a partir dos limites inferiores certificados dos dois filhos de uma subdivisão. Como os valores são objetos Arb, a interpretação numérica deve respeitar seus enclosures intervalares.

## 2. Frequências observadas

Foram 9.190 decisões. A distribuição agregada das escolhas foi: coordenada 0, 3.071; coordenada 1, 2.564; coordenada 2, 208; coordenada 3, 3.347; coordenada 4, zero.

Em contraste, as presenças entre candidatos foram: coordenada 0, 5.595; coordenada 1, 5.588; coordenada 2, 5.301; coordenada 3, 5.510; coordenada 4, 5.576.

A diferença entre presença e vitória é particularmente nítida para a coordenada 4: 5.576 aparições sem vitória. A observação não autoriza concluir que a coordenada 4 seja globalmente inferior. A geração de candidatos é dependente da fase, da raiz e da profundidade; os estados visitados são, por sua vez, endógenos às escolhas anteriores.

## 3. Separação dos scores

Os cinco gaps mínimos globais por fase foram positivos na execução. O menor foi o da fase 1, aproximadamente (4,79648\times10^{-5}). As medianas inferiores globais ficaram entre aproximadamente 0,0701 e 0,0849. Não houve gap exatamente zero em nenhuma fase.

A ausência de empate exato é uma constatação finita sobre a árvore observada. Não implica que empates sejam impossíveis em outras células, escalas ou fases. Além disso, um gap pequeno pode tornar a escolha sensível a alterações nos enclosures, na parametrização ou na precisão; a análise atual não quantifica essa sensibilidade.

## 4. Reprodutibilidade e relação com a rotina-base

A CI [49754532623](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49754532623) concluiu com sucesso. Os sete testes passaram. A execução recuperou 80/80 macrocélulas, 9.270 folhas certificadas, nenhuma inconclusiva e 55.220 chamadas. A comparação explícita dos mínimos da rotina-base com os mínimos reconstruídos pela instrumentação foi aprovada.

Essa concordância é uma verificação de fidelidade do rastreamento em relação à rotina de referência. Como ambos compartilham a mesma rotina-base e a mesma lógica de certificação, ela não é uma prova independente da correção matemática do certificador.

## 5. Próximo experimento recomendado

A próxima etapa deve testar a sensibilidade da escolha sem modificar a rotina-base: executar políticas alternativas de desempate/ordenação ou perturbações controladas na regra de candidatos, em cópias experimentais isoladas, comparando cobertura, número de folhas, chamadas, mínimos certificados e estabilidade das escolhas. Deve-se preservar uma execução de referência idêntica para comparação pareada.

Antes de qualquer interpretação de robustez, é necessário definir exatamente quais mudanças são admissíveis e garantir que a comparação não altere inadvertidamente o conjunto matemático certificado. A coordenada 4 deve ser incluída em um experimento controlado, não eliminada por inferência baseada apenas na frequência observada.

## 6. Limites científicos

Os dados não resolvem a equivalência entre a ação ADM completa e a ação cúbica, não substituem a análise das restrições e das equações de movimento, e não estabelecem estabilidade física global ou validade cosmológica. Permanecem vigentes as classificações anteriores: Etapa 178 pendente sem aprovação integral; Etapa 179 bloqueada.
