# C1 — verificação numérica da transformação exata para Mathieu

## Objetivo

Testar, em três pares ((\varepsilon,\Omega)), se as matrizes de monodromia obtidas integrando separadamente:
1. o oscilador amortecido original em (t);
2. a equação transformada sem amortecimento em (t);
3. a equação padrão de Mathieu em (z);

satisfazem as relações de similaridade e escala derivadas analiticamente.

## Transformações

Para (q=e^{-\gamma t}y), com (S=\begin{pmatrix}1&0\\-\gamma&1\end{pmatrix}), vale

\[
M_q(T)=e^{-\gamma T}S M_y(T)S^{-1}.
\]

Com (z=\Omega t/2), (D=\operatorname{diag}(1,\Omega/2)), vale

\[
M_y(T)=D M_z(\pi)D^{-1}.
\]

A equação de Mathieu é (Y''+[a-2Q\cos(2z)]Y=0), com

\[
a=\frac{4(1-\gamma^2)}{\Omega^2},\qquad
Q=-\frac{2\varepsilon}{\Omega^2}.
\]

## Protocolo

Três pares de amplitude e frequência próximos à banda estreita previamente identificada. As três matrizes fundamentais são integradas independentemente por DOP853, com tolerâncias relativas (2,3\times10^{-13}), absolutas (2,3\times10^{-14}) e passo máximo de 1/3000 do período. O teste compara as matrizes completas, seus traços e os determinantes previstos por Liouville.

## Critérios

- discrepância máxima das matrizes transformadas: (2\times10^{-9});
- discrepância do traço amortecido: (2\times10^{-9});
- (|\det M_y-1|) e (|\det M_q-e^{-2\gamma T}|): (2\times10^{-10}).

## Estado

Verificador e workflow criados; CI pendente. Este teste valida numericamente a transformação algébrica e as convenções de Mathieu em amostras finitas.

## Limites

Não é uma determinação independente de todo o diagrama de Mathieu nem prova que a modulação prescrita seja produzida pelo Espaço Nano-Oscilante.
