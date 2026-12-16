# Diário — interpolação subgrade do máximo espectral (γ = 0,03)

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet amortecido.

## Adendo ao refinamento anterior

A CI [49780860524](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49780860524) concluiu com sucesso. Para γ=0,03, a inclinação ajustada ficou entre 0,1286749 e 0,1287233, mas a curvatura passou de -0,2702667 para aproximadamente +0,573. As segundas diferenças das duas grades finas incluíram picos positivos de ordem 6,7. A curvatura permanece não homologada.

## Nova pergunta

A seleção do máximo em grade discreta pode introduzir saltos na função amplitude → máximo espectral? Para testar, o novo verificador ajusta uma parábola aos três pontos vizinhos do máximo, aceitando o vértice apenas quando a parábola é côncava e o vértice cai dentro do intervalo local. Registra também frequência do pico e fração de interpolações aceitas.

- [Modelo e protocolo](../modelo/C1-pico-interpolacao-subgrade-gamma003.md)
- [Verificador](../verificadores/C1_pico_interpolacao_subgrade_gamma003.py)
- [Workflow](../.github/workflows/C1-pico-interpolacao-subgrade-gamma003.yml)

## Estado

Novo experimento submetido à CI; resultados aguardando execução. A interpolação é local e não certifica máximo contínuo. Nenhuma conclusão física sobre o Espaço Nano-Oscilante é inferida.
