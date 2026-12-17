# Catálogo visual — Espaço Nano-Oscilante

**Estado:** catálogo inicial; inventário completo de imagens e renderizados ainda pendente.  
**Objetivo:** organizar gráficos, mapas, diagramas e visualizações do projeto para reprodução, publicação web e futura composição editorial.

## 1. Escopo visual

- espectros e hiatos espectrais;
- curvas de autovalores e coeficientes de perturbação;
- mapas bidimensionais de estabilidade e fronteiras neutras;
- diagramas de modos de Fourier e acoplamentos;
- visualizações de recorrências e truncagens;
- esquemas conceituais de escalas, hipóteses e relações físicas;
- figuras comparativas de convergência, resíduos e precisão numérica.

## 2. Inventário inicial conhecido

| ID provisório | Material | Evidência documental | Situação |
|---|---|---|---|
| ENO-FIG-001 | Mapa bidimensional C1 | Índice/verificadores descrevem mapa Fourier–Hill em grade 9×37, CI registrada | Resultado computacional documentado; localizar script e renderizado canônicos |
| ENO-FIG-002 | Fronteiras neutras Fourier–Hill | Script `C1_fronteira_neutra_fourier_hill_gamma003.py` citado no índice | Script identificado; catalogar saídas gráficas e parâmetros |
| ENO-FIG-003 | Espectros e hiatos para perfis cos(kx) | Etapas 185–186 e documentos de fundamentos | Resultados analíticos e numéricos com escopos distintos; localizar fontes gráficas |
| ENO-FIG-004 | Recorrência racional k=3,4 | Coeficientes exatos e cortes J=4,5,6 concordantes | Resultado computacional/algébrico documentado; figura explicativa a produzir |
| ENO-FIG-005 | Sensibilidade e resíduos C1 | Diversos scripts de validação e expansão assintótica | Há scripts identificados; catalogação de cada gráfico e status individual pendente |

**Nota de integridade:** o inventário é baseado nos índices e READMEs consultados. Não presume que cada script tenha uma figura salva, nem que toda execução citada corresponda a um gráfico publicado.

## 3. Estrutura recomendada

```text
catalogo-visual/
  README.md
  manifest.csv
  fontes/
  editaveis/
  renderizados/
  dados/
  scripts/
```

- `fontes/`: imagens e referências externas com atribuição/licença.
- `editaveis/`: SVG, DOT, Mermaid, TikZ e documentos de origem.
- `renderizados/`: SVG/PDF para publicação e PNG para web.
- `dados/`: CSV/JSON com dados efetivamente usados nas figuras.
- `scripts/`: geradores Python e verificações de consistência.

## 4. Ficha de catalogação

Toda figura deverá registrar ID estável, título, descrição, categoria, estado epistemológico, caminhos dos arquivos editável e renderizado, script, dados, parâmetros com unidades, dependências e versões, autoria, fonte, licença, data, commit e limitações.

Estados permitidos:
- dado/resultado numérico;
- demonstração analítica ilustrada;
- esquema conceitual;
- hipótese ou conjectura;
- figura de literatura;
- diagnóstico de software;
- figura exploratória não homologada.

## 5. Ferramentas recomendadas

- **Python + Matplotlib:** gráficos científicos estáticos, eixos, barras de erro, espectros e mapas.
- **Plotly:** exploração interativa e visualizações incorporáveis no site.
- **NumPy/SciPy:** geração e processamento de dados numéricos.
- **Graphviz:** grafos de dependência, relações e fluxos.
- **Mermaid:** diagramas de processo e arquitetura.
- **SVG/PDF:** preservação vetorial e impressão.
- **Quarto:** relatórios e capítulos reproduzíveis em Markdown com execução Python.

## 6. Regras científicas para gráficos

1. Não suavizar, interpolar ou extrapolar sem declarar o método.
2. Identificar unidades, escalas, parâmetros e domínio.
3. Distinguir dado calculado, aproximação, ajuste e conjectura.
4. Registrar resolução de malha, tolerâncias e método numérico.
5. Preservar dados brutos e script que gerou cada figura.
6. Não converter parâmetros adimensionais em grandezas físicas sem escala dimensional justificada.
7. Não transformar uma visualização em evidência de validade cosmológica.

## 7. Integração futura

A CI poderá executar geradores, testes de regressão, verificação de arquivos e construção de relatórios Quarto. Os artefatos renderizados poderão alimentar o site e os capítulos, desde que a versão esteja vinculada ao commit e aos dados de origem.

## 8. Histórico

- 2026-12-17: catálogo inicial criado a partir da auditoria dos índices, simulações e verificadores. Nenhum código de simulação ou dado científico foi modificado nesta etapa.
