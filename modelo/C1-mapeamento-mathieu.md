# C1 — correspondência exata com a equação de Mathieu

## 1. Oscilador amortecido

O toy model usado nas auditorias é

\[
\ddot q+2\gamma\dot q+[1+\varepsilon\cos(\Omega t)]q=0.
\]

A substituição (q(t)=e^{-\gamma t}y(t)) elimina a primeira derivada e fornece

\[
\ddot y+[1-\gamma^2+\varepsilon\cos(\Omega t)]y=0.
\]

A relação entre expoentes líquidos é

\[
\mu_q=\mu_y-\gamma.
\]

Portanto, crescimento líquido de (q) exige (mu_y>\gamma).

## 2. Transformação para Mathieu

Defina (z=\Omega t/2). Como (d^2/dt^2=(\Omega^2/4)d^2/dz^2), resulta

\[
y_{zz}+\left[
\frac{4(1-\gamma^2)}{\Omega^2}
+\frac{4\varepsilon}{\Omega^2}\cos(2z)
\right]y=0.
\]

Na convenção padrão

\[
Y''+[a-2Q\cos(2z)]Y=0,
\]

os parâmetros são

\[
\boxed{a=\frac{4(1-\gamma^2)}{\Omega^2}},
\qquad
\boxed{Q=-\frac{2\varepsilon}{\Omega^2}}.
\]

O sinal negativo de (Q) decorre diretamente da convenção (a-2Q\cos(2z)). Uma mudança de fase (z\mapsto z+\pi/2) troca o sinal de (Q), sem alterar o espectro de estabilidade.

## 3. Período e expoente de Floquet

O coeficiente em (z) tem período (\pi), correspondente a (T=2\pi/\Omega) em (t). Se um multiplicador de Floquet de (y) tem módulo (e^{\pi\sigma_z}) por período em (z), então

\[
\mu_y=\frac{\Omega}{2}\sigma_z,
\qquad
\mu_q=\frac{\Omega}{2}\sigma_z-\gamma.
\]

A fronteira de instabilidade líquida amortecida não é simplesmente a fronteira de instabilidade da equação de Mathieu sem amortecimento: requer ((\Omega/2)\sigma_z=\gamma).

## 4. Aplicação aos parâmetros auditados

Para (\gamma=0,03), (\varepsilon\approx0,7120758) e (\Omega\approx0,63812485), os parâmetros (a) e (Q) são grandes em módulo. Isso reforça que a leitura correta deve manter a transformação exata e as convenções explícitas, em vez de identificar visualmente a banda com a aproximação perturbativa da primeira língua de Mathieu.

## 5. Estado epistemológico

A transformação é algébrica e exata para o toy model escrito acima. Ela não prova que a modulação (\varepsilon\cos(\Omega t)) seja produzida pela geometria do Espaço Nano-Oscilante. O próximo trabalho é uma checagem independente com características de Mathieu ou método espectral de Hill, usando a correspondência acima sem alterar a definição do modelo.
