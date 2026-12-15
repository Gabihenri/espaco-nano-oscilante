# Média uniforme de fase dos estados Hadamard

**Data:** 15/12/2026

## Pergunta

A média uniforme sobre a fase de Bogoliubov elimina a interferência linear e deixa uma contribuição quadrática?

## Derivação

Para beta_k=b f_k exp(i theta), alpha_k=sqrt(1+b² f_k²):
\[
|\widetilde X_k|^2-|X_k|^2
=2bf_k\sqrt{1+b^2f_k^2}\operatorname{Re}(e^{-i\theta}X_k^2)
+2b^2f_k^2|X_k|^2.
\]
A média uniforme em theta anula o primeiro termo e deixa exatamente:
\[
\langle|\widetilde X_k|^2-|X_k|^2\rangle_\theta
=2b^2f_k^2|X_k|^2.
\]
Não é apenas uma expansão até segunda ordem: para os observáveis quadráticos e a família escolhida, a dependência média é exatamente b². Trata-se de mistura estatística de estados de fases distintas, não presumida pura ou gaussiana.

## Resultados

Campo escalar livre massivo minimamente acoplado, m=1, fundo suave com a=eta² para eta>=1, kc=2, K=16, dk=.025. Média analítica comparada a oito fases discretas.

| eta | b | média Δrho | média Δp | wΔ |
|---:|---:|---:|---:|---:|
| 1.0 | .01 | +1.36191e−5 | +3.63776e−6 | +.2671 |
| 1.0 | .10 | +1.36191e−3 | +3.63776e−4 | +.2671 |
| 1.0 | .30 | +1.22572e−2 | +3.27398e−3 | +.2671 |
| 1.2 | .01 | +4.33001e−6 | −6.10417e−7 | −.1410 |
| 1.2 | .10 | +4.33001e−4 | −6.10417e−5 | −.1410 |
| 1.2 | .30 | +3.89701e−3 | −5.49375e−4 | −.1410 |
| 1.5 | .01 | +1.52029e−6 | −2.95530e−7 | −.1944 |
| 1.5 | .10 | +1.52029e−4 | −2.95530e−5 | −.1944 |
| 1.5 | .30 | +1.36826e−3 | −2.65977e−4 | −.1944 |
| 2.0 | .01 | +1.93335e−7 | +1.27101e−7 | +.6574 |
| 2.0 | .10 | +1.93335e−5 | +1.27101e−5 | +.6574 |
| 2.0 | .30 | +1.74002e−4 | +1.14391e−4 | +.6574 |

A razão wΔ varia com eta e não é −1. A densidade decresce no intervalo amostrado. A média não se comporta como constante cosmológica.

## Validação

CI aprovada: run 49644816023.
- Conservação analítica máxima: 1.967e−16.
- Wronskiano máximo: 6.883e−15.
- Média analítica vs oito fases: discrepância máxima 4.005e−15.

## Conclusão

A média uniforme cancela a interferência e deixa contribuição de ocupação quadrática. O resultado é conservado, mas sua equação de estado varia no tempo e não é −1. É uma média estatística prescrita, não uma dinâmica de decoerência nem uma ação nano-oscilante. Sem retroação e sem conclusão sobre energia escura.
