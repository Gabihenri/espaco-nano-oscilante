# Etapa 170 — decomposição operacional do vértice escalar

## Motivação

O run [49592102993](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49592102993) foi cancelado pelo limite de 15 minutos. Os logs mostram que o estado físico sem matrizes foi preparado e que a execução entrou em (V_L) escalar, mas não registrou sua conclusão.

Isso não demonstra que a fórmula escalar esteja incorreta. O teste anterior, porém, não localizou qual produto escalar, multiplicação de jatos ou acumulação consome o tempo.

## Estratégia desta etapa

O novo verificador preserva a fórmula escalar geral já alinhada à identidade simbólica da Etapa 158 e corrigida na Etapa 166. Em vez de calcular o vértice inteiro sem marcadores, registra início, fim e duração de:

1. cada produto escalar componente a componente;
2. cada coeficiente (C_i=\omega_j\omega_k-k_j\cdot k_k);
3. cada produto do colchete;
4. a contribuição de cada uma das três parcelas;
5. a acumulação no vértice;
6. o produto final (F=V_L'V_R) e seu teste de paridade.

O workflow tem limite de 15 minutos e não executa contrações matriciais.

## Critérios

- Se uma operação individual não terminar, o log identifica a fronteira operacional que concentra o custo.
- Se (V_L) terminar, mas (V_R) não, a decomposição distingue assimetria entre os dois conjuntos de ondas.
- Se ambos terminarem, o teste de paridade será uma verificação computacional adicional; a igualdade escalar/matricial e a comparação numérica independente continuarão pendentes.

## Estado epistemológico

- **Observado:** a execução anterior foi cancelada durante o cálculo de (V_L) escalar.
- **Em teste:** localização do custo por produtos escalares e parcelas.
- **Não demonstrado:** equivalência física completa, paridade certificada nesta nova execução e coeficientes atualizados (c_4,c_6,c_8).

Nenhum coeficiente antigo é promovido a resultado desta etapa.
