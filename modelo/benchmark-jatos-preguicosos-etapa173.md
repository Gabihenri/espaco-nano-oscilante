# Etapa 173 — benchmark preguiçoso com teste corrigido

## Correção motivada pela Etapa 172

O teste da Etapa 171 aplicava `sp.expand` a árvores `Add` criadas com `evaluate=False`. O diagnóstico da Etapa 172 mostrou que a árvore permanecia não avaliada, embora a diferença em relação ao coeficiente inteiro esperado fosse exatamente zero.

A Etapa 173 substitui essa comparação por `sp.simplify(a-b)==0`, preservando a representação preguiçosa durante o teste.

## Escopo

O workflow repete a construção de (V_L), (V_R) e (F=V_L'V_R), com tempos por parcela. O teste unitário corrigido valida apenas soma e convolução truncada.

## Limites

Mesmo que o workflow conclua, o resultado não certifica paridade, equivalência escalar/matricial ou coeficientes finais. Essas verificações exigem uma etapa separada, incluindo confronto numérico independente.
