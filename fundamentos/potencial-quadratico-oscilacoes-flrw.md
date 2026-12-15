# Potencial quadrático: dinâmica e média das oscilações em FLRW

**Data:** 15/12/2026  
**Natureza:** especialização do modelo escalar canônico a um potencial explícito. Resultado de referência, não identificação do mecanismo nano-oscilante.  
**Convenções:** assinatura \((-+++ )\), \(c=1\), \(m>0\), \(G_N>0\), FLRW espacialmente plano.

## 1. Potencial e equações

Escolhemos
\[
V(\chi)=\frac12m^2\chi^2,\qquad V_{,\chi}=m^2\chi.
\]
A equação de Klein–Gordon torna-se
\[
\boxed{\ddot\chi+3H\dot\chi+m^2\chi=0.}
\]
As grandezas cosmológicas são
\[
\rho_\chi=\frac12\dot\chi^2+\frac12m^2\chi^2,
\qquad
p_\chi=\frac12\dot\chi^2-\frac12m^2\chi^2,
\]
\[
H^2=\frac{8\pi G_N}{3}\rho_\chi,
\qquad
\dot H=-4\pi G_N\dot\chi^2.
\]
A aceleração exige
\[
\frac{\ddot a}{a}>0
\quad\Longleftrightarrow\quad
\frac12m^2\chi^2>\dot\chi^2.
\]
Essa condição pode ocorrer quando a energia potencial domina, mas não é garantida durante toda a evolução.

## 2. Regimes dinâmicos

A comparação entre \(m\) e \(H\) separa dois regimes qualitativos:

- **Regime superamortecido, \(m\ll H\):** o termo de expansão \(3H\dot\chi\) pode dominar a dinâmica. O campo evolui lentamente e, se a energia potencial dominar, pode haver aceleração.
- **Regime oscilatório, \(m\gg H\):** em escalas temporais curtas comparadas a \(H^{-1}\), a solução é aproximadamente harmônica, com amplitude que varia lentamente:
  \[
  \chi(t)\simeq A(t)\cos(mt+\delta).
  \]
  A expansão produz amortecimento; a aproximação de amplitude lentamente variável dá \(A\propto a^{-3/2}\).

A forma oscilatória é uma aproximação assintótica de separação de escalas, não uma solução exata para qualquer história de \(a(t)\).

## 3. Média temporal no regime rápido

Em um intervalo contendo muitos períodos, mas curto comparado ao tempo de Hubble, podemos tratar \(A\) como aproximadamente constante. Para
\[
\chi=A\cos(mt+\delta),
\qquad
\dot\chi=-mA\sin(mt+\delta),
\]
a média sobre um período fornece
\[
\left\langle\frac12\dot\chi^2\right\rangle
=\left\langle\frac12m^2\chi^2\right\rangle
=\frac14m^2A^2.
\]
Consequentemente,
\[
\langle p_\chi\rangle\simeq0,
\qquad
\langle\rho_\chi\rangle\simeq\frac12m^2A^2.
\]
Com \(A\propto a^{-3/2}\), segue
\[
\boxed{\langle\rho_\chi\rangle\propto a^{-3}.}
\]
Portanto, oscilações rápidas de um campo escalar canônico com potencial quadrático comportam-se, em média, como matéria não relativística, e não como energia escura com pressão negativa.

A média é controlada somente quando \(m/H\gg1\), a amplitude varia pouco durante um período e não há transferência significativa de energia para outros graus de liberdade. Correções finitas em \(H/m\) não foram calculadas aqui.

## 4. Implicação para a hipótese do Espaço Nano-Oscilante

Este resultado impede uma inferência precipitada: encontrar um campo oscilatório não basta para explicar aceleração cósmica. No regime de oscilações rápidas do potencial quadrático, a pressão média tende a zero e a densidade dilui como \(a^{-3}\).

A possibilidade de aceleração está associada ao regime em que a energia potencial domina a cinética, tipicamente antes de oscilações rápidas ou em modelos com dinâmica/potencial diferentes. Isso precisa ser confrontado com duração, estabilidade e observações.

Além disso, \(\chi(t)\) neste cálculo é homogêneo. Ele não produz por si só a estrutura espacial \(\phi(t,x)\) do ansatz conforme anterior. Um acoplamento ou mecanismo que gere modos espaciais precisa ser derivado de uma ação completa.

## 5. Verificações e limites

O verificador associado confere simbolicamente:
1. a forma quadrática da equação de Klein–Gordon;
2. a identidade de continuidade usando essa equação;
3. a média harmônica de energia cinética e potencial em um período;
4. a pressão média nula no limite de amplitude constante durante o período.

**Demonstrado no modelo:** as identidades algébricas e a média do oscilador harmônico ideal.  
**Aproximação controlada:** interpretação como fluido de pressão média nula para \(m/H\gg1\).  
**Não demonstrado:** solução cosmológica completa para condições iniciais específicas, estabilidade de perturbações, produção de modos espaciais ou vínculo com escalas nano.  
**Não inferível:** que o mecanismo explique energia escura.

Este estudo é independente da integração DAG da Etapa 178 e não a valida nem destrava a Etapa 179.
