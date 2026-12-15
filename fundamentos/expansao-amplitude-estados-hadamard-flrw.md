# Expansão em amplitude das diferenças de tensor para estados Hadamard

## Objetivo

Separar a dependência linear e quadrática na amplitude b da família de estados gaussianos excitados construída a partir da referência Hadamard em FLRW.

## Construção algébrica

Para cada modo:
\[
\widetilde v_k=\alpha_kv_k+\beta_kv_k^*,\quad
\beta_k=b f_k e^{i\theta},\quad
f_k=e^{-(k/k_c)^2},\quad
\alpha_k=\sqrt{1+b^2f_k^2}.
\]
Para qualquer variável modal linear X (em particular v ou q=v'−Hv):
\[
|\widetilde X_k|^2-|X_k|^2
=2b f_k\sqrt{1+b^2f_k^2}\operatorname{Re}(e^{-i\theta}X_k^2)
+2b^2f_k^2|X_k|^2.
\]
Logo, após integrar os modos:
\[
\Delta T=bT^{(1)}(\theta)+b^2T^{(2)}+O(b^3).
\]
A parte linear é interferência sensível à fase e troca sinal sob \(\theta\to\theta+\pi\). A contribuição quadrática é independente da fase. A expressão modal exata também contém a correção cúbica da normalização alpha.

## Protocolo numérico

Campo escalar livre, massivo e minimamente acoplado, m=1. Referência Hadamard obtida por evolução desde a região estática passada. Fundo suave com a(eta)=eta² para eta>=1. kc=2, K=16, dk=0.025. Instantes eta=1.2 e 2.0. Fases 0, pi/2, pi; amplitudes b=0.01,0.02,0.04,0.08.

## Coeficientes

Unidades m⁴. Valores para densidade e pressão:

| eta | fase | Tρ(1) | Tp(1) | Tρ(2) | Tp(2) |
|---:|---:|---:|---:|---:|---:|
| 1.2 | 0 | −0.05151781 | +0.02970640 | +0.04330011 | −0.00610417 |
| 1.2 | π/2 | −0.01027508 | −0.02470467 | +0.04330011 | −0.00610417 |
| 1.2 | π | +0.05151781 | −0.02970640 | +0.04330011 | −0.00610417 |
| 2.0 | 0 | −0.00201759 | −0.00118965 | +0.00193335 | +0.00127101 |
| 2.0 | π/2 | +0.00043261 | −0.00010890 | +0.00193335 | +0.00127101 |
| 2.0 | π | +0.00201759 | +0.00118965 | +0.00193335 | +0.00127101 |

## Controle da aproximação

A truncagem bT(1)+b²T(2) foi comparada com a expressão modal exata. Erro absoluto máximo considerando densidade e pressão:

| b | eta=1.2 | eta=2.0 |
|---:|---:|---:|
| 0.01 | 6.05e−9 | 4.00e−10 |
| 0.02 | 4.84e−8 | 3.20e−9 |
| 0.04 | 3.87e−7 | 2.56e−8 |
| 0.08 | 3.10e−6 | 2.05e−7 |

Ao dobrar b, o erro cresce aproximadamente por oito, conforme esperado para o termo omitido de ordem b³. Erro máximo do Wronskiano da referência: 5.662e−15.

## CI e reprodutibilidade

CI aprovada: https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49644210106

Verificador: verificadores/decomposicao_amplitude_estados_hadamard.py.
Dependência: verificadores/estados_hadamard_excitados_flrw.py.
Workflow: .github/workflows/decomposicao-amplitude-estados-hadamard.yml.

## Interpretação e limites

A contribuição linear é interferência coerente e depende da fase. A contribuição quadrática é independente da fase. A expansão é uma propriedade algébrica da família escolhida, não uma derivação dinâmica de b ou theta. O campo é um sistema de referência livre, não foi identificado com o setor nano-oscilante. O fundo é prescrito, sem retroação semiclassica. Não há conclusão sobre aceleração cosmológica ou energia escura.
