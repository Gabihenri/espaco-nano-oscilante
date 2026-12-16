# Diário — janela espectral e máximos concorrentes (γ = 0,03)

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet amortecido.

## Resultado antecedente

A CI [49781490373](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49781490373) aprovou a interpolação subgrade: curvaturas 0,3634898463; 0,3634881889; 0,3634885704 nas três resoluções. Diferença máxima 1,66×10⁻⁶; segundas diferenças positivas e estáveis. O máximo contínuo/global, porém, não foi certificado.

## Novo experimento

Foi criado um teste de sensibilidade à janela espectral (meias-larguras 0,06–0,24), mantendo espaçamento-alvo constante. O verificador registra máximos locais positivos, diferença entre os dois maiores, posição do pico em relação às bordas e curvatura do ajuste em amplitude.

- [Modelo e critérios](../modelo/C1-janela-espectral-maximos-concorrentes-gamma003.md)
- [Verificador](../verificadores/C1_janela_espectral_maximos_concorrentes_gamma003.py)
- [Workflow](../.github/workflows/C1-janela-espectral-maximos-concorrentes-gamma003.yml)

## Estado

Aguardando CI. A contagem de picos é feita em grade finita e não é uma prova de unicidade de máximo contínuo. Não há inferência de ressonância física para o Espaço Nano-Oscilante.
