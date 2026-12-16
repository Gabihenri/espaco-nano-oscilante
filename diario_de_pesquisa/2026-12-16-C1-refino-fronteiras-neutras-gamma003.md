# 2026-12-16 — refinamento das dez fronteiras neutras C1 (γ = 0,03)

## Pergunta
Os dez brackets de mudança de sinal de μ encontrados na malha local podem ser refinados de modo reprodutível? Qual é a sensibilidade das raízes à tolerância temporal e qual multiplicador atinge a neutralidade?

## Protocolo
- reutilizar exclusivamente os dez brackets homologados no diagnóstico ponto a ponto;
- aplicar bisseção com 24 iterações por raiz;
- calcular cada raiz em duas configurações DOP853:
  - base: rtol=2,3×10⁻¹³, atol=2,3×10⁻¹⁴, 2500 subdivisões máximas por período;
  - estrita: tolerâncias quatro vezes menores e 5000 subdivisões;
- na raiz estrita, registrar expoente, discriminante, multiplicadores e identidade de Liouville;
- verificar mudança estrita de sinal em cada bracket, |μ|≤2×10⁻¹¹, ||λ_dom|−1|≤2×10⁻¹⁰ e testar explicitamente se o ramo neutro é −1;
- reportar deslocamento entre raízes base e estrita.

## Artefatos e homologação
- Verificador: `verificadores/C1_refino_fronteiras_neutras_gamma003.py`.
- Workflow: `.github/workflows/C1-refino-fronteiras-neutras-gamma003.yml`.
- Verificador commit: `41cc252d1a92d35094bc6ce2a497ebb6a54ffac2`.
- Workflow/HEAD executado: `e5484a7c9981fcf1c1c7ecc118ad67dde224ac5f`.
- CI: execução `49817805748`, job `153491695677`, concluída com sucesso.
- Logs completos auditados; 10 linhas ROOT e SUMMARY consistentes com os critérios codificados.

## Resultados refinados
As frequências abaixo são as raízes na configuração estrita. Cada par corresponde às fronteiras esquerda/direita para a amplitude indicada.

| ε | Ω esquerda | Ω direita | deslocamento base–estrita máximo |
|---:|---:|---:|---:|
| 0,7120757568125 | 0,638115389800634 | 0,638134318831805 | 3,353×10⁻¹³ |
| 0,7120757812250 | 0,638111829283100 | 0,638137874957222 | 4,023×10⁻¹³ |
| 0,7120758056375 | 0,638109050824825 | 0,638140649023045 | 3,353×10⁻¹³ |
| 0,7120758300500 | 0,638106692045759 | 0,638143003410261 | 2,682×10⁻¹³ |
| 0,7120758544625 | 0,638104605816882 | 0,638145085247088 | 2,012×10⁻¹³ |

Em todas as dez raízes:
- o multiplicador dominante neutro é `−1` dentro da precisão impressa;
- o multiplicador subdominante é real e negativo, aproximadamente −0,5539;
- |μ|≤5,187×10⁻¹⁶;
- discriminante positivo, aproximadamente 0,199;
- erro máximo de Liouville: 4,552×10⁻¹⁵.

Resumo da CI:
- 10 raízes refinadas;
- 24 iterações de bisseção por raiz;
- deslocamento máximo entre configurações: 4,023×10⁻¹³;
- erro máximo de Liouville: 4,552×10⁻¹⁵.

## Interpretação
Nas dez fronteiras previamente detectadas, a neutralidade ocorre no ramo antiperiódico λ_dom=−1, enquanto o segundo multiplicador permanece dentro do círculo unitário. A estabilidade numérica das frequências sob o refinamento de tolerância é muito alta na escala testada.

Isso caracteriza as dez fronteiras locais amostradas como cruzamentos antiperiódicos do multiplicador dominante. Não demonstra que toda a fronteira global do problema seja composta exclusivamente por tais cruzamentos.

## Limitações
A bisseção refina somente os dez brackets observados. Não exclui tangências, raízes adicionais, componentes estreitas ou fronteiras fora da janela. A concordância entre duas configurações de integração é um teste de sensibilidade numérica, não uma prova matemática de erro absoluto. A classificação antiperiódica vale para estes dez pontos e para o modelo linear amortecido implementado.

## Próximo passo
Investigar a estrutura analítica local do ramo λ=−1, confrontando a monodromia com a condição de traço correspondente e com a representação de Mathieu amortecida. Manter separada essa análise do problema cosmológico completo e da equivalência ADM–ação cúbica, ainda em aberto.
