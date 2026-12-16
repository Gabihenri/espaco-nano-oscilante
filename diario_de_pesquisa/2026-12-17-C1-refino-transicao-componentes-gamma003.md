# Diário — refinamento da transição de componentes positivas em C1 (γ = 0,03)

**Data:** 17/12/2026  
**Trilha:** C1 — benchmark amortecido de Hill/Floquet.

## Motivação

A auditoria do vale (CI 49796896261) encontrou uma componente positiva em ε = 0,7120757324 e duas componentes em ε = 0,71207583005 e 0,7120759277, com classificação concordante em 4096 e 8192 subpassos. O vale entre os máximos ficou em μ = −0,03. O próximo teste refina a amplitude entre esses casos e acrescenta uma terceira resolução temporal.

## Novo protocolo

Nove amplitudes uniformes no intervalo [0,7120757324; 0,7120759277], três resoluções temporais (4096, 8192 e 16384 subpassos), mesma janela e grade espectral da auditoria anterior. O verificador conta componentes de μ>0, estima seus extremos por interpolação linear dos cruzamentos, registra máximos e verifica o determinante da monodromia.

## Estado

Arquivos criados; CI pendente. A interpolação linear e a grade finita são diagnósticos numéricos, não certificação rigorosa dos zeros de μ.

- [Modelo e protocolo](../modelo/C1-refino-transicao-componentes-gamma003.md)
- [Verificador](../verificadores/C1_refino_transicao_componentes_gamma003.py)
- [Workflow](../.github/workflows/C1-refino-transicao-componentes-gamma003.yml)
