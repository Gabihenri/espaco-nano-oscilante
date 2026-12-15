# Etapa 165 — derivada angular por propagação de duais numéricos

## Estado de entrada

HEAD confirmado: `53b2c05a4efad588f985d9e32346782fe86d5bad`.

A execução integrada ainda não havia produzido conclusão. O avaliador numérico da Etapa 156 calculava a derivada angular por `mp.diff(lambda theta: vertices(z, theta)[0], 0)`; as derivadas em (z) de (F) incidiam, portanto, sobre uma função que já continha diferenciação numérica interna.

## Implementação

No arquivo `verificadores/comparacao_numerica_assinada_etapa156.py` foi introduzida a classe `DualMP`, com par ((x,x')) e regra de produto
[
(x,x')(y,y')=(xy,x'y+xy').
]
A raiz quadrada usa
[
(sqrt{x})' = rac{x'}{2sqrt{x}}.
]

A derivada angular é propagada pelos vetores. Em particular:
[
s=(S_0x,S_0y,0),
]
[
partial_\theta s=
(Sdot\,x-S_0y,;Sdot\,y+S_0x,;0).
]
As derivadas das normas, polarizações, energias e do vértice são então obtidas pelas regras duais. O vértice é avaliado pela identidade escalar demonstrada na Etapa 158.

A nova função `F(z)` não chama `mp.diff` em (	heta). A diferenciação em (z) para extrair Taylor continua externa. A rotina antiga foi mantida como `F_nested_reference`, exclusivamente para confronto pontual em (z=0.1) e (z=0.3).

O verificador da Etapa 159 foi atualizado para exigir que o novo avaliador dual concorde com a referência aninhada nesses dois pontos, antes de comparar (c_4,c_6,c_8).

## Estado da validação

A implementação foi publicada, mas ainda não foi executada com sucesso pelo CI nesta etapa. Portanto:
- derivação angular sem `mp.diff` interno: **implementada por construção**;
- equivalência numérica com a rotina histórica: **teste automatizado adicionado, pendente de execução**;
- concordância de (c_4,c_6,c_8): **pendente**;
- certificação exata dos coeficientes: **não realizada**.

Não há novo resultado físico ou matemático certificado nesta etapa.
