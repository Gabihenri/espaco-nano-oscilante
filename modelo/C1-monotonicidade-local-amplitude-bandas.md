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

## Limitações

A monotonicidade, se observada, vale apenas no intervalo discreto e na janela espectral testada. O máximo é amostrado sobre frequências finitas; não é um máximo global contínuo. Os cortes são convenções operacionais. O modelo continua sendo o oscilador de Mathieu amortecido com modulação prescrita, sem derivação das equações cosmológicas do Espaço Nano-Oscilante.
