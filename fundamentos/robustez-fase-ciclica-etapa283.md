# Robustez da fase cíclica da seleção adaptativa — Etapa 283

## Definição operacional

Na bisseção adaptativa com orçamento k=3, em cada nó inconclusivo são avaliadas três coordenadas dentre as cinco disponíveis. A fase cíclica altera o deslocamento determinístico da janela de candidatas. Para cada coordenada candidata, os dois filhos são certificados por aritmética intervalar; escolhe-se a divisão cujo pior limite inferior de Gershgorin é máximo. Os resultados dos filhos selecionados são reutilizados na recursão.

## Configuração auditada

- Escala: s=12.
- Tempo: [-1,1], dividido em 16 macrocélulas.
- Amplitudes: [-12,12]^4.
- Profundidade máxima: 4.
- Precisão: Arb, 70 dígitos.
- Fases: 0, 1, 2, 3 e 4.

## Comparação

| Fase | Chamadas | Cobertura | Certificadas | Inconclusivas | Menor limite inferior |
|---:|---:|---:|---:|---:|---:|
| 0 | 664 | 13/16 | 104 | 20 | 0,0000710486 |
| 1 | 670 | 14/16 | 109 | 16 | 0,0012663707 |
| 2 | 664 | 13/16 | 100 | 24 | 0,0012663707 |
| 3 | 664 | 12/16 | 100 | 24 | 0,0000710486 |
| 4 | 664 | 12/16 | 100 | 24 | 0,0000710486 |

Fonte primária: log do job `phase-audit` da [CI 49714302630](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49714302630).

## Interpretação correta

A fase 1 apresenta o melhor compromisso observado: +1 macrocélula coberta frente à fase 0, com seis chamadas adicionais. A dependência da cobertura com a fase demonstra que reportar somente k=3, sem informar a fase, é insuficiente para reproduzir integralmente o resultado.

A seleção da fase 1 é apenas uma decisão operacional provisória para esta configuração. Não há demonstração de que ela seja ótima para outros domínios ou parâmetros.

## O que não foi demonstrado

- Positividade da Hessiana em todo o domínio: três macrocélulas permanecem sem certificado na fase 1.
- Instabilidade nas regiões inconclusivas.
- Robustez para outras escalas, profundidades, truncagens ou modelos.
- Superioridade universal da fase 1.

## Reprodutibilidade

Verificador: `verificadores/etapa283_fase_ciclica.py`.  
Workflow: `.github/workflows/etapa283.yml`.  
Execução homologada: `49714302630`, quatro testes aprovados.
