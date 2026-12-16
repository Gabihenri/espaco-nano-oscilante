# C1 — mapa local bidimensional de estabilidade por Fourier–Hill

## Objetivo

Verificar, em uma malha bidimensional finita ((\varepsilon,\Omega)), se a região de crescimento líquido positivo é uma única componente local por linha de amplitude e se a fronteira neutra evolui de modo ordenado na faixa estudada.

## Domínio e método

- (\gamma=0,03);
- 9 amplitudes uniformes entre 0,7120757568125 e 0,7120758544625;
- 37 frequências uniformes entre 0,63808 e 0,63817;
- truncagem Fourier–Hill (N=12), setor antiperiódico (\nu=1-i\sigma);
- (\mu_q=\Omega\sigma/2-\gamma);
- refinamento das duas raízes de (\mu_q=0) por Brent;
- comparação com DOP853 em fronteiras e centros para três amplitudes representativas.

## Critérios

Cada linha de amplitude deve conter exatamente uma componente amostrada com (\mu_q>10^{-11}), sem positividade nos extremos da janela. O expoente deve crescer estritamente com amplitude em cada frequência amostrada. A largura delimitada pelas raízes refinadas deve crescer com amplitude. Pontos de controle devem concordar com DOP853.

## Estado

Verificador e workflow adicionados; CI pendente. O resultado, quando aprovado, será um mapa local e amostrado, não uma classificação global.

## Limites

A grade contém 333 pontos, uma única família de ramo antiperiódico e uma janela restrita. A ausência de outras componentes vale somente no domínio e resolução testados. Não há derivação da modulação a partir das equações físicas do Espaço Nano-Oscilante.
