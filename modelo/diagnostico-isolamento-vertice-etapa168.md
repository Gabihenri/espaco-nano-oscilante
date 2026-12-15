# Etapa 168 — isolamento do gargalo de contração dos vértices

## Diagnóstico observado

A execução integrada da Etapa 167 (run [49587368324](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49587368324), commit `662d3b326fa44ba254477ff059aefee9c3420ee0`) foi cancelada pelo limite de 15 minutos. Os logs recuperados mostram:

- imports cinemáticos e algébricos concluídos;
- jatos cinemáticos e vetores com derivadas angulares construídos;
- normas formais e teste de paridade concluídos;
- polarizações normalizadas;
- ondas montadas;
- última mensagem: `ETAPA154: ondas montadas; iniciando vértice esquerdo matricial`.

Assim, a evidência localiza o gargalo na chamada `alg.vertex3(waves_left, ...)`, antes da conclusão do vértice esquerdo matricial. Não há evidência de erro matemático nessa execução.

## Alteração controlada

O módulo físico recebeu a opção de ambiente `ENO_SKIP_PHYSICAL_MATRIX=1). Quando ativada, preserva a construção dos vetores e das ondas, mas omite somente as contrações matriciais `VL`, `VR` e `F`. O comportamento padrão permanece inalterado.

Foi criado um verificador independente que ativa essa opção e calcula primeiro o vértice esquerdo escalar, depois o direito escalar, e por fim testa a paridade de `F`. O objetivo é medir se a representação por produtos escalares contorna o gargalo observado.

## Critérios de interpretação

- Se as duas contrações escalares concluírem e `F` for par, teremos evidência computacional de viabilidade da rota escalar e poderemos planejar comparações matriciais menores e localizadas.
- Se a contração escalar também exceder o limite, será necessário decompor os produtos escalares e a simplificação dos coeficientes em blocos ainda menores.
- Esta etapa, por si só, não demonstra equivalência escalar/matricial dos vértices físicos completos, nem certifica os coeficientes numéricos `c4,c6,c8`.

## Estado epistemológico

- **Observado:** o cálculo matricial do vértice esquerdo é o ponto em que a execução integrada parou.
- **Em teste:** custo e consistência da rota escalar isolada.
- **Ainda não certificado:** igualdade física completa entre as rotas escalar e matricial e valores atualizados de `c4,c6,c8`.
