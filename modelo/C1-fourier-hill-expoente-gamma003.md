# C1 — expoente de Floquet independente por Fourier–Hill (γ = 0,03)

## Objetivo

Comparar o expoente extraído da monodromia temporal do oscilador amortecido com uma determinação independente do expoente característico por truncamento de Fourier da equação de Mathieu.

## Formulação espectral

A equação padrão é
\[
Y''+[a-2Q\cos(2z)]Y=0.
\]
No setor antiperiódico relevante, usa-se
\[
Y(z)=e^{i\nu z}\sum_{n\in\mathbb Z}c_ne^{2inz},
\qquad \nu=1-i\sigma.
\]
O multiplicador por período (\pi) é
\[
e^{i\nu\pi}=-e^{\sigma\pi}.
\]
Substituindo a série, obtém-se o problema tridiagonal infinito
\[
a c_n=(\nu+2n)^2c_n+Q(c_{n-1}+c_{n+1}).
\]
O sistema foi truncado em (n=-N,\ldots,N), ajustando (\sigma) para que o autovalor selecionado coincida com (a) na parte real. O resíduo imaginário foi monitorado.

A relação com o expoente amortecido é
\[
\mu_q=\frac{\Omega}{2}\sigma-\gamma.
\]

## Resultado homologado — CI 49803511793

A auditoria foi aprovada para três pares ((\varepsilon,\Omega)) e seis truncagens (N=6,8,10,12,16,20).

| ε | Ω | σ Fourier–Hill (N=20) | σ direto | μ_q direto |
|---:|---:|---:|---:|---:|
| 0,7120757568125 | 0,6381155000 | 0,094026865297605 | 0,094026865297605 | 8,1406964×10⁻¹¹ |
| 0,7120758056375 | 0,6381248500 | 0,094025518042233 | 0,094025518042234 | 9,7984364×10⁻⁹ |
| 0,7120758544625 | 0,6381345000 | 0,094024104390765 | 0,094024104390764 | 1,2421674×10⁻⁸ |

- discrepância máxima entre (\sigma) Fourier–Hill e monodromia direta: (1,701\times10^{-12});
- espalhamento máximo entre truncagens: (1,700\times10^{-12});
- resíduo imaginário máximo do autovalor: (2,298\times10^{-10}), concentrado em (N=6); para (N\ge8), os resíduos ficaram abaixo de (1,9\times10^{-13});
- erro máximo do determinante de Liouville: (2,442\times10^{-15}).

## Interpretação

O expoente característico da equação de Mathieu no setor antiperiódico foi reproduzido por um método espectral de Fourier–Hill e concorda com a monodromia temporal dentro de aproximadamente (2\times10^{-12}). A convergência entre truncagens (N\ge8) é ainda mais forte.

Este resultado fornece uma checagem espectral independente da integração temporal para os três pontos. O primeiro ponto está extremamente próximo do limiar amortecido ((\mu_q\approx8,1\times10^{-11})); sua classificação como crescimento positivo é numericamente delicada e deve ser tratada separadamente de uma afirmação física robusta.

## Próximo passo

Mapear o resíduo (\mu_q=(\Omega/2)\sigma-\gamma) em uma vizinhança bidimensional de ((a,Q)), com controle de precisão e truncagem, para separar a fronteira espectral de Mathieu da fronteira de amortecimento. Não extrapolar os três pontos para uma banda global.

## Limites

Truncagens finitas e três pares de parâmetros; o método não prova o diagrama espectral completo. A equação continua sendo um toy model com modulação prescrita, sem derivação a partir das equações geométricas do Espaço Nano-Oscilante.
