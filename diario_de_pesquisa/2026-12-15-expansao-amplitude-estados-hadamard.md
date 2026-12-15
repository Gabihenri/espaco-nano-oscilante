# Expansão em amplitude de estados Hadamard

**Data:** 15/12/2026

## Questão

Separar a interferência linear em b da contribuição quadrática de ocupação na diferença do tensor energia-momento.

## Resultado algébrico

Para beta_k=b f_k exp(i theta), f_k=exp[-(k/kc)^2] e alpha_k=sqrt(1+b² f_k²):
\[
|\widetilde X_k|^2-|X_k|^2
=2bf_k\sqrt{1+b^2f_k^2}\operatorname{Re}(e^{-i\theta}X_k^2)
+2b^2f_k^2|X_k|^2.
\]
Portanto, Delta T=b T(1)(theta)+b² T(2)+O(b³). A parte linear troca sinal sob theta -> theta+pi; a quadrática não depende da fase.

## Coeficientes representativos

Para m=1,kc=2,K=16,dk=.025:

| eta | fase | Tρ(1) | Tp(1) | Tρ(2) | Tp(2) |
|---:|---:|---:|---:|---:|---:|
| 1.2 | 0 | −.05151781 | +.02970640 | +.04330011 | −.00610417 |
| 1.2 | π/2 | −.01027508 | −.02470467 | +.04330011 | −.00610417 |
| 1.2 | π | +.05151781 | −.02970640 | +.04330011 | −.00610417 |
| 2.0 | 0 | −.00201759 | −.00118965 | +.00193335 | +.00127101 |
| 2.0 | π/2 | +.00043261 | −.00010890 | +.00193335 | +.00127101 |
| 2.0 | π | +.00201759 | +.00118965 | +.00193335 | +.00127101 |

O erro da truncagem quadrática escala como b³: ao dobrar b, cresce aproximadamente por oito. O maior erro Wronskiano foi 5.662e−15.

## CI

Aprovada: run 49644210106.

## Conclusão

A fase controla a interferência linear, enquanto a contribuição quadrática é independente da fase. Isso é útil para estudar médias sobre fases, mas não constitui mecanismo cosmológico: não há dinâmica para preparar a fase, ação nano-oscilante ou retroação.
