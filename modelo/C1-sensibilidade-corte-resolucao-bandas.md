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
