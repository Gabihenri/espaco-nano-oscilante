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
Assim, o multiplicador por período (\pi) é
\[
e^{i\nu\pi}=-e^{\sigma\pi}.
\]
Substituindo a série na equação, obtém-se o problema tridiagonal infinito
\[
a c_n=(\nu+2n)^2c_n+Q(c_{n-1}+c_{n+1}).
\]
A auditoria trunca (n=-N,\ldots,N) e procura o autovalor mais próximo de (a), ajustando (\sigma) para que sua parte real coincida com (a). O resíduo imaginário é registrado como diagnóstico da truncagem.

A relação com o expoente amortecido é
\[
\mu_q=\frac{\Omega}{2}\sigma-\gamma.
\]

## Protocolo

- três pares ((\varepsilon,\Omega)) da banda estreita;
- (a=4(1-\gamma^2)/\Omega^2), (Q=-2\varepsilon/\Omega^2);
- truncagens (N=6,8,10,12,16,20);
- busca de (\sigma\in[0,09;0,098]);
- comparação com monodromia direta por DOP853;
- controle do determinante de Liouville e da realidade do multiplicador dominante negativo.

## Estado

Verificador e workflow adicionados; CI pendente. Esta é a primeira comparação com um método espectral Fourier–Hill, distinto da integração temporal.

## Limites

A truncagem de Fourier é finita; a seleção do ramo é local ao setor antiperiódico e aos três pares testados. Não constitui prova de estabilidade global nem conecta a modulação prescrita à geometria física do Espaço Nano-Oscilante.
