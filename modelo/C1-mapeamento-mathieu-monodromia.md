# C1 — verificação numérica da transformação exata para Mathieu

## Objetivo

Testar se as matrizes de monodromia obtidas integrando separadamente:
1. o oscilador amortecido original em (t);
2. a equação transformada sem amortecimento em (t);
3. a equação padrão de Mathieu em (z);

satisfazem as relações de similaridade e escala derivadas analiticamente.

## Transformações

Para (q=e^{-\gamma t}y), com
\[
S=\begin{pmatrix}1&0\\-\gamma&1\end{pmatrix},
\]
vale
\[
M_q(T)=e^{-\gamma T}S M_y(T)S^{-1}.
\]

Com (z=\Omega t/2) e (D=\operatorname{diag}(1,\Omega/2)),
\[
M_y(T)=D M_z(\pi)D^{-1}.
\]

A equação padrão é (Y''+[a-2Q\cos(2z)]Y=0), com
\[
a=\frac{4(1-\gamma^2)}{\Omega^2},\qquad
Q=-\frac{2\varepsilon}{\Omega^2}.
\]

## Protocolo

Três pares de amplitude e frequência próximos à banda estreita previamente identificada. As três matrizes fundamentais foram integradas independentemente por DOP853, com tolerâncias relativas (2,3\times10^{-13}), absolutas (2,3\times10^{-14}) e passo máximo de 1/3000 do período. O teste compara as matrizes completas, seus traços e os determinantes previstos por Liouville.

## Resultado homologado — CI 49802907402

<https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49802907402>

As três matrizes de monodromia concordaram nas três combinações:
| ε | Ω | a | Q | erro máx. em M_y | erro máx. em M_q |
|---:|---:|---:|---:|---:|---:|
| 0,7120757568125 | 0,6381155000 | 9,814549337220 | −3,497499072703 | 7,550×10⁻¹⁵ | 3,331×10⁻¹⁵ |
| 0,7120758056375 | 0,6381248500 | 9,814261727784 | −3,497396820413 | 4,718×10⁻¹⁵ | 5,690×10⁻¹⁵ |
| 0,7120758544625 | 0,6381345000 | 9,813964903495 | −3,497291284317 | 4,663×10⁻¹⁵ | 3,442×10⁻¹⁵ |

A discrepância máxima entre traços amortecidos foi (3,553\times10^{-15}). Os erros máximos dos determinantes foram (3,109\times10^{-15}) para (M_y) e (1,998\times10^{-15}) para (M_q), consistentes com (det M_y=1) e (det M_q=e^{-2\gamma T}).

## Interpretação

O teste confirma numericamente, em precisão muito superior às tolerâncias fixadas, a transformação entre as três formulações e o sinal/convenção de (Q). Não foi detectado erro de fator temporal, amortecimento ou sinal no mapeamento.

Esta checagem não constitui uma determinação independente do diagrama global de Mathieu: as três formulações são integrações da mesma equação transformada. Seu valor é auditar a equivalência das representações e evitar erros de implementação.

## Próximo passo

Usar uma implementação independente das características de Mathieu ou uma formulação espectral de Hill para calcular expoentes sem integrar a equação temporal. A comparação deverá ser feita nos parâmetros ((a,Q)) acima e deverá resolver a pequena diferença entre o expoente de Mathieu e o limiar de amortecimento (gamma).

## Limites

Amostra finita de três pares. A concordância numérica valida a transformação e a implementação; não prova que a modulação seja produzida pela geometria do Espaço Nano-Oscilante.
