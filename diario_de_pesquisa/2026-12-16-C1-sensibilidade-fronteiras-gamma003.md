# 2026-12-16 — sensibilidades locais das fronteiras neutras C1 (γ = 0,03)

## Validação de entrada
A CI `49807901095` foi aprovada. Na malha local de 81 frequências, as cinco amplitudes exibiram uma componente positiva amostrada. O deslocamento máximo das raízes ao endurecer tolerâncias foi (3,685\times10^{-13}), e o erro máximo de Liouville foi (6,661\times10^{-15}).

## Análise de sensibilidade
Com os cinco pares de fronteiras refinadas, foi calculada a inclinação secante em cada subintervalo e um ajuste quadrático descritivo em variável de amplitude normalizada. Nos dados:
- a fronteira esquerda desloca-se para frequências menores;
- a fronteira direita desloca-se para frequências maiores;
- a largura aumenta estritamente;
- as inclinações secantes em módulo diminuem ao longo da faixa amostrada.

A derivada central descritiva da largura é aproximadamente (2,1860\times10^{2}) por unidade de amplitude. Os ajustes quadráticos não são leis constitutivas: o intervalo de amplitude é muito estreito e contém apenas cinco amostras.

## Verificador
`verificadores/C1_sensibilidade_fronteiras_gamma003.py` reproduz as diferenças finitas, ajustes quadráticos e a identidade entre derivadas da largura e das duas fronteiras. A CI `C1-sensibilidade-fronteiras-gamma003.yml` automatiza a auditoria.

## Estado epistemológico
- **Demonstrado numericamente no intervalo amostrado:** deslocamento oposto das duas fronteiras e crescimento estrito da largura.
- **Caracterização local:** inclinações secantes e coeficientes quadráticos descritivos.
- **Em aberto:** extrapolação fora do intervalo, continuidade global, pontos de retorno, nascimentos ou divisões de componentes e permuta de ramos de Floquet.
