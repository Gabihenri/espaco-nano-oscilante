# Convergência numérica da resposta geométrica FLRW

**Data:** 15/12/2026

## Motivação

Depois de estabelecer a dependência geométrica usando dados físicos de Cauchy comuns, o próximo controle é verificar se a separação é robusta perante corte de momento, malha da quadratura e tolerâncias do integrador.

## Protocolo

Quatro casos: referência \(K=20,\Delta k=0.05\), corte maior \(K=30\), malha refinada \(\Delta k=0.025\) e integração ODE menos estrita (\(rtol=2\times10^{-9}, atol=2\times10^{-11}\)). A referência e variantes mantêm o mesmo protocolo WKB4 comum e comparam seis estados nos fundos \(p=2,2.5\), em \(\eta=1.2,1.5,2\).

A diferença absoluta máxima é usada como critério para evitar instabilidade de erro relativo perto de zeros. Limite de aceitação: \(2\times10^{-6}\) em unidades do modelo.

## Distinção metodológica

Não se varia a ordem adiabática nesta etapa. WKB2 e WKB4 gerariam estados iniciais diferentes e, portanto, testariam sensibilidade física à preparação, não convergência numérica do mesmo problema.


## Resultado da CI

A execução [49637735275](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49637735275) foi aprovada.

- Corte \(K=20\to30\): diferença absoluta máxima \(1.156193\times10^{-15}\).
- Malha \(\Delta k=0.05\to0.025\): diferença absoluta máxima \(1.884031\times10^{-7}\), abaixo do limite \(2\times10^{-6}\). A diferença relativa máxima foi \(2.515\times10^{-3}\), dominada por valores próximos de zero.
- ODE menos estrita: nenhuma diferença na precisão impressa.
- Erro máximo do Wronskiano nos quatro casos: \(4.441\times10^{-16}\).

Conclusão: convergência numérica aprovada para corte, quadratura e tolerância ODE no protocolo testado. Isso não testa a dependência da ordem adiabática, nem estabelece estado Hadamard exato ou retroação semiclassica.
