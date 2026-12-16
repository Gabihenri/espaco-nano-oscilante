# C1 — monotonicidade local em amplitude das bandas amortecidas

## Objetivo

Testar se os dois brackets de ordem 3 sensíveis ao corte apresentam crescimento local monotônico do expoente máximo de Floquet quando a amplitude \(\epsilon\) varia em uma vizinhança mais ampla do que a bisseção anterior.

## Protocolo

- Casos: \((\gamma,n)=(0.01,3)\) e \((0.03,3)\).
- Centros das varreduras: \(\epsilon=0.4974182129\) e \(0.7120788574\).
- 13 amplitudes uniformemente espaçadas em \(\pm1.5\times10^{-4}\) em torno de cada centro.
- Resoluções: (3201 frequências, 1024 subpassos) e (6401, 2048).
- Janela espectral: semi-largura 0.16 centrada em \(2\sqrt{1-\gamma^2}/3\).
- Cortes registrados para comparação: \(10^{-7},10^{-6},10^{-5}\).
- Controle do determinante: erro máximo \(5\times10^{-10}\).

## Métricas

O verificador registra todos os \(\mu_{q,max}\), a frequência do pico, incrementos consecutivos em amplitude, monotonicidade não decrescente segundo tolerância numérica \(10^{-10}\), diferença entre resoluções e primeiro ponto amostrado acima de cada corte.


## Resultado homologado — CI 49778957612

Execução: [workflow 49778957612](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49778957612), job `local-amplitude-audit` concluído com `success`.

Nos dois casos, os 13 valores de \(\mu_{q,\max}\) foram não decrescentes nas duas resoluções, com incremento mínimo positivo:

| \(\gamma\) | Resolução | Incremento mínimo | Incremento máximo | Diferença máxima entre resoluções |
|---:|---:|---:|---:|---:|
| 0.01 | 3201 / 1024 | 1.5297955e-6 | 1.5328653e-6 | 3.5875909e-8 |
| 0.01 | 6401 / 2048 | 1.5297908e-6 | 1.5328605e-6 | 3.5875909e-8 |
| 0.03 | 3201 / 1024 | 3.2088574e-6 | 3.2261462e-6 | 2.0237755e-7 |
| 0.03 | 6401 / 2048 | 3.2171542e-6 | 3.2190123e-6 | 2.0237755e-7 |

A frequência do pico permaneceu em torno de 0.653933332 para \(\gamma=0.01\); para \(\gamma=0.03\), deslocou-se discretamente de 0.638166599 para 0.638066599 na grade grossa e permaneceu em 0.638116599 na grade fina. Isso indica que, no intervalo amostrado, a mudança de \(\mu_{q,\max}\) é dominada pelo crescimento do expoente no pico, com pequena sensibilidade de localização espectral.

Primeiro ponto amostrado acima dos cortes:

| \(\gamma\) | Corte | Grade 3201/1024 | Grade 6401/2048 |
|---:|---:|---:|---:|
| .01 | 1e-7 | .4974182129 | .4974182129 |
| .01 | 1e-6 | .4974432129 | .4974432129 |
| .01 | 1e-5 | não detectado | não detectado |
| .03 | 1e-7 | .7120788574 | .7120788574 |
| .03 | 1e-6 | .7121038574 | .7121038574 |
| .03 | 1e-5 | .7121788574 | .7121538574 |

O erro máximo do determinante reportado permaneceu da ordem de \(10^{-14}\), muito abaixo do limite de controle. A monotonicidade local é, portanto, robusta nas amostras e resoluções executadas. O ponto de corte \(10^{-5}\) no caso \(\gamma=.03\) difere em uma amostra entre resoluções, reforçando que a posição de um cruzamento operacional depende do corte e da discretização.

**Conclusão:** homologada monotonicidade não decrescente de \(\mu_{q,\max}(\epsilon)\) nos dois intervalos discretos examinados, para as duas resoluções. Não se demonstra monotonicidade global, derivada contínua positiva, fronteira espectral contínua nem lei universal. O resultado permanece restrito ao oscilador de Mathieu amortecido com modulação prescrita.

## Limitações

A monotonicidade, se observada, vale apenas no intervalo discreto e na janela espectral testada. O máximo é amostrado sobre frequências finitas; não é um máximo global contínuo. Os cortes são convenções operacionais. O modelo continua sendo o oscilador de Mathieu amortecido com modulação prescrita, sem derivação das equações cosmológicas do Espaço Nano-Oscilante.
