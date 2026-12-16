# C1 — convergência das bandas secundárias de Mathieu

## Pergunta

As bandas de ordens 3 e 4 observadas na varredura anterior permanecem estáveis sob refinamento independente da grade de frequências e do integrador temporal?

## Protocolo

Equação toy:
\[
\ddot q+[1+\epsilon\cos(\Omega t)]q=0.
\]
Amplitudes \(\epsilon\in\{0.20,0.30\}\), ordens \(n=3,4\), centros \(2/n\).

**Refinamento espectral:** 801, 1601 e 3201 frequências em cada janela, mantendo 1024 subpassos por período.

**Refinamento temporal:** 512, 1024 e 2048 subpassos por período, mantendo 1601 frequências.

A instabilidade é classificada por \(\mu>10^{-6}\). A largura reportada é a distância entre a primeira e a última amostra acima do limiar; portanto, é uma estimativa dependente da grade. A frequência do máximo também é amostrada.

## Critério de auditoria

O determinante da matriz de monodromia deve permanecer próximo de 1, com tolerância \(5\times10^{-10}\). O teste não presume convergência: ela será julgada pelos resultados das grades sucessivas. Se uma banda não for resolvida, isso será registrado como inconclusivo, não como ausência física ou matemática.

## Escopo

O estudo é exclusivamente do oscilador de Mathieu com modulação prescrita. Não deriva uma frequência de modulação do modelo Espaço Nano-Oscilante e não constitui evidência de ressonância cosmológica.
