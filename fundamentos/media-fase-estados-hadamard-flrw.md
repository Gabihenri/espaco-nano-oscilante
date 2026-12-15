# Média uniforme de fase dos estados Hadamard excitados em FLRW

## Pergunta

A média uniforme sobre a fase de Bogoliubov elimina a interferência linear e deixa uma contribuição quadrática persistente? A resposta é obtida no tensor energia-momento relativo à referência Hadamard, no mesmo fundo.

## Construção analítica

Para cada modo:
\[
\widetilde v_k=\alpha_kv_k+\beta_kv_k^*,\quad
\beta_k=b f_k e^{i\theta},\quad
\alpha_k=\sqrt{1+b^2f_k^2},\quad
f_k=e^{-(k/k_c)^2}.
\]
Para \(X_k=v_k\) ou \(q_k=v_k'-\mathcal H v_k\):
\[
|\widetilde X_k|^2-|X_k|^2
=2bf_k\sqrt{1+b^2f_k^2}\,
\operatorname{Re}(e^{-i\theta}X_k^2)
+2b^2f_k^2|X_k|^2.
\]
A média uniforme \(\langle\cdot\rangle_\theta=(2\pi)^{-1}\int_0^{2\pi}d\theta(\cdot)\) anula exatamente o termo de interferência:
\[
\boxed{\langle|\widetilde X_k|^2-|X_k|^2\rangle_\theta
=2b^2f_k^2|X_k|^2.}
\]
Logo, para esta família e para observáveis quadráticos no campo, a resposta média é exatamente proporcional a \(b^2\), sem termos de ordem superior em \(b\). Isso é mais forte que uma truncagem perturbativa. A média de estados é uma mistura estatística sobre fases; não se deve presumir que a mistura seja um estado puro ou gaussiano.

## Protocolo

- Campo escalar livre, massivo e minimamente acoplado, \(m=1\).
- Fundo FLRW suave: estático no passado, interpolação \(C^\infty\), \(a(\eta)=\eta^2\) para \(\eta\ge1\).
- Referência Hadamard obtida por evolução do vácuo de Minkowski da região estática.
- Perfil \(f_k=e^{-(k/2)^2}\), \(k_c=2\).
- \(K=16\), \(\Delta k=0.025\), \(b\in\{0.01,0.04,0.1,0.3\}\).
- Instantes \(\eta\in\{1.0,1.2,1.5,2.0\}\).
- Verificação independente da média analítica por média discreta de oito fases equiespaçadas.

## Resultados

Unidades \(m^4\). A equação de estado abaixo é \(w_\Delta=\langle\Delta p\rangle_\theta/\langle\Delta\rho\rangle_\theta\), não a equação de estado do universo total.

| \(\eta\) | \(b\) | \(\langle\Delta\rho\rangle_\theta\) | \(\langle\Delta p\rangle_\theta\) | \(w_\Delta\) |
|---:|---:|---:|---:|---:|
| 1.0 | 0.01 | \(1.36191\times10^{-5}\) | \(3.63776\times10^{-6}\) | +0.2671 |
| 1.0 | 0.10 | \(1.36191\times10^{-3}\) | \(3.63776\times10^{-4}\) | +0.2671 |
| 1.0 | 0.30 | \(1.22572\times10^{-2}\) | \(3.27398\times10^{-3}\) | +0.2671 |
| 1.2 | 0.01 | \(4.33001\times10^{-6}\) | \(-6.10417\times10^{-7}\) | −0.1410 |
| 1.2 | 0.10 | \(4.33001\times10^{-4}\) | \(-6.10417\times10^{-5}\) | −0.1410 |
| 1.2 | 0.30 | \(3.89701\times10^{-3}\) | \(-5.49375\times10^{-4}\) | −0.1410 |
| 1.5 | 0.01 | \(1.52029\times10^{-6}\) | \(-2.95530\times10^{-7}\) | −0.1944 |
| 1.5 | 0.10 | \(1.52029\times10^{-4}\) | \(-2.95530\times10^{-5}\) | −0.1944 |
| 1.5 | 0.30 | \(1.36826\times10^{-3}\) | \(-2.65977\times10^{-4}\) | −0.1944 |
| 2.0 | 0.01 | \(1.93335\times10^{-7}\) | \(1.27101\times10^{-7}\) | +0.6574 |
| 2.0 | 0.10 | \(1.93335\times10^{-5}\) | \(1.27101\times10^{-5}\) | +0.6574 |
| 2.0 | 0.30 | \(1.74002\times10^{-4}\) | \(1.14391\times10^{-4}\) | +0.6574 |

A razão \(w_\Delta\) varia com o tempo e não é \(-1\). A densidade média é positiva nos instantes amostrados e decresce fortemente entre \(\eta=1\) e \(\eta=2\), mas isso não a transforma em componente cosmológica constante. A proporcionalidade exata em \(b^2\) é confirmada pelos valores para amplitudes distintas.

## Conservação e controles numéricos

A derivada temporal foi calculada analiticamente a partir dos modos. Em cada instante:
\[
\langle\Delta\rho\rangle_\theta'
+3\mathcal H(\langle\Delta\rho\rangle_\theta+
\langle\Delta p\rangle_\theta)=0.
\]

CI aprovada: [run 49644816023](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49644816023).

- Resíduo relativo máximo de conservação: \(1.967\times10^{-16}\).
- Erro máximo do Wronskiano da referência: \(6.883\times10^{-15}\).
- Diferença máxima entre média analítica e média discreta de oito fases: \(4.005\times10^{-15}\).

## Interpretação e limites

1. A média de fase elimina exatamente a interferência linear; resta a contribuição de ocupação quadrática \(2b^2f_k^2\).
2. O resultado é uma média estatística sobre a família escolhida, não um mecanismo que gere aleatoriamente ou dinamicamente essa distribuição de fases.
3. \(w_\Delta\) não se aproxima de uma constante cosmológica no intervalo estudado.
4. O tensor é uma diferença relativa entre estados na mesma geometria; contratermos geométricos comuns cancelam.
5. O fundo é prescrito. Não se resolveu a equação semiclassica com retroação.
6. O campo de referência não foi identificado com o setor nano-oscilante. Não há evidência de energia escura.

## Reprodutibilidade

- Verificador: verificadores/media_fase_estados_hadamard.py.
- Dependência: verificadores/estados_hadamard_excitados_flrw.py.
- Workflow: .github/workflows/media-fase-estados-hadamard.yml.
