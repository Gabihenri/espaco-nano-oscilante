# Subdivisão adaptativa conjunta tempo–amplitudes — Etapa 274

## Pergunta
A subdivisão do domínio conjunto em cinco coordenadas (tempo e quatro amplitudes) melhora a cobertura em comparação com a subdivisão somente das amplitudes da Etapa 273?

## Método
Cada uma das 16 macrocélulas temporais de [-1,1] é refinada recursivamente. A cada nível, subdivide-se uma coordenada segundo a sequência cíclica tempo, x, y, z, h. Os pontos médios são racionais exatos. Cada folha é avaliada com o motor Arb e só é aceita quando todos os limites inferiores de Gershgorin são estritamente positivos.

## Configuração
- Domínio temporal global: [-1,1], inicialmente em 16 macrocélulas.
- Cubos de amplitudes: [-s,s]^4, para s=8,12,16.
- Precisão: 70 dígitos Arb.
- Profundidade máxima: 10 (duas oportunidades de bisseção por coordenada em cada ramo).
- Implementação: verificadores/etapa274_cobertura_conjunta.py.

## Resultado
A preencher somente após a CI concluir e os logs serem inspecionados.
Workflow: [Etapa 274](https://github.com/Gabihenri/espaco-nano-oscilante/actions/workflows/etapa274.yml).

## Critério de interpretação
Uma macrocélula temporal só é integralmente coberta se todas as folhas espaço-temporais dela forem certificadas. Folhas inconclusivas não demonstram autovalor negativo, indefinição ou instabilidade.

Mesmo uma cobertura integral vale apenas para a Hessiana truncada herdada da Etapa 254, no domínio efetivamente coberto e sob as hipóteses de enclosure do Arb. Não prova estabilidade dinâmica completa nem valida a truncagem como teoria física completa.

## Estado
Experimento em execução/aguardando CI; não homologar resultados numéricos antes da inspeção dos logs.
