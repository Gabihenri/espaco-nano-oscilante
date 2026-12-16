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


## Resultado da execução homologada — CI 49812608851
- Execução concluída com sucesso no commit `590060cd03ee9a06daa51921159cd669fc30713d`; instalação e verificador concluíram sem erro.
- Malha: 5 amplitudes × 81 frequências, total de 405 matrizes de monodromia.
- Em todas as cinco linhas: 80 escolhas `swap` pelo algoritmo de associação, zero passos ambíguos e zero transições real/complexo segundo o discriminante.
- O número `swaps=80` não representa 80 trocas físicas de ramo: ele registra que, em cada passo, a ordem bruta devolvida pelo autossolver foi invertida para manter a associação de menor distância. A continuidade rastreada é, portanto, distinta da ordenação instantânea do autossolver.
- Menor separação entre multiplicadores em toda a amostra: aproximadamente `4,460804e-01`; maior diferença entre seus módulos: aproximadamente `4,461267e-01`.
- Erro máximo de Liouville: `5,662e-15`; erro relativo máximo do produto dos autovalores: `2,220e-16`; menor margem de associação: `8,922e-01`.
- Os multiplicadores rastreados são reais e negativos nos pontos reportados; por exemplo, o ramo próximo de −1 varia de cerca de −0,999999257 a −0,999999247 na primeira amplitude. Os extremos impressos não substituem a análise de todos os pontos nem localizam, por si, as fronteiras neutras.

## Conclusão e limites
A execução confirma numericamente o rastreamento local dos dois multiplicadores na grade especificada, com controles independentes de determinante e produto. Não foi detectada coalescência nem mudança entre espectro real e complexo na amostra. O resultado não prova ausência de coalescências entre pontos, fora da janela ou para amplitudes não testadas; tampouco fornece classificação global dos ramos. A contagem de `swap` é um detalhe da ordenação bruta do solver e não deve ser interpretada como transição física.

## Próximo teste
Refinar o diagnóstico espectral por ponto: registrar extremos do discriminante, módulos dos dois multiplicadores e o sinal de `|λ|-1`, localizar brackets de cruzamento neutro e repetir esses brackets com malha e tolerâncias temporais mais finas. A pergunta relevante passa a ser qual multiplicador controla cada fronteira neutra, não procurar uma coalescência que a grade atual não sugere.