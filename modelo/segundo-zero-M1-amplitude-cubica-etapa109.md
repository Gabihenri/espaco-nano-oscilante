# Etapa 109 — segundo zero de M1: resultado original e corrigendum

## Resultado original (preservado para rastreabilidade)

Na fatia b=4/5, cL=1/sqrt(3), q=Lambda4=Z=1, c1=g*(4/5), c2=-c1+p, o segundo zero não trivial do coeficiente linear foi registrado como

p* = (-7102049903018285349 + 93113590594547204800 sqrt(3))/23376442270682068725300
≈ 0.00659533294659070238392921872859.

A análise anterior extraiu os coeficientes de potências não negativas da expansão simbólica e interpretou M3 como o primeiro termo não nulo. Essa interpretação foi corrigida pela Etapa 111.

## Corrigendum — Etapa 111

A configuração angular eps=0 contém um propagador longitudinal interno no canal (0,2)|(1,3) cujo denominador se anula quadraticamente. A série correta deve ser tratada como série de Laurent, não como série de Taylor, até que se demonstre a remoção do polo.

Com a = cL = 1/sqrt(3), r=2a/(a+b), c=sqrt(1-eps²), e Q=-(k0+k2), Omega=-(w0+w2), obtém-se exatamente

D_L(eps) = Omega² - a² Q² = 2 a² r (sqrt(1-eps²)-1).

Logo D_L(eps) = -a² r eps² + O(eps⁴).

Reconstruindo a amplitude completa com os vértices do gerador da Etapa 54 e mantendo a projeção transversal física, o coeficiente Laurentiano em p=p* é

C[-1] = lim(eps -> 0) eps Mt(eps,p*)
≈ -0.003506079348953650002512246.

Portanto,

Mt(eps,p*) = C[-1]/eps + O(1),

com C[-1] diferente de zero. A expressão radical exata é calculada pelo verificador atualizado verificar_segundo_zero_p_etapa109.py.

## Consequência

A conclusão anterior de que a amplitude começa em eps³ no segundo zero não é válida. Os coeficientes M0...M7 de potências não negativas, mesmo quando calculados simbolicamente, são apenas coeficientes subleading enquanto o termo eps^(-1) não for removido. A extração anterior não testava a ausência de potências negativas.

O zero de M1(p) continua sendo uma identidade algébrica do coeficiente formal extraído, mas não pode ser interpretado como cancelamento da amplitude física em uma expansão regular neste ponto cinemático.

## Classificação epistemológica

**Demonstrado:** o denominador longitudinal tem zero quadrático em eps; a amplitude completa reconstruída apresenta C[-1] não nulo no p* registrado.

**Não demonstrado:** remoção do polo por soma de estados/canais adicionais, mudança de parametrização ou redefinição física do observável; existência de continuação regular p*(b); supressão cúbica física.

**Em aberto:** determinar se a singularidade é um polo físico de fatorização ou uma singularidade espúria da representação/cinématica; verificar fatorização e resíduo com convenções consistentes; escolher uma região cinemática regular antes de retomar o estudo de continuação em b.

Esta correção não altera o histórico Git: a conclusão anterior fica registrada, mas explicitamente supersedida por esta auditoria.
