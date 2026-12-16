# 2026-12-16 — refinamento das dez fronteiras neutras C1 (γ = 0,03)

## Pergunta
Os dez brackets de mudança de sinal de \(\mu\) encontrados na malha local podem ser refinados de modo reprodutível? Qual é a sensibilidade das raízes à tolerância temporal e qual multiplicador atinge a neutralidade?

## Protocolo
- reutilizar exclusivamente os dez brackets homologados no diagnóstico ponto a ponto;
- aplicar bisseção com 24 iterações por raiz;
- calcular cada raiz em duas configurações DOP853:
  - base: \(rtol=2,3\times10^{-13}\), \(atol=2,3\times10^{-14}\), 2500 subdivisões máximas por período;
  - estrita: tolerâncias quatro vezes menores e 5000 subdivisões;
- na raiz estrita, registrar expoente, discriminante, multiplicadores e identidade de Liouville;
- verificar mudança estrita de sinal em cada bracket, \(|\mu|\leq2\times10^{-11}\), \(| |\lambda_{dom}|-1 |\leq2\times10^{-10}\), e testar explicitamente se o ramo neutro é \(-1\);
- reportar deslocamento entre raízes base e estrita.

## Artefatos
- Verificador: `verificadores/C1_refino_fronteiras_neutras_gamma003.py`.
- Workflow: `.github/workflows/C1-refino-fronteiras-neutras-gamma003.yml`.
- Verificador commit: `41cc252d1a92d35094bc6ce2a497ebb6a54ffac2`.
- Workflow commit: `e5484a7c9981fcf1c1c7ecc118ad67dde224ac5f`.

## Estado
Os arquivos foram registrados na branch `main`. Na consulta inicial, a API ainda não retornou execução de CI para os commits. Portanto, **não há raízes refinadas homologadas nesta etapa**. Não substituir a CI por resultados locais não reproduzidos.

## Critérios de interpretação
- A bisseção refina somente os dez brackets já observados.
- A concordância entre configurações mede sensibilidade numérica local, não prova ausência de raízes adicionais.
- Se o multiplicador neutro não for \(-1\), interromper a hipótese correspondente e registrar o resultado sem forçar a classificação.
- Mesmo com CI aprovada, tangências e raízes fora dos brackets continuam fora do escopo.

## Próximo passo
Obter a execução do workflow, auditar logs e, se aprovado, registrar as dez raízes, os deslocamentos de tolerância e o sinal efetivo do multiplicador neutro.
