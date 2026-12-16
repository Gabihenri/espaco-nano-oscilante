# Diário — auditoria do pequeno expoente do segundo pico (γ = 0,03)

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet amortecido.

A varredura anterior reduziu o intervalo operacional para ε∈(0,7120757324; 0,7120759277], mas o expoente do segundo máximo no primeiro ponto detectado é da ordem de 10⁻¹⁰–10⁻⁹. Foi executada auditoria com nove amplitudes no intervalo, duas malhas espectrais (espaçamentos 1,25×10⁻⁵ e 6,25×10⁻⁶), 16384/32768 subpassos temporais e seis limiares explícitos: 0, 10⁻⁹, 10⁻⁸, 2×10⁻⁸, 5×10⁻⁸ e 10⁻⁷.

**CI:** [49790646233 — sucesso](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49790646233). O job terminou com exit code de sucesso e imprimiu a conclusão da auditoria.

## Resultados

- Limiar zero: primeiro índice 1 em três configurações; índice 0 em uma. Não há unanimidade.
- Limiar 10⁻⁹: primeiro índice 1 nas quatro configurações.
- Limiar 10⁻⁸: primeiro índice 4 nas quatro configurações.
- Limiar 2×10⁻⁸: primeiro índice 7 nas quatro configurações.
- Limiares 5×10⁻⁸ e 10⁻⁷: nenhum segundo máximo alcançou o limiar nas nove amplitudes.
- Erro máximo do determinante da monodromia: 1,104×10⁻¹³.

A divergência no limiar zero é localizada na amplitude ε=0,7120757324: apenas a configuração com espaçamento espectral 6,25×10⁻⁶ e 32768 subpassos identifica ali o segundo máximo, com expoente aproximado 2,349×10⁻¹⁰. Nas outras configurações, a primeira detecção ocorre em ε=0,7120757568125. A partir de limiar 10⁻⁹, as quatro configurações concordam.

## Interpretação e decisão

O onset do segundo máximo não é uma propriedade operacional independente do limiar. A sequência de onsets muda sistematicamente com a tolerância; isso impede resumir o achado como um único limiar físico. A concordância para limiares positivos é útil como teste de reprodutibilidade numérica, mas não demonstra bifurcação contínua ou uma nova banda.

Manter separados:
1. existência de máximo local positivo na grade;
2. superação de um limiar de detectabilidade;
3. persistência do máximo sob refinamento e mudança de janela;
4. relevância física no sistema geométrico proposto.

O workflow declara explicitamente que grades finitas e detector local não provam bifurcação contínua nem ressonância física.

## Próxima etapa

Auditar a robustez do detector e a margem do segundo máximo em relação ao erro numérico, incluindo controles estáveis e variação de janela. A modulação de Mathieu/Floquet continua prescrita externamente e ainda não foi derivada das equações do Espaço Nano-Oscilante.

- [Modelo e resultados](../modelo/C1-auditoria-limiar-pos-expoente-segundo-pico-gamma003.md)
- [Verificador](../verificadores/C1_auditoria_limiar_pos_expoente_segundo_pico_gamma003.py)
- [Workflow](../.github/workflows/C1-auditoria-limiar-pos-expoente-segundo-pico-gamma003.yml)
