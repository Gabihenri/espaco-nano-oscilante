# 2026-12-16 — rastreamento dos multiplicadores de Floquet em C1 (γ = 0,03)

## Motivação
O estudo vinha usando principalmente o raio espectral da monodromia. Esse escalar determina o crescimento máximo, mas não acompanha a identidade dos dois multiplicadores. O novo teste calcula ambos em uma malha local e associa pares consecutivos pela permutação que minimiza a distância total.

## Protocolo numérico
- cinco amplitudes previamente auditadas;
- 81 frequências em [0,63808; 0,63817];
- monodromia amortecida integrada por DOP853;
- rastreamento dos dois autovalores por associação de custo mínimo entre pontos vizinhos;
- controle de Liouville para o determinante;
- controle do produto dos autovalores contra o determinante;
- discriminante do polinômio característico para identificar setores de espectro real ou complexo-conjugado;
- indicador de ambiguidade quando as duas permutações têm custos quase iguais.

## Cuidado interpretativo
Em uma matriz real 2×2, os multiplicadores são reais ou formam um par complexo-conjugado. Quando coincidem, a identificação individual dos ramos pode deixar de ser única. O verificador sinaliza essa situação em vez de impor continuidade artificial. Troca de rótulos algorítmica não é, por si só, uma troca física de ramo.

## Estado epistemológico
A CI ainda precisa concluir. Mesmo aprovada, a conclusão será local à malha e às cinco amplitudes. Não estabelece classificação global dos ramos, nem continuidade em todo o plano de parâmetros.
