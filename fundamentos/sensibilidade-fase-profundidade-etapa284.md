# Sensibilidade da fase cíclica à profundidade — Etapa 284

## Resultado experimental

Para escala s=12, tempo [-1,1], amplitudes [-12,12]^4, 16 macrocélulas e precisão Arb de 70 dígitos, compararam-se as fases 0 e 1 nas profundidades máximas 3, 4 e 5.

| Prof. | Fase 0: chamadas/cobertura/folhas/inconclusivas | Fase 1: chamadas/cobertura/folhas/inconclusivas |
|---:|---|---|
| 3 | 376 / 10 de 16 / 28 / 48 | 358 / 9 de 16 / 21 / 52 |
| 4 | 664 / 13 de 16 / 104 / 20 | 670 / 14 de 16 / 109 / 16 |
| 5 | 784 / 16 de 16 / 144 / 0 | 766 / 16 de 16 / 141 / 0 |

Menor limite inferior por fase:
- Profundidade 3: fase 0 = 0,0247036188; fase 1 = 0,0041464603.
- Profundidade 4: fase 0 = 0,0000710486; fase 1 = 0,0012663707.
- Profundidade 5: fase 0 = 0,0000710486; fase 1 = 0,0012663707.

Fonte: log do job `depth-audit` da [CI 49715344426](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49715344426).

## Consequência metodológica

Não existe dominância uniforme da fase 1 sobre a fase 0. A escolha da fase deve ser avaliada em função da profundidade e da métrica: cobertura, custo de certificação, número de folhas e folga mínima não são critérios equivalentes.

Na profundidade 5, ambas as fases certificaram as 16 macrocélulas. Esse resultado é restrito à escala e ao domínio acima; não deve ser generalizado para outras escalas, truncagens ou para o modelo físico completo.

## Reprodutibilidade

Verificador: `verificadores/etapa284_sensibilidade_profundidade.py`.  
Workflow: `.github/workflows/etapa284.yml`.  
CI: execução 49715344426, quatro testes aprovados.
