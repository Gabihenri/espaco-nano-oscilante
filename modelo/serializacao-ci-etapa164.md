# Etapa 164 — serialização das execuções integradas

## Estado observado

HEAD de entrada: `d38b8dda60410a973bba833c7db0f2b3383191a8`.

As três execuções `49580215152`, `49581437866` e `49581456697` estavam simultaneamente ativas. Em todas, checkout, configuração Python e instalação de dependências haviam terminado; o passo de comparação integrada permanecia ativo. O endpoint de download de logs retornou 404 enquanto os jobs estavam ativos, portanto não havia saída de execução disponível para localizar o gargalo.

## Alteração

Adicionei ao workflow `.github/workflows/verificar-etapa159.yml`:

```yaml
concurrency:
  group: verificacao-vertice-escalar
  cancel-in-progress: true
```

Assim, execuções futuras desse workflow compartilham um único grupo: uma nova execução cancela a anterior em vez de competir por CPU e memória com ela. Isso evita que disparos consecutivos dos commits de instrumentação agravem o custo computacional ou confundam o diagnóstico.

Commit: `4b38c918c1530b99298162fe9d85284f2378641e`.

## Limites

A serialização é uma medida operacional, não uma otimização do algoritmo. O passo de comparação ainda contém a diferenciação aninhada descrita na Etapa 162. A substituição por derivação angular propagada analiticamente permanece como próxima intervenção matemática/computacional.

Não há aprovação do teste integrado nem nova certificação dos coeficientes nesta etapa.
