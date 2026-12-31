# 31/12/2026 — Auditoria da falha de habilitação do GitHub Pages

## Objetivo

Investigar a falha da publicação do site observada após a integração do PR #6, sem alterar o modelo matemático nem confundir infraestrutura editorial com validação científica.

## Estado verificado

- Branch consultada: `main`.
- HEAD consultado: `64ec46049dd6fffd8c37968831f084c70b233e9a`.
- PR #6, “Habilitar GitHub Pages no workflow de publicação”: integrado em 30/12/2026.
- Workflow: `.github/workflows/pages.yml`.
- Execução inspecionada: [run 52854280895](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/52854280895).
- Job: `deploy`, ID `163619421360`, conclusão `failure`.

## Diagnóstico sustentado pelo log

O job concluiu checkout e falhou na etapa `actions/configure-pages@v5`. O log contém:

- `Get Pages site failed. Error: Not Found`;
- `Create Pages site failed. Error: Resource not accessible by integration`.

O PR #6 acrescentou `enablement: true`, mas não forneceu credencial não padrão à action. A revisão automatizada no próprio PR identificou que a habilitação inicial exige um token diferente de `GITHUB_TOKEN`; o token padrão não consegue criar o site, mesmo com `pages: write`.

Assim, a falha não demonstra defeito no conteúdo HTML, no artefato ou no código científico: o job nem chegou às etapas de preparação e publicação do artefato.

## Correção operacional recomendada

**Caminho preferencial e de menor privilégio:** habilitar uma vez o GitHub Pages nas configurações do repositório, selecionando a origem de publicação por GitHub Actions. Depois, remover `enablement: true` do workflow e manter o fluxo padrão com `GITHUB_TOKEN`, `pages: write` e `id-token: write`.

Alternativa, somente se a habilitação automatizada for requisito explícito: fornecer à action um token de escopo mínimo, armazenado como secret e com permissão administrativa necessária para habilitar Pages. Não criar nem registrar token neste estudo.

## Verificação pendente

A consulta de execuções associadas ao commit HEAD `64ec460...` não retornou execução `push` para esse commit. Portanto, não há confirmação de publicação bem-sucedida nem URL operacional validada nesta auditoria.

Após a habilitação manual e a correção do workflow, exigir:
1. execução concluída com sucesso;
2. artefato Pages criado;
3. deploy concluído;
4. URL pública respondendo;
5. verificação dos links e recursos estáticos.

## Classificação

- **Demonstrado:** causa imediata da falha da execução 52854280895, conforme log e revisão do PR #6.
- **Pendente:** habilitação do Pages nas configurações do repositório e execução de validação posterior.
- **Fora do escopo:** qualquer conclusão sobre validade física ou matemática da hipótese Espaço Nano-Oscilante.

Nenhuma alteração foi feita no modelo científico ou no workflow nesta auditoria.
