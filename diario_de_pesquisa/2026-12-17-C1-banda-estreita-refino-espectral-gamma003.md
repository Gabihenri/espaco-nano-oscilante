# Diário — refinamento espectral local da banda estreita C1

**Data:** 17/12/2026  
**Motivação:** CI 49799255691 mostrou que a banda próxima de ω ≈ 0,6381166 é sub-resolvida pela grade global e sensível à resolução temporal.

## Protocolo aberto

A nova auditoria restringe a janela a [0,6380366; 0,6381966], usa Δω = 10⁻⁶, cinco amplitudes entre 0,7120757568125 e 0,7120758544625 e três resoluções temporais (8192, 16384 e 32768 subpassos). Serão registrados número de componentes positivas, largura interpolada, máximo e erro do determinante.

## Estado

Arquivos adicionados; CI pendente. O teste pretende avaliar a resolução numérica da pequena banda, não provar a existência de uma bifurcação contínua ou de ressonância física.

- [Modelo e protocolo](../modelo/C1-banda-estreita-refino-espectral-gamma003.md)
- [Verificador](../verificadores/C1_banda_estreita_refino_espectral_gamma003.py)
- [Workflow](../.github/workflows/C1-banda-estreita-refino-espectral-gamma003.yml)
