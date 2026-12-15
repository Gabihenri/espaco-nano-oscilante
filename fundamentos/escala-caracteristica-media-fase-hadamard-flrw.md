# Dependência da média de fase Hadamard na escala característica

## Objetivo

Quantificar como a diferença média do tensor energia-momento depende da escala \(k_c\) do perfil de excitação \(f_k=\exp[-(k/k_c)^2]\). Mantém-se a mesma referência Hadamard, geometria e amplitude, variando somente \(k_c\).

## Definição

A média uniforme sobre a fase elimina a interferência:
\[
\langle\Delta |X_k|^2\rangle_\theta
=2b^2e^{-2(k/k_c)^2}|X_k|^2.
\]
Para \(b=0.1\), a densidade e a pressão relativas são integrais espectrais ponderadas por esse filtro. O parâmetro \(k_c\) controla a faixa de modos excitados; não é, sem uma relação física adicional, uma escala nanométrica em unidades SI.

## Protocolo numérico

- Campo escalar livre, massivo, minimamente acoplado, \(m=1\).
- Referência Hadamard obtida por evolução desde a região estática passada.
- Fundo FLRW suave, \(a(\eta)=\eta^2\) para \(\eta\ge1\).
- Amplitude \(b=0.1\), fases já uniformemente promediadas.
- \(k_c\in\{0.5,1,2,4,8\}\).
- Instantes \(\eta\in\{1.2,1.5,2.0\}\).
- Integração principal: \(K=32,\Delta k=0.025\).
- Controle independente de corte: \(K=24\) contra \(K=32\).
- Controle de quadratura: \(\Delta k=0.05\) contra \(0.025\).
- Conservação testada pela derivada analítica dos modos.

## Resultados

Unidades naturais \(m^4\). \(w_\Delta=\Delta p/\Delta\rho\) é a razão da diferença de estados, não a equação de estado do universo total.

### Em \(\eta=1.2\)

| \(k_c\) | \(\Delta\rho\) | \(\Delta p\) | \(w_\Delta\) |
|---:|---:|---:|---:|
| 0.5 | \(5.32881\times10^{-6}\) | \(-2.02351\times10^{-6}\) | −0.3797 |
| 1.0 | \(4.46120\times10^{-5}\) | \(-1.32607\times10^{-5}\) | −0.2972 |
| 2.0 | \(4.33001\times10^{-4}\) | \(-6.10417\times10^{-5}\) | −0.1410 |
| 4.0 | \(5.23240\times10^{-3}\) | \(+4.73398\times10^{-4}\) | +0.0905 |
| 8.0 | \(6.80626\times10^{-2}\) | \(+2.13783\times10^{-2}\) | +0.3141 |

### Em \(\eta=1.5\)

| \(k_c\) | \(\Delta\rho\) | \(\Delta p\) | \(w_\Delta\) |
|---:|---:|---:|---:|
| 0.5 | \(2.82584\times10^{-6}\) | \(-1.51390\times10^{-6}\) | −0.5357 |
| 1.0 | \(2.09764\times10^{-5}\) | \(-9.38206\times10^{-6}\) | −0.4473 |
| 2.0 | \(1.52029\times10^{-4}\) | \(-2.95530\times10^{-5}\) | −0.1944 |
| 4.0 | \(1.13555\times10^{-3}\) | \(+2.28527\times10^{-4}\) | +0.2012 |
| 8.0 | \(1.17175\times10^{-2}\) | \(+3.51136\times10^{-3}\) | +0.2997 |

### Em \(\eta=2.0\)

| \(k_c\) | \(\Delta\rho\) | \(\Delta p\) | \(w_\Delta\) |
|---:|---:|---:|---:|
| 0.5 | \(5.74738\times10^{-7}\) | \(4.25947\times10^{-7}\) | +0.7411 |
| 1.0 | \(3.68459\times10^{-6}\) | \(2.88285\times10^{-6}\) | +0.7824 |
| 2.0 | \(1.93335\times10^{-5}\) | \(1.27101\times10^{-5}\) | +0.6574 |
| 4.0 | \(1.26961\times10^{-4}\) | \(3.14951\times10^{-5}\) | +0.2481 |
| 8.0 | \(1.28536\times10^{-3}\) | \(3.17406\times10^{-4}\) | +0.2469 |

## Validação

CI aprovada: [run 49645478139](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49645478139).

- Erro máximo do Wronskiano: \(3.759\times10^{-13}\).
- Resíduo relativo máximo da conservação: \(4.426\times10^{-16}\).
- Diferença relativa máxima ao variar corte \(K=24\to32\): \(3.035\times10^{-7}\).
- Diferença relativa máxima ao refinar \(\Delta k=0.05\to0.025\): \(1.936\times10^{-10}\).

## Interpretação

1. A amplitude da resposta cresce fortemente com \(k_c\), pois o filtro inclui uma faixa maior de modos. O crescimento não é universalmente uma lei de potência: os pesos modais e a evolução FLRW também variam com \(k\).
2. A razão \(w_\Delta\) muda com \(k_c\) e com o tempo. Em \(\eta=1.2\), por exemplo, passa de negativa para positiva entre \(k_c=2\) e \(4\).
3. Nenhuma das curvas representa por si só o tensor energia-momento total nem uma componente cosmológica autônoma.
4. A convergência numérica no intervalo testado não elimina a necessidade de derivar \(k_c\), \(b\) e a distribuição de estados de uma teoria física.
5. O fundo é prescrito e não há retroação semiclassica; o campo de referência não foi identificado com o setor nano-oscilante.
6. Não há conversão para unidades SI nem correspondência estabelecida entre \(k_c\) e comprimentos nanométricos. Essa identificação exige definir a escala de comprimento conforme e a normalização do fator de escala.

## Reprodutibilidade

- Verificador: verificadores/escala_media_fase_hadamard.py.
- Dependência: verificadores/estados_hadamard_excitados_flrw.py.
- Workflow: .github/workflows/escala-media-fase-hadamard.yml.
