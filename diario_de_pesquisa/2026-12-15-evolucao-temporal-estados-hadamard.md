# Evolução temporal de estados excitados Hadamard em FLRW

**Data:** 15/12/2026

## Pergunta

Como evoluem \(\Delta\rho\) e \(\Delta p\) para seis estados gaussianos Hadamard em um fundo FLRW suave?

## Protocolo

Referência Hadamard construída por evolução desde a região estática passada. Campo escalar livre, massivo, minimamente acoplado, \(m=1\). Fundo \(a(\eta)=\eta^2\) para \(\eta\ge1\). Estados:
\[
\beta_k=b e^{-(k/2)^2}e^{i\theta},\quad
\alpha_k=\sqrt{1+|\beta_k|^2},
\]
com \(b=.1,.3\) e \(\theta=0,\pi/2,\pi\). Evolução em \(1\le\eta\le2\), \(K=12\), \(\Delta k=.025\), 41 amostras. A conservação é calculada por derivada analítica.

## Resultado representativo

Para \(b=.1,\theta=0\):

| eta | Δrho | Δp |
|---:|---:|---:|
| 1.0 | +3.3321296277e−3 | +2.4887764990e−2 |
| 1.2 | −4.7205003879e−3 | +2.9148856905e−3 |
| 1.5 | −1.7215274469e−3 | +6.7074444029e−5 |
| 2.0 | −1.8282525444e−4 | −1.0659981902e−4 |

A densidade troca de sinal e depois diminui em magnitude. A pressão também evolui e não mantém relação \(p=-\rho\).

## Validação

CI final aprovada: run 49643695868.

- Conservação analítica máxima relativa: \(8.296e-11\).
- Wronskiano/normalização máximo dos estados excitados: \(6.217e-15\).
- Diferença absoluta máxima ao refinar o passo ODE: \(5.735e-12\).
- Diferença absoluta máxima ao refinar \(\Delta k=.05\to.025\): \(3.603e-12\).
- Escala global dos sinais: \(7.728e-2\); diferenças normalizadas: \(7.421e-11\) (ODE) e \(4.662e-11\) (malha).

Duas execuções iniciais falharam devido a uma métrica relativa local mal condicionada perto de zeros. Foi substituída por diferenças absolutas e normalização global. A tolerância física da conservação e a normalização canônica foram mantidas.

## Conclusão

A evolução temporal da diferença de tensor para os estados Hadamard é conservada e numericamente convergente no protocolo testado, mas dependente do estado. O cálculo continua em fundo prescrito e não inclui retroação nem ação nano-oscilante. Não constitui evidência de energia escura.

## Próximo passo

Aumentar a análise para separar a contribuição quadrática em \(b\) da interferência linear em \(\beta\), estudar o limite de pequenas amplitudes e depois definir que ação dinâmica poderia preparar fisicamente esse estado. Não iniciar retroação sem especificar essa ação e os parâmetros gravitacionais renormalizados.
