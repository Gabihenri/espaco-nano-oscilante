# 16/12/2026 — Derivação variacional do coeficiente G da dobra C1 (γ = 0,03)

## Pergunta

Determinar por sensibilidades variacionais o coeficiente de ordem δ² na expansão local dos dois ramos da fronteira neutra, testar sua estabilidade numérica e medir o ganho frente à expansão de três termos.

## Formulação

Para F(ε,Ω)=0, com ponto crítico (εc,Ωc), usa-se

Ω±−Ωc = ±C√δ + Dδ ± Eδ^(3/2) + Gδ² + O(δ^(5/2)), δ=ε−εc.

A fórmula fechada de G, obtida pela extração simbólica da ordem s⁵, foi implementada por equações variacionais totais até quinta ordem. A CI simbólica anterior verificou a identidade e a independência do sinal do ramo; esta etapa testa a avaliação numérica das derivadas.

## Protocolo

- Três configurações DOP853 independentes.
- Derivadas mistas necessárias, incluindo FΩ⁵, FεΩ³ e Fε²Ω.
- Seis valores de δ: 10⁻⁴, 2×10⁻⁴, 3×10⁻⁴, 5×10⁻⁴, 7,5×10⁻⁴, 10⁻³.
- Dois ramos e três configurações: 36 raízes diretas de F=0.
- Controles de Liouville, resíduos de raiz, deriva entre configurações e comparação das expansões de três e quatro termos.

## Resultados homologados

CI **49846576440**, job **153594119338**, conclusão success, commit testado `cb71bf682167bf1949d39b8b1e1184cc437d2375`.

Coeficientes:

- εc = 0,712075729483391
- Ωc = 0,638124856774669
- C = 0,05725133012513
- D = −0,08995695476375
- E = 0,09524954217961
- G = −0,08270241182835

As três configurações produziram os mesmos valores impressos para C, D, E e G, com:
- deriva relativa máxima dos coeficientes: 2,109424×10⁻¹⁴;
- deriva máxima do ponto crítico: 6,328271×10⁻¹⁵;
- deriva máxima das raízes entre configurações: 3,075318×10⁻¹⁴;
- erro máximo de Liouville: 3,885781×10⁻¹⁵.

Comparação nas 36 raízes:
- maior erro relativo da expansão de quatro termos, normalizado pela semilargura: 1,208532×10⁻⁶;
- maior erro absoluto da expansão de três termos: 8,485186×10⁻⁸;
- maior erro absoluto da expansão de quatro termos: 2,187983×10⁻⁹;
- redução do erro absoluto máximo: fator 38,78086.

No maior deslocamento testado, δ=10⁻³, o erro relativo de quatro termos foi 1,187247×10⁻⁶ no ramo esquerdo e 1,208530×10⁻⁶ no direito (valores de uma configuração; os máximos globais constam do resumo da CI). Os resíduos de F nas raízes permaneceram na ordem de 10⁻¹⁵.

## Interpretação

A implementação variacional de quinta ordem reproduz de modo estável o coeficiente G, e a inclusão do termo Gδ² melhora o erro máximo em cerca de 38,8 vezes na malha considerada. A expansão de quatro termos permanece com erro relativo normalizado abaixo de 1,21×10⁻⁶ até δ=10⁻³ nos pontos testados.

## Limitações

O resultado é uma validação numérica em malha finita. Não constitui prova intervalar, não fornece raio rigoroso de convergência e não demonstra que os dois ramos amostrados esgotem a fronteira global. A precisão observada não deve ser interpretada como estimativa automática do erro fora do domínio testado.

## Próximo passo

Derivar por sensibilidades o coeficiente de ordem δ^(5/2) (termo H), após revisar a expansão simbólica até a ordem correspondente; em seguida, testar se o ganho adicional é real e estável antes de ampliar novamente o domínio. Manter separada essa investigação local da questão de completude global da fronteira C1.
