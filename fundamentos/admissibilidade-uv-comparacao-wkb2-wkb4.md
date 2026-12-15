# Admissibilidade ultravioleta: comparação WKB2 e WKB4

## Objetivo

Quantificar a diferença entre as duas preparações finitas WKB2 e WKB4 por meio dos coeficientes de Bogoliubov e testar a convergência numérica da integral de energia de excitação no UV.

O fundo de referência é \(a(\eta)=\eta^2\), \(m=1\), em \(\eta_0=1\). Os modos são normalizados por \(W[v,v^*]=i\).

## Decomposição de Bogoliubov

Escrevemos o modo preparado em quarta ordem na base de segunda ordem:
\[
v_k^{[4]}=\alpha_kv_k^{[2]}+\beta_kv_k^{[2]*}.
\]
Pela normalização canônica:
\[
\alpha_k=\frac{W[v^{[4]},v^{[2]*}]}{i},\qquad
\beta_k=\frac{W[v^{[2]},v^{[4]}]}{i},
\]
onde \(W[f,g]=fg'-f'g\). Deve valer:
\[
|\alpha_k|^2-|\beta_k|^2=1.
\]

Em três dimensões espaciais, o teste de energia de excitação UV é proporcional a
\[
I(K)=\int_0^K dk\,k^3|\beta_k|^2.
\]
Se \(|\beta_k|\sim k^{-s}\), a cauda dessa integral converge apenas se \(s>2\). Esse teste é necessário para energia de excitação finita no regime considerado, mas não é suficiente para estabelecer a condição Hadamard.

## Protocolo numérico

- Malha logarítmica \(8\leq k\leq2048\), 257 pontos.
- Ajuste de lei de potência em \(k\geq64\).
- Verificação dos Wronskianos de ambos os modos e da identidade de Bogoliubov.
- Integral acumulada de \(k^3|\beta_k|^2\) para vários cortes UV.

A análise é numérica em uma janela finita. O expoente ajustado não substitui uma demonstração assintótica analítica.

## Limites interpretativos

WKB2 e WKB4 em tempo finito são duas prescrições de estado. Mesmo que a integral de energia de excitação entre elas convirja, isso não prova que qualquer uma seja Hadamard exata. A condição Hadamard requer estrutura ultravioleta de todos os graus, usualmente expressa pela diferença suave dos bidistribucionais de dois pontos. Uma queda em lei de potência finita não deve ser confundida com decaimento rápido arbitrário.

O cálculo não deriva o estado de uma dinâmica nano-oscilante, não calcula retroação e não estabelece energia escura.

## Resultados da CI

CI aprovada: [run 49638663902](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49638663902).

- Erro máximo da identidade \(|\alpha|^2-|\beta|^2=1\): \(8.882\times10^{-16}\).
- Erro máximo dos Wronskianos WKB2 e WKB4: \(4.441\times10^{-16}\).
- Ajuste em \(k\geq64\): \(|\beta_k|\propto k^{-4.000137}\).
- Integral acumulada \(I(K)=\int_0^K dk\,k^3|\beta_k|^2\), na malha testada:

| Corte \(K\) | \(I(K)\) |
|---:|---:|
| 32 | \(1.58422254\times10^{-5}\) |
| 64 | \(1.59033571\times10^{-5}\) |
| 128 | \(1.59071687\times10^{-5}\) |
| 256 | \(1.59074068\times10^{-5}\) |
| 512 | \(1.59074217\times10^{-5}\) |
| 1024 | \(1.59074226\times10^{-5}\) |
| 2048 | \(1.59074226\times10^{-5}\) |

A cauda é compatível com convergência da energia de excitação relativa entre essas duas preparações. O valor é proporcional à convenção de normalização e não inclui fatores físicos globais do tensor.

## Interpretação

O decaimento observado \(k^{-4}\) é suficiente para a integral tridimensional de energia de excitação \(\int dk\,k^3|\beta_k|^2\) convergir. Isso é uma conclusão mais fraca do que a condição Hadamard: uma diferença de estados Hadamard requer regularidade ultravioleta muito mais forte, associada à suavidade da diferença dos bidistribucionais. A comparação entre truncamentos WKB finitos não estabelece essa propriedade.

Portanto, o resultado não valida WKB2 nem WKB4 como estado Hadamard exato. Ele apenas quantifica a transformação entre as duas prescrições e mostra que a energia de excitação relativa, nesse teste, é finita.
