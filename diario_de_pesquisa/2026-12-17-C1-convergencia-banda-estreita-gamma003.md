# Diário — convergência fina da banda estreita C1

**Data:** 17/12/2026  
**Motivação:** CI 49801579192 identificou uma banda positiva em todas as cinco amplitudes e três resoluções temporais com Δω = 10⁻⁶. O objetivo agora é refinar bordas e máximo.

## Protocolo

Malha local com Δω = 2×10⁻⁷ em [0,6380846; 0,6381646], três amplitudes representativas e resoluções temporais de 16384, 32768 e 65536 subpassos. O verificador calcula largura, extremos, máximo parabólico e determinante.

## Estado

Arquivos adicionados; CI pendente. Os estimadores de borda e máximo são interpolados e não constituem prova rigorosa de raízes.

- [Modelo e protocolo](../modelo/C1-convergencia-banda-estreita-gamma003.md)
- [Verificador](../verificadores/C1_convergencia_banda_estreita_gamma003.py)
- [Workflow](../.github/workflows/C1-convergencia-banda-estreita-gamma003.yml)
