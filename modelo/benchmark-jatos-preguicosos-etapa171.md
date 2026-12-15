# Etapa 171 — aritmética preguiçosa dos jatos

## Evidência da Etapa 170

O run [49596296116](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49596296116) foi cancelado após 15 minutos. Os logs mostram que:
- o termo (4iC_i[\cdots]) da primeira parcela de (V_L) levou 317,5 s;
- produtos e acumulações anteriores também tiveram custos de dezenas de segundos;
- a segunda parcela avançou, mas a contribuição final foi interrompida pelo limite.

A causa operacional provável é a expansão/reescrita repetida de coeficientes simbólicos durante a convolução dos jatos. Isso é uma hipótese de engenharia sustentada pelos tempos, não um teorema sobre a expressão.

## Intervenção

O verificador da Etapa 171:
1. carrega a construção física existente, sem alterar sua cinemática;
2. testa a soma e a convolução em um exemplo exato pequeno;
3. substitui localmente os métodos de soma e produto de `Jet` por versões que constroem árvores `Add` sem expansão;
4. calcula (V_L), (V_R) e (F=V_L'V_R), registrando o tempo por parcela.

Não chama `simplify`, `expand` ou `cancel` nos coeficientes completos durante a montagem do vértice.

## Limites

Mesmo que a construção termine, isso não prova igualdade com a formulação matricial. A forma preguiçosa também pode reter expressões grandes e exigir uma etapa posterior de redução algébrica. A paridade exata de (F), a comparação independente e os coeficientes (c_4,c_6,c_8) continuam pendentes.

## Estado epistemológico

- **Observado:** expansão/contração simbólica tem custo dominante em operações específicas.
- **Em teste:** se a aritmética preguiçosa reduz esse custo sem alterar a convolução formal.
- **Não certificado:** paridade nesta execução, equivalência escalar/matricial e coeficientes do produto (F).
