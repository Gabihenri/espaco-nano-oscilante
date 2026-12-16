# Diário — domínio espectral ampliado (γ = 0,03)

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet amortecido.

## Pergunta

O máximo que atingia a borda superior na janela anterior encontra um máximo interior ao ampliar o domínio espectral? Existem máximos locais positivos concorrentes?

## Protocolo

13 amplitudes em torno de ε=0,7120788574; meias-larguras 0,28, 0,32 e 0,40; espaçamento-alvo 5×10⁻⁵; 2048 subpassos por período. A rotina mede máximo global amostrado, interpolação parabólica, máximos locais positivos e erro do determinante.

## Resultado — CI 49783194189

[Execução aprovada](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49783194189), job `expanded-domain-audit`.

- Meia-largura 0,28: máximo global na borda em 13/13 amostras; 0/13 interpolações aceitas; frequência de borda ≈0,946366599136.
- Meia-largura 0,32: máximo interior em 13/13; 13/13 interpolações aceitas.
- Meia-largura 0,40: máximo interior em 13/13; 13/13 interpolações aceitas.
- Para as duas janelas maiores, frequência do máximo interpolado entre 0,957932538931 e 0,957965927316; expoente entre 0,033557823682 e 0,033610793189. Os resultados coincidem entre as janelas maiores na precisão apresentada.
- Foram detectados dois máximos locais positivos em 7/13 amplitudes; nas demais, um máximo positivo local.
- Erro máximo do determinante: 2,642×10⁻¹⁴.

## Decisão

A localização do máximo global amostrado é estável entre as janelas 0,32 e 0,40, e a borda deixa de controlar o máximo. A janela 0,28 ainda é insuficiente. A detecção de dois máximos locais em 7/13 amostras justifica rastreamento individual dos extremos; não permite afirmar duas bandas contínuas independentes.

Não foi demonstrado que o pico em frequência ≈0,958 seja a continuação do ramo previamente observado. Essa identificação requer rastreamento contínuo em frequência, amplitude e janela, com convergência de resolução espectral e temporal.

## Próxima etapa

Comparar duas resoluções temporais e pelo menos duas malhas espectrais, rastreando separadamente os dois máximos locais quando presentes. Quantificar deslocamento de frequência, expoente, curvatura e distância entre picos. Não atribuir significado físico antes de derivar o coeficiente periódico do modelo gravitacional.

- [Modelo e resultados](../modelo/C1-dominio-espectral-ampliado-gamma003.md)
- [Verificador](../verificadores/C1_dominio_espectral_ampliado_gamma003.py)
- [Workflow](../.github/workflows/C1-dominio-espectral-ampliado-gamma003.yml)
