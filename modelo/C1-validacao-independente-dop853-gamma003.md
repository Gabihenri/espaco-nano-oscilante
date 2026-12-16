# C1 — validação independente da monodromia por DOP853 (γ = 0,03)

## Motivação

A convergência da banda estreita foi testada com propagadores por produtos de matrizes de evolução com coeficiente congelado. Uma checagem independente deve integrar diretamente o sistema amortecido original por um método adaptativo de alta ordem e comparar a matriz de monodromia.

## Equação

\[
\ddot q+2\gamma\dot q+[1+\varepsilon\cos(\omega t)]q=0,
\qquad \gamma=0,03.
\]

Pela identidade de Liouville, o determinante exato da monodromia em um período (T=2\pi/\omega) é

\[
\det M(T)=\exp(-2\gamma T).
\]

O expoente líquido é calculado a partir do raio espectral da matriz de monodromia amortecida.

## Protocolo

- três amplitudes representativas: 0,7120757568125; 0,7120758056375; 0,7120758544625;
- três frequências na banda local: 0,6381155; 0,63812485; 0,6381345;
- integração direta das duas soluções fundamentais por DOP853;
- tolerâncias relativas e absolutas 2,3×10⁻¹⁴ e passo máximo T/3000;
- comparação com propagador independente por produto de exponenciais de matrizes congeladas, 65536 passos;
- comparação de traço e expoente, além do determinante de Liouville.

## Estado

Verificador e workflow criados; CI pendente. O teste é um cruzamento independente de integradores, não uma prova analítica do espectro.

## Limites

Amostra finita de amplitudes e frequências. A concordância numérica valida a integração da equação diferencial prescrita; não deriva a modulação das equações físicas do Espaço Nano-Oscilante.
