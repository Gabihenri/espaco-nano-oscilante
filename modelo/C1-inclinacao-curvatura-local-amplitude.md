# C1 — inclinação e curvatura locais das bandas amortecidas

## Pergunta

A monotonicidade amostrada de \(\mu_{q,\max}(\epsilon)\) é aproximadamente linear na vizinhança dos dois brackets de ordem 3, e as estimativas locais são estáveis sob refinamento numérico?

## Protocolo

- Casos \((\gamma,n)=(.01,3),(.03,3)\), mesmos centros e faixa \(\pm1.5\times10^{-4}\) da auditoria de monotonicidade.
- 13 amplitudes uniformes.
- Resoluções (3201 frequências, 1024 subpassos) e (6401, 2048).
- Ajuste quadrático de \(\mu_{q,\max}\) em função de \(\epsilon\); registro de inclinação linear, curvatura, \(R^2\), resíduo máximo e diferenças segundas discretas.
- Controle do determinante com tolerância \(5\times10^{-10}\).

## Interpretação prevista

Inclinação positiva e estável apoiaria uma descrição local crescente. Curvatura pequena e resíduo baixo seriam compatíveis com linearidade aproximada apenas no intervalo testado. Não interpretar o ajuste como lei universal ou derivada analítica.

## Limitações

O máximo espectral é calculado numa janela e grade finitas; os coeficientes do oscilador são prescritos. Ajustes polinomiais finitos não certificam derivadas contínuas nem transições físicas do Espaço Nano-Oscilante.
