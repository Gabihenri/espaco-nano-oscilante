# Convergência numérica da resposta geométrica FLRW

**Data:** 15/12/2026

## Motivação

Depois de estabelecer a dependência geométrica usando dados físicos de Cauchy comuns, o próximo controle é verificar se a separação é robusta perante corte de momento, malha da quadratura e tolerâncias do integrador.

## Protocolo

Quatro casos: referência \(K=20,\Delta k=0.05\), corte maior \(K=30\), malha refinada \(\Delta k=0.025\) e integração ODE menos estrita (\(rtol=2\times10^{-9}, atol=2\times10^{-11}\)). A referência e variantes mantêm o mesmo protocolo WKB4 comum e comparam seis estados nos fundos \(p=2,2.5\), em \(\eta=1.2,1.5,2\).

A diferença absoluta máxima é usada como critério para evitar instabilidade de erro relativo perto de zeros. Limite de aceitação: \(2\times10^{-6}\) em unidades do modelo.

## Distinção metodológica

Não se varia a ordem adiabática nesta etapa. WKB2 e WKB4 gerariam estados iniciais diferentes e, portanto, testariam sensibilidade física à preparação, não convergência numérica do mesmo problema.
