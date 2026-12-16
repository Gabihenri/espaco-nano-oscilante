# Diário — auditoria do pequeno expoente do segundo pico (γ = 0,03)

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet amortecido.

A varredura anterior reduziu o intervalo operacional para ε∈(0,7120757324; 0,7120759277], mas o expoente do segundo máximo no primeiro ponto detectado é da ordem de 10⁻⁸. Para não confundir positividade numérica com uma margem robusta, foi preparada uma auditoria com nove amplitudes no intervalo, duas malhas espectrais mais finas, 16384/32768 subpassos temporais e seis limiares explícitos para a altura do segundo pico: 0, 10⁻⁹, 10⁻⁸, 2×10⁻⁸, 5×10⁻⁸ e 10⁻⁷.

**Estado:** aguardando CI. Não há resultado novo homologado.

O teste separará o primeiro máximo local detectado do primeiro ponto em que o segundo máximo supera cada limiar de altura. Essa separação é metodológica; não implica bifurcação física.

- [Modelo e protocolo](../modelo/C1-auditoria-limiar-pos-expoente-segundo-pico-gamma003.md)
- [Verificador](../verificadores/C1_auditoria_limiar_pos_expoente_segundo_pico_gamma003.py)
- [Workflow](../.github/workflows/C1-auditoria-limiar-pos-expoente-segundo-pico-gamma003.yml)
