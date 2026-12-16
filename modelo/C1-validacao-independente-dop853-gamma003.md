# C1 — validação independente da monodromia por DOP853 (γ = 0,03)

## Motivação

A convergência da banda estreita foi testada com propagadores por produtos de matrizes de evolução com coeficiente congelado. Esta etapa integrou diretamente o sistema amortecido original por DOP853 e comparou a monodromia com um segundo propagador por exponenciais matriciais congeladas.

## Equação e controle exato

\[
\ddot q+2\gamma\dot q+[1+\varepsilon\cos(\omega t)]q=0,
\qquad \gamma=0,03.
\]

Pela identidade de Liouville, para (T=2\pi/\omega),

\[
\det M(T)=\exp(-2\gamma T).
\]

O expoente líquido é calculado a partir do raio espectral da matriz de monodromia amortecida.

## Protocolo

- três amplitudes: 0,7120757568125; 0,7120758056375; 0,7120758544625;
- três frequências: 0,6381155; 0,63812485; 0,6381345;
- integração das duas soluções fundamentais por DOP853, tolerâncias relativas e absolutas 2,3×10⁻¹⁴ e passo máximo T/3000;
- comparação com produto de exponenciais de matrizes congeladas em 65536 passos;
- comparação do traço e do expoente, além do determinante de Liouville.

## Resultado homologado — CI 49802386148

A execução corrigida concluiu com sucesso nos nove pares amplitude–frequência:
- discrepância máxima do traço: 1,611×10⁻¹⁰;
- discrepância máxima do expoente: 3,667×10⁻¹¹;
- erro máximo do determinante em relação a exp(−2γT): 3,886×10⁻¹⁵.

A primeira execução, CI 49802263696, falhou por erro no verificador de referência: a exponencial de matriz congelada omitia o fator escalar (e^{-\gamma h}). A correção foi registrada no commit 92832ea. A falha não foi interpretada como refutação do modelo; ela identificou uma implementação incompleta do propagador comparativo. Após a correção, a CI 49802386148 aprovou.

## Interpretação

A concordância independente entre DOP853 e o produto de exponenciais, junto com a identidade de Liouville, dá suporte à confiabilidade numérica local da monodromia para os nove pontos examinados. Não valida todo o espectro, todas as amplitudes nem a derivação física da modulação.

## Próximo passo

Registrar explicitamente a transformação do oscilador amortecido para a equação padrão de Mathieu, fixando convenções para parâmetros e expoentes de Floquet. Depois, confrontar a solução numérica com uma implementação independente das características de Mathieu.

## Limites

Amostra finita de amplitudes e frequências. A concordância numérica valida a integração da equação diferencial prescrita; não deriva a modulação das equações físicas do Espaço Nano-Oscilante.
