# Sensibilidade à ordem de bisseção — Etapa 275

## Pergunta
Os resultados da cobertura conjunta da Etapa 274 dependem materialmente da ordem cíclica usada para subdividir tempo e amplitudes?

## Desenho
Comparar as cinco rotações cíclicas da ordem base (tempo, x, y, z, h), mantendo fixos:
- domínio temporal [-1,1] em 16 macrocélulas;
- escalas s=12 e s=16;
- precisão Arb de 70 dígitos;
- profundidade máxima 10;
- critério de certificação por limites inferiores de Gershgorin.

Cada ordem é aplicada a todas as macrocélulas. Serão registrados número de macrocélulas integralmente cobertas, folhas certificadas, folhas inconclusivas e menor limite inferior entre folhas aceitas.

## Resultado
A preencher após a CI da Etapa 275 concluir e os logs serem inspecionados. Uma ordem com mais folhas certificadas não é automaticamente melhor: custo computacional, cobertura completa e tamanho dos limites devem ser considerados separadamente.

## Limites
O experimento avalia apenas sensibilidade da estratégia de subdivisão para a Hessiana truncada herdada da Etapa 254. Não prova estabilidade dinâmica completa. Folhas inconclusivas não demonstram instabilidade. O certificado de Gershgorin é suficiente, mas não necessário, para positividade definida.
