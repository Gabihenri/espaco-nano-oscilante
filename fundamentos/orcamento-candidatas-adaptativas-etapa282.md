# Etapa 282 — triagem adaptativa sob orçamento de candidatas

## Objetivo
Medir o compromisso entre custo e cobertura quando a heurística adaptativa avalia apenas um subconjunto cíclico das cinco coordenadas possíveis em cada nó inconclusivo.

## Regra
- Domínio e parâmetros mantidos: tempo [-1,1], 16 macrocélulas, amplitudes [-12,12]^4, profundidade 4 e Arb a 70 dígitos.
- Em cada nó, considerar k coordenadas consecutivas em ordem cíclica, com deslocamento dependente do índice da macrocélula e da profundidade.
- Para cada coordenada considerada, avaliar os dois filhos e calcular o pior limite inferior de Gershgorin.
- Escolher o candidato com maior pior limite; empate resolvido pela menor coordenada.
- Reutilizar os resultados dos dois filhos selecionados, como na Etapa 281.
- Comparar k=2, k=3 e k=5. O caso k=5 reproduz a política integral da Etapa 281.

## Resultado homologado
CI: [49714127972](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49714127972), sucesso, quatro testes aprovados.

| Candidatas avaliadas por nó (k) | Chamadas | Cobertura | Folhas certificadas | Inconclusivas | Menor limite inferior |
|---:|---:|---:|---:|---:|---:|
| 2 | 432 | 11/16 | 92 | 28 | 0,0000710486 |
| 3 | 664 | 13/16 | 104 | 20 | 0,0000710486 |
| 5 | 1.096 | 14/16 | 112 | 12 | 0,0000710486 |

## Interpretação
- k=2 economiza 60,6% das chamadas em relação a k=5, mas reduz a cobertura de 14/16 para 11/16.
- k=3 economiza 39,4% das chamadas e mantém 13/16 macrocélulas cobertas, uma a menos que k=5.
- k=5 permanece a melhor cobertura observada, mas tem o maior custo.
- O menor limite inferior reportado é igual nos três casos porque a célula que determina o mínimo aparece em todos os resultados; esse valor isolado não mede a qualidade global da cobertura.
- Nenhum k domina os demais em custo e cobertura. k=3 é um compromisso intermediário nesta configuração, não uma escolha universal.

## Limites
A redução de chamadas não implica redução proporcional de tempo de parede. As duas (k=5), três (k=3) ou cinco (k=2) candidatas são amostradas por regra cíclica determinística; não há garantia de que a melhor divisão entre as cinco esteja incluída quando k<5. As células incompletas permanecem inconclusivas, não evidência de instabilidade. Escopo restrito à Hessiana truncada da Etapa 254 e ao domínio especificado.
