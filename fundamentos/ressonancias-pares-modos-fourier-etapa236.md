# Classificação algébrica das ressonâncias de pares de modos — Etapa 236

## 1. Pergunta

A Etapa 235 mostrou que a contagem genérica de quatro canais totais pode aumentar quando há relações especiais entre os vetores. Esta etapa formula uma condição necessária e suficiente, sem pressupor independência linear ou não colinearidade.

## 2. Critério exato

Seja
\[
\mathcal S(\mathbf p,\mathbf q)
=\{\mathbf p,-\mathbf p,\mathbf q,-\mathbf q\}_{\rm distintos}.
\]
Para a saída \(\mathbf g=\mathbf p+\mathbf q\), o conjunto completo de canais ordenados é
\[
\boxed{
\mathcal C_{+}
=\{(\mathbf r,\mathbf s)\in\mathcal S^2:
\mathbf r+\mathbf s=-(\mathbf p+\mathbf q)\}.
}
\]
Para a saída conjugada \(-\mathbf g\), os canais são exatamente
\[
\mathcal C_{-}
=\{(-\mathbf r,-\mathbf s):
(\mathbf r,\mathbf s)\in\mathcal C_{+}\}.
\]
Logo \(|\mathcal C_+|=|\mathcal C_-|\), inclusive nos casos degenerados, desde que o modo zero seja mantido no conjunto e tratado como saída separada quando necessário.

Este critério é necessário e suficiente por definição de fechamento. Ele é a forma segura de classificar qualquer rede; uma fórmula simplificada exige hipóteses adicionais sobre \(\mathbf p,\mathbf q\).

## 3. Decomposição das condições ressonantes

Todo par não ordenado de elementos de \(\{\pm\mathbf p,\pm\mathbf q\}\) pertence a uma das dez classes:
\[
\begin{gathered}
(\mathbf p,\mathbf p),\ (-\mathbf p,-\mathbf p),\
(\mathbf q,\mathbf q),\ (-\mathbf q,-\mathbf q),\
(\mathbf p,\mathbf q),\ (\mathbf p,-\mathbf q),\
(-\mathbf p,\mathbf q),\ (-\mathbf p,-\mathbf q),\
(\mathbf p,-\mathbf p),\ (\mathbf q,-\mathbf q).
\end{gathered}
\]
Uma classe contribui precisamente quando sua soma vetorial é \(-\mathbf p-\mathbf q\). Explicitamente, as condições são:
- \((\mathbf p,\mathbf p)\): \(\mathbf q=-3\mathbf p\);
- \((-\mathbf p,-\mathbf p)\): \(\mathbf q=\mathbf p\);
- \((\mathbf q,\mathbf q)\): \(\mathbf p=-3\mathbf q\);
- \((-\mathbf q,-\mathbf q)\): \(\mathbf p=\mathbf q\);
- \((\mathbf p,\mathbf q)\): \(\mathbf p+\mathbf q=0\);
- \((\mathbf p,-\mathbf q)\): \(\mathbf p=0\);
- \((-\mathbf p,\mathbf q)\): \(\mathbf q=0\);
- \((-\mathbf p,-\mathbf q)\): sempre;
- \((\mathbf p,-\mathbf p)\) e \((\mathbf q,-\mathbf q)\): \(\mathbf p+\mathbf q=0\).

Quando os dois elementos do par são distintos, a classe não ordenada representa dois canais ordenados. Quando são iguais, representa apenas um. Se vetores de entrada coincidem, classes distintas da lista podem descrever o mesmo par físico; por isso a deduplicação deve ocorrer sobre os próprios vetores antes de contar canais. A implementação por conjunto faz exatamente isso.

## 4. Consequências

1. **Regime sem ressonâncias adicionais:** somente a classe \((-\mathbf p,-\mathbf q)\) e sua reversão contribuem; há dois canais por saída, quatro ao somar os sinais de \(\mathbf g\).
2. **Ressonância \(\mathbf q=-3\mathbf p\):** a classe \((\mathbf p,\mathbf p)\) adiciona um canal diagonal; são três por saída.
3. **Ressonância simétrica \(\mathbf p=-3\mathbf q\):** a classe \((\mathbf q,\mathbf q)\) adiciona um canal diagonal.
4. **Coincidência \(\mathbf p=\mathbf q\):** a deduplicação reduz \(\mathcal S\) a \(\{\pm\mathbf p\}\); há um canal por saída não nula.
5. **Saída zero \(\mathbf p+\mathbf q=0\):** os pares opostos produzem modo tensorial zero; o setor não é o tensor TT não homogêneo tratado nas etapas anteriores.

As condições podem sobrepor-se em casos como vetores nulos. Nessas interseções não se somam multiplicidades de rótulos: conta-se o conjunto efetivo de pares ordenados de vetores.

## 5. O que o critério não resolve

O fechamento vetorial classifica canais cinemáticos, não o valor do kernel. Um canal pode ser anulado pela contração TT, por relações de polarização ou por condições dinâmicas. Também não fixa fatores de volume, normalização de Fourier em caixa ou no contínuo, nem a prescrição do modo homogêneo.

Em particular, a classificação não autoriza substituir a soma ordenada por uma soma não ordenada com fator universal. O kernel lapse–shift pode distinguir os slots.

## 6. Verificação

O verificador:
- enumera os modos físicos como conjunto;
- testa as dez classes possíveis de pares;
- compara a cobertura das classes com a enumeração direta;
- verifica igualdade de contagens entre saídas conjugadas;
- testa ressonâncias \(\mathbf q=-3\mathbf p\) e \(\mathbf p=-3\mathbf q\), coincidência e modo zero;
- faz uma varredura exata em uma rede finita de vetores inteiros.

A varredura finita é um teste de regressão da implementação, não prova independente sobre todos os vetores reais. A condição necessária e suficiente decorre diretamente do fechamento acima.

## 7. Classificação

**Demonstrado:** critério exato de fechamento para qualquer par de vetores; conjugação bijetiva entre as duas saídas; decomposição em dez classes de pares e condições de ressonância correspondentes, com deduplicação dos modos coincidentes.

**Em aberto:** soma completa em redes/contínuo com normalização física, modo tensorial zero, projeção TT para todos os canais, e reconstrução da ação ADM total. Não se conclui equivalência ADM–variacional nem compatibilidade FLRW global.

## 8. Reprodução

Executar `python verificadores/ressonancias-pares-modos-fourier-etapa236.py`.
