# Evolução temporal das diferenças entre estados Hadamard em FLRW

## Objetivo

Acompanhar no tempo as diferenças de densidade e pressão entre uma referência Hadamard e seis estados gaussianos excitados por uma transformação de Bogoliubov com perfil gaussiano. O estudo estende o cálculo pontual em \(\eta=1.2\) para o intervalo \(1\leq\eta\leq2\).

## Modelo e estado

Campo escalar livre, massivo e minimamente acoplado, \(m=1\), em fundo FLRW plano suave:
- \(a(\eta)=1\) para \(\eta\leq1/2\);
- interpolação \(C^\infty\);
- \(a(\eta)=\eta^2\) para \(\eta\geq1\).

A referência Hadamard é obtida evoluindo o vácuo de Minkowski da região estática passada. Os estados excitados são
\[
\widetilde v_k=\alpha_kv_k+\beta_kv_k^*,\quad
\alpha_k=\sqrt{1+|\beta_k|^2},\quad
\beta_k=b e^{-(k/2)^2}e^{i\theta},
\]
com \(b\in\{0.1,0.3\}\) e \(\theta\in\{0,\pi/2,\pi\}\). O perfil gaussiano é suave e Schwartz em \(\mathbf k\), portanto a diferença de funções de dois pontos é suave e a condição Hadamard é preservada.

## Observáveis e conservação

Calculam-se diretamente \(\Delta\rho=\rho_{\rm excitado}-\rho_{\rm ref}\) e \(\Delta p=p_{\rm excitado}-p_{\rm ref}\). Como ambos os estados são avaliados na mesma geometria, os contratermos locais comuns cancelam.

A conservação é verificada por derivada analítica dos modos:
\[
\Delta\rho'+3\mathcal H(\Delta\rho+\Delta p)=0.
\]
Não são usadas diferenças finitas temporais para validar essa identidade.

## Resultados representativos

Para \(b=0.1,\theta=0\), em unidades \(m^4\):

| \(\eta\) | \(\Delta\rho\) | \(\Delta p\) |
|---:|---:|---:|
| 1.0 | \(+3.3321296277\times10^{-3}\) | \(+2.4887764990\times10^{-2}\) |
| 1.2 | \(-4.7205003879\times10^{-3}\) | \(+2.9148856905\times10^{-3}\) |
| 1.5 | \(-1.7215274469\times10^{-3}\) | \(+6.7074444029\times10^{-5}\) |
| 2.0 | \(-1.8282525444\times10^{-4}\) | \(-1.0659981902\times10^{-4}\) |

A densidade muda de sinal entre \(\eta=1\) e \(\eta=1.2\), e sua magnitude diminui nos instantes posteriores amostrados. A pressão também varia de sinal e magnitude. Isso é uma trajetória específica de estado e fundo, não uma lei universal.

## Validação numérica e CI

CI aprovada: [run 49643695868](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49643695868).

Protocolo: \(K=12\), \(\Delta k=0.025\), 41 tempos igualmente espaçados em \([1,2]\), DOP853, comparação de integração com passo máximo reduzido por fator quatro e comparação de malha \(\Delta k=0.05\) com \(0.025\).

- Maior resíduo relativo analítico de conservação, em seis estados e 41 tempos: \(8.296\times10^{-11}\).
- Erro máximo combinado Wronskiano/normalização dos estados excitados: \(6.217\times10^{-15}\).
- Diferença absoluta máxima ao reduzir o passo de integração: \(5.735\times10^{-12}\).
- Diferença absoluta máxima ao refinar a malha de momento: \(3.603\times10^{-12}\).
- Normalizadas pela escala global máxima dos sinais, \(7.728\times10^{-2}\), as diferenças são \(7.421\times10^{-11}\) (ODE) e \(4.662\times10^{-11}\) (malha).

Duas tentativas iniciais de CI falharam por critério excessivamente sensível a valores de \(\Delta\rho\) ou \(\Delta p\) próximos de zero: a maior diferença relativa local era dominada por denominadores quase nulos. O critério foi corrigido para reportar diferenças absolutas e normalização pela escala global do sinal. Nenhum dado físico ou identidade de conservação foi relaxado. A execução final passou.

## Interpretação e limites

1. A família é Hadamard por construção analítica, como perturbação suave da referência Hadamard.
2. A conservação da diferença é satisfeita numericamente com derivada analítica.
3. A evolução observada é dependente do estado e do fundo. Não foi encontrada uma contribuição universal com \(p=-\rho\).
4. O fundo continua prescrito. Não há retroação semiclassica.
5. O campo escalar livre usado aqui é um sistema de referência; sua ação não foi identificada com uma ação do setor nano-oscilante.
6. Não há evidência de energia escura nem demonstração de mecanismo nano.

## Reprodutibilidade

- Verificador: verificadores/evolucao_temporal_estados_hadamard_flrw.py.
- Dependência local: verificadores/estados_hadamard_excitados_flrw.py.
- Workflow: .github/workflows/evolucao-temporal-estados-hadamard-flrw.yml.
- CI: [49643695868 — success](https://github.com/Gabihenri/espaco-nano-oscilante).
