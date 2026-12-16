# Auditoria comparativa das fases 0 e 1 em s=20, profundidade 10 — Etapa 299

## Escopo

Reexecução de `cover_phase` para as fases cíclicas 0 e 1, escala s=20, profundidade máxima 10, domínio temporal [-1,1] e 16 macrocélulas iniciais. A implementação está em `verificadores/etapa299_fases01_escala20_profundidade10.py`; a rotina-base está em `verificadores/etapa283_fase_ciclica.py`.

## Resultados

| Fase | Chamadas | Macrocélulas cobertas | Folhas certificadas | Inconclusivas | Menor limite inferior |
|---:|---:|---:|---:|---:|---:|
| 0 | 7522 | 16/16 | 1267 | 0 | 0,00004126461941910122326343897627957810465634481311046928172746626574107760 |
| 1 | 7522 | 16/16 | 1267 | 0 | 0,002810000512626380543982897664207407706328604696869724341633433047397335 |

As duas fases tiveram lista vazia de raízes pendentes. Os quatro testes automatizados passaram na [CI 49727639995](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49727639995).

## Comparação de profundidade

Na Etapa 298, as fases 0 e 1 em s=20 e profundidade 9 já apresentavam exatamente os mesmos totais: 7522 chamadas, 1267 folhas certificadas, cobertura 16/16, zero inconclusivas e os mesmos limites inferiores. A execução em profundidade 10 não modificou esses números.

A leitura mais restrita é que a profundidade adicional não foi necessária para alterar a certificação neste caso concreto. Não se conclui que a profundidade 10 seja inútil em outras escalas, fases, partições ou configurações.

## Significado lógico

O resultado certifica apenas as expressões intervalares e o domínio efetivamente processados pelo código, sob os parâmetros registrados. Cobertura integral indica que o procedimento encerrou as 16 macrocélulas sem pendências.

Os testes estruturais não provam independentemente a correção matemática de `cover_phase`. A execução tampouco demonstra estabilidade física global, positividade da Hessiana não truncada, controle uniforme em tempo contínuo ou validade de derivações que ainda não passaram por auditoria independente.

## Conclusão

A fase 1 mantém a maior folga mínima, empatada com a fase 0 no menor custo observado. Não houve ganho observável ao passar da profundidade 9 para 10. A fase 1 permanece uma candidata preferencial local, não uma fase ótima em sentido geral.

## Reprodutibilidade

- Verificador: `verificadores/etapa299_fases01_escala20_profundidade10.py`
- Workflow: `.github/workflows/etapa299.yml`
- CI: https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49727639995
- Commit de código auditado: `652e6a586dc3904a201903a6c68aed1b41b26ce1`
