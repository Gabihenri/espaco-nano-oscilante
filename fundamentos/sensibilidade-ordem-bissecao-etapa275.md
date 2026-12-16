# Sensibilidade à ordem de bisseção — Etapa 275

## Pergunta
Os resultados da cobertura conjunta da Etapa 274 dependem materialmente da ordem cíclica usada para subdividir tempo e amplitudes?

## Desenho
Cinco rotações cíclicas da ordem base (tempo, x, y, z, h), com domínio temporal [-1,1] em 16 macrocélulas, escalas s=12 e s=16, Arb 70 dígitos, profundidade máxima 10 e critério Gershgorin.

## Resultados CI
Execução [49704528085](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49704528085), job `153109758419`, concluída com sucesso; sete testes aprovados.

| Escala | Ordem | Macrocélulas cobertas | Folhas certificadas | Inconclusivas | Menor limite inferior |
|---:|---|---:|---:|---:|---:|
| 12 | 01234 | 16/16 | 717 | 0 | 0.004146460335078951 |
| 12 | 12340 | 16/16 | 528 | 0 | 0.000071046284980654 |
| 12 | 23401 | 16/16 | 1674 | 0 | 0.000220745268375900 |
| 12 | 34012 | 16/16 | 840 | 0 | 0.000220745268375900 |
| 12 | 40123 | 16/16 | 1412 | 0 | 0.004146460102248307 |
| 16 | 01234 | 11/16 | 2417 | 768 | 0.000119359858203337 |
| 16 | 12340 | 11/16 | 2974 | 768 | 0.000119359858203337 |
| 16 | 23401 | 11/16 | 6632 | 768 | 0.000119359858203337 |
| 16 | 34012 | 11/16 | 3318 | 768 | 0.000119359858203337 |
| 16 | 40123 | 11/16 | 4286 | 768 | 0.000047278227456410 |

## Análise
Em s=12, todas as ordens cobriram integralmente as 16 macrocélulas, sem folhas inconclusivas. A quantidade de folhas varia significativamente: 528 a 1.674. A ordem 01234 produziu o maior menor-limite (0.00414646) e a ordem 12340 o menor (aprox. 7.10e-5). A ordem 23401 gerou mais folhas certificadas, mas não o maior limite.

Em s=16, todas as ordens cobriram 11/16 macrocélulas e deixaram 768 folhas inconclusivas. A contagem de folhas certificadas varia de 2.417 a 6.632. Quatro ordens produziram o mesmo menor limite exibido (aprox. 1.1936e-4), enquanto 40123 foi inferior (aprox. 4.7278e-5). Nenhuma ordem alterou a cobertura macro temporal nesta escala.

Conclusão restrita: a ordem de bisseção influencia o custo/árvore de subdivisão e alguns limites locais, mas, para s=16, não resolveu as cinco macrocélulas não cobertas. Não há ordem universalmente ótima demonstrada.

## Limites
A contagem de folhas não é medida direta de tempo de CPU. O menor limite é o menor limite inferior entre folhas aceitas, não o menor autovalor global exato. O estudo avalia somente a Hessiana truncada herdada da Etapa 254. Folhas inconclusivas não demonstram instabilidade; o critério Gershgorin é suficiente, mas não necessário, para positividade definida. Não há prova de estabilidade dinâmica completa.
