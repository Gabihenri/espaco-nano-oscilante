# C1 — convergência fina da banda estreita (γ = 0,03)

## Pergunta

A largura, as bordas e o máximo da banda local identificada na CI 49801579192 convergem quando a malha espectral é refinada para Δω = 2×10⁻⁷ e a integração temporal é elevada até 65536 subpassos?

## Protocolo

- γ = 0,03;
- janela local [0,6380846; 0,6381646], centrada em ω = 0,6381246;
- Δω = 2×10⁻⁷ (401 pontos);
- amplitudes: 0,7120757568125; 0,7120758056375; 0,7120758544625;
- 16384, 32768 e 65536 subpassos;
- extremos por interpolação linear e máximo por ajuste parabólico de três pontos;
- controle do determinante da monodromia.

## Resultado homologado — CI 49801939731

A CI concluiu com sucesso nas nove combinações. Uma componente positiva foi encontrada em todos os casos, sem tocar as bordas da janela.

| ε | Subpassos | Largura | ω do máximo | μ máximo |
|---:|---:|---:|---:|---:|
| 0,7120757568125 | 16384 | 1,735×10⁻⁵ | 0,6381248543 | 2,9549×10⁻⁹ |
|  | 32768 | 1,855×10⁻⁵ | 0,6381248547 | 3,3760×10⁻⁹ |
|  | 65536 | 1,883×10⁻⁵ | 0,6381248542 | 3,4812×10⁻⁹ |
| 0,7120758056375 | 16384 | 3,068×10⁻⁵ | 0,6381248502 | 9,2370×10⁻⁹ |
|  | 32768 | 3,137×10⁻⁵ | 0,6381248500 | 9,6581×10⁻⁹ |
|  | 65536 | 3,154×10⁻⁵ | 0,6381248498 | 9,7634×10⁻⁹ |
| 0,7120758544625 | 16384 | 3,977×10⁻⁵ | 0,6381248461 | 1,5519×10⁻⁸ |
|  | 32768 | 4,030×10⁻⁵ | 0,6381248457 | 1,5940×10⁻⁸ |
|  | 65536 | 4,043×10⁻⁵ | 0,6381248458 | 1,6045×10⁻⁸ |

A posição do máximo varia menos de 9×10⁻⁹ entre os nove casos. A largura cresce com a amplitude nas três amostras. O erro máximo do determinante foi 1,223×10⁻¹³.

## Interpretação

A estabilidade da contagem, a permanência da banda no interior da janela e a convergência da posição e altura do máximo sustentam a existência numérica de uma única banda estreita positiva nesta janela e nas três amplitudes examinadas. A largura ainda varia cerca de 0,1–0,3×10⁻⁶ entre 32768 e 65536 subpassos, de modo que não deve ser tratada como valor exato.

A interpretação de uma transição de uma para duas componentes na varredura global foi corrigida pela auditoria local: a banda secundária era subamostrada. Não há base para afirmar onset dentro do intervalo estudado.

## Próximo passo

Comparar a monodromia numérica com a formulação de Mathieu em variáveis adimensionais e, se possível, com valores característicos independentes. Isso permitirá distinguir erro do integrador, erro da grade e propriedades do modelo. Manter a auditoria de convergência antes de ajustar uma lei de escala.

## Limites

Três amplitudes não estabelecem uma lei de escala. A interpolação das bordas e o ajuste parabólico não são certificação intervalar. O oscilador continua sendo um toy model com modulação prescrita, sem derivação das equações geométricas do Espaço Nano-Oscilante.
