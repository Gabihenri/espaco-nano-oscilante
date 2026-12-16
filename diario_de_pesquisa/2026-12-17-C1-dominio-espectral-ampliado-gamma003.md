# Diário — domínio espectral ampliado (γ = 0,03)

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet amortecido.

A auditoria de janela [CI 49782676168](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49782676168) encontrou curvatura local estável nas meias-larguras 0,06–0,16, mas o máximo amostrado encostou na borda superior em 0,24. A curvatura do ajuste nessa última janela não representa a curvatura local da banda anterior.

Foi preparado um experimento de domínio ampliado, com meias-larguras 0,28; 0,32; 0,40, espaçamento-alvo 5×10⁻⁵, 2048 subpassos e 13 amplitudes. O objetivo é localizar o comportamento do ramo que saiu pela borda: máximo interior, novo máximo concorrente ou crescimento persistente no domínio testado.

- [Modelo e protocolo](../modelo/C1-dominio-espectral-ampliado-gamma003.md)
- [Verificador](../verificadores/C1_dominio_espectral_ampliado_gamma003.py)
- [Workflow](../.github/workflows/C1-dominio-espectral-ampliado-gamma003.yml)

**Estado:** CI a executar/aguardar. Não há resultado numérico homologado nesta entrada. O modelo continua sendo um toy model de Mathieu, sem inferência de ressonância física para o Espaço Nano-Oscilante.
