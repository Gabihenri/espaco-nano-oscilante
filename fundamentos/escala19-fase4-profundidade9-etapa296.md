# Certificação intervalar em escala s=19 — Etapa 296

## Escopo

Este documento registra o resultado do procedimento de cobertura intervalar executado com:

- (s=19);
- fase cíclica 4;
- profundidade máxima 9;
- intervalo temporal ([-1,1]);
- 16 macrocélulas iniciais;
- rotina `cover_phase` do módulo `etapa283_fase_ciclica.py`;
- aritmética Arb com `python-flint==0.9.0`.

## Dados certificados

A execução reproduzida pela CI 49723097375 produziu:

[
N_{\rm chamadas}=5758,\qquad
N_{\rm raízes}=16,\qquad
N_{\rm cobertura}=16,
]
[
N_{\rm folhas\ certificadas}=973,\qquad
N_{\rm inconclusivas}=0.
]

O menor limite inferior retornado foi

[
0.001035316216525224479762865537356217344884859437141204994984584770120658,
]

representado pelo Arb como intervalo estreito em torno do valor impresso no log. O relatório indica lista vazia de raízes pendentes.

## Significado lógico

O resultado atesta que, para as expressões intervalares avaliadas pelo código, a subdivisão executada conseguiu certificar todas as 16 macrocélulas dentro da profundidade máxima escolhida, sem folhas inconclusivas. O limite inferior mínimo relatado é estritamente positivo.

A conclusão não deve ser ampliada além do domínio computacional: não é prova de estabilidade física global, não cobre automaticamente o modelo não truncado, não estabelece controle uniforme em todo o tempo e não substitui a auditoria independente da derivação das expressões inseridas no verificador.

## Testes

A CI executou quatro testes: configuração fixa; contabilização de todas as células iniciais; validade das contagens; e presença de limite inferior quando existem certificados. Todos passaram. Esses testes não validam independentemente a implementação matemática de `cover_phase` ou a modelagem física.

## Reprodutibilidade

- Verificador: `verificadores/etapa296_escala19_fase4_profundidade9.py`
- Workflow: `.github/workflows/etapa296.yml`
- Execução: https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49723097375
- HEAD auditado: `9b6f407b8171b8e1f9dbd6a1739566db5b79d366`
