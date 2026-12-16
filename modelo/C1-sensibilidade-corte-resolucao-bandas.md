# C1 — sensibilidade ao corte e à resolução perto de limiares secundários

## Pergunta

Os dois brackets de ordem 3 que produziram avisos de classificação entre resoluções continuam sensíveis quando se varia explicitamente o corte operacional do expoente de Floquet?

## Casos e amostras

- \(\gamma=0.01\), ordem 3: amplitudes no último ponto estável reportado, ponto médio e primeiro ponto instável reportado: 0.4974121094, 0.4974182129 e 0.4974243164.
- \(\gamma=0.03\), ordem 3: 0.7120727539, 0.7120788574 e 0.7120849609.
- Resoluções: (3201 frequências, 1024 subpassos) e (6401, 2048).
- Cortes de classificação: \(10^{-7}\), \(10^{-6}\), \(10^{-5}\).
- Janela: semi-largura 0.16 em torno de \(2\sqrt{1-\gamma^2}/3\).
- Controle do determinante: erro máximo permitido \(5\times10^{-10}\).

## Interpretação prevista

O experimento não tenta declarar uma nova fronteira contínua. Ele mede a sensibilidade das mesmas amostras ao corte e à resolução, distinguindo:
1. mudança causada pelo corte operacional;
2. mudança causada pela discretização espectral/temporal;
3. comportamento consistente nas duas resoluções.

Três amplitudes por caso são diagnóstico local e não demonstram monotonicidade em amplitude. Se houver divergência entre resoluções, o bracket permanece provisório e deve ser refinado com protocolo específico.

## Limitações

O cálculo continua sendo o oscilador de Mathieu amortecido com modulação prescrita. A janela espectral é finita, o propagador usa coeficiente congelado por subpasso e o critério \(\max_\Omega\mu_q>\mu_{corte}\) é operacional. Nada aqui demonstra ressonância no modelo cosmológico do Espaço Nano-Oscilante.


## Resultados auditados — CI 49778706487

A execução [49778706487](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49778706487) terminou com sucesso. A tabela resume os expoentes máximos medidos nas três amplitudes locais:

| \(\gamma\) | \(\epsilon\) | \(\mu_{max}\), (3201,1024) | \(\mu_{max}\), (6401,2048) |
|---:|---:|---:|---:|
| 0.01 | 0.4974121094 | 2.2570×10⁻⁷ | 2.6155×10⁻⁷ |
| 0.01 | 0.4974182129 | 5.9957×10⁻⁷ | 6.3542×10⁻⁷ |
| 0.01 | 0.4974243164 | 9.7342×10⁻⁷ | 1.0093×10⁻⁶ |
| 0.03 | 0.7120727539 | −5.9378×10⁻⁷ | −4.2166×10⁻⁷ |
| 0.03 | 0.7120788574 | 1.8974×10⁻⁷ | 3.6401×10⁻⁷ |
| 0.03 | 0.7120849609 | 9.7325×10⁻⁷ | 1.1497×10⁻⁶ |

### Efeito do corte

- Para \(\gamma=0.01\), o extremo superior é classificado como instável no corte \(10^{-7}\) nas duas resoluções, mas só ultrapassa \(10^{-6}\) na resolução maior; nunca ultrapassa \(10^{-5}\) nas amostras.
- Para \(\gamma=0.03\), o ponto médio e o extremo superior são instáveis no corte \(10^{-7}\) nas duas resoluções; apenas o extremo superior cruza \(10^{-6}\) na resolução maior; nenhuma amostra cruza \(10^{-5}\).
- Os extremos inferiores permanecem estáveis no corte \(10^{-6}\) nas duas resoluções.

Os erros do determinante ficaram entre \(1.38\times10^{-14}\) e \(2.21\times10^{-14}\). O diagnóstico confirma que as ressalvas anteriores decorrem de expoentes muito próximos do corte escolhido, e não de falha do controle do determinante. A classificação perto do limiar é operacional e sensível ao valor de corte.

**Conclusão restrita:** os brackets não são robustos como fronteiras físicas independentes de convenção. Devem ser apresentados como limiares definidos pelo corte \(10^{-6}\), pela janela e pela resolução declaradas. As três amplitudes não provam monotonicidade nem determinam uma fronteira contínua.
