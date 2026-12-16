# Estrutura efetiva da árvore adaptativa em s=20 — Etapa 300

## Pergunta

O limite máximo de profundidade 10 configurado na Etapa 299 foi efetivamente utilizado? A igualdade dos totais entre profundidades 9 e 10 poderia ocultar subdivisões adicionais em alguns ramos?

## Método

O verificador `etapa300_rastreamento_arvore_s20.py` instrumenta a recursão adaptativa da rotina-base para fases 0 e 1 em s=20. Registra nós e folhas por nível, profundidade máxima por macrocélula, coordenadas escolhidas para subdivisão, folhas certificadas/inconclusivas e chamadas ao certificador.

Para cada macrocélula, o resultado instrumentado é comparado com a rotina original `cover_phase`, incluindo os campos de resultado comparados pelo programa e a contagem de chamadas. A CI executa cinco testes estruturais e de equivalência observacional.

## Resultado

A CI [49728596906](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49728596906) foi aprovada. Nas duas fases foram observados 16/16 macrocélulas cobertas, 1267 folhas certificadas, nenhuma inconclusiva e 7522 chamadas ao certificador. A profundidade máxima real foi 9, embora o limite configurado fosse 10.

Os histogramas agregados de nós por nível foram:

- Fase 0: 16, 26, 48, 92, 168, 280, 472, 584, 568, 264 (níveis 0 a 9).
- Fase 1: 16, 26, 48, 92, 176, 288, 464, 600, 552, 256 (níveis 0 a 9).

Os histogramas agregados de folhas por nível foram:

- Fase 0: 3, 2, 2, 8, 28, 44, 180, 300, 436, 264.
- Fase 1: 3, 2, 2, 4, 32, 56, 164, 324, 424, 256.

As divisões por coordenada foram, respectivamente, fase 0: {0: 396, 1: 383, 3: 472}; fase 1: {0: 364, 1: 395, 3: 492}. As distribuições por macrocélula estão registradas no diário da Etapa 300.

## Inferência permitida

O resultado explica a igualdade observada entre profundidades máximas 9 e 10 na Etapa 299: nenhuma ramificação precisou alcançar o nível 10. Também mostra que fases com totais globais iguais podem apresentar árvores adaptativas distintas em sua estrutura interna.

Não se deve concluir que profundidade 10 seja desnecessária em outras escalas, fases, partições ou parâmetros. Tampouco o sucesso do rastreamento prova independentemente a correção da rotina-base: a comparação é de equivalência observacional para os campos explicitamente confrontados.

## Reprodutibilidade

- Verificador: `verificadores/etapa300_rastreamento_arvore_s20.py`
- Workflow: `.github/workflows/etapa300.yml`
- CI: https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49728596906
- Commit instrumentado: `7a0467cc4b75406f4d02ff815780f1baa8d88a94`
