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

## Resultado homologado — CI 49804302034

A malha de 333 pontos foi aprovada. Cada uma das nove linhas de amplitude apresentou exatamente uma componente positiva amostrada, sempre interior à janela. Em cada frequência amostrada, (\mu_q) cresceu estritamente com (\varepsilon). A largura da janela neutra também cresceu estritamente nas nove amplitudes.

| ε | Ω inferior | Ω superior | largura ΔΩ |
|---:|---:|---:|---:|
| 0,7120757568125 | 0,638115389800762 | 0,638134318831556 | 1,89290308×10⁻⁵ |
| 0,7120757690188 | 0,638113469648452 | 0,638136236788322 | 2,27671399×10⁻⁵ |
| 0,7120757812250 | 0,638111829283049 | 0,638137874957289 | 2,60456742×10⁻⁵ |
| 0,7120757934313 | 0,638110373352794 | 0,638139328691378 | 2,89553386×10⁻⁵ |
| 0,7120758056375 | 0,638109050824980 | 0,638140649023265 | 3,15981983×10⁻⁵ |
| 0,7120758178437 | 0,638107830595793 | 0,638141867056260 | 3,40364605×10⁻⁵ |
| 0,7120758300500 | 0,638106692045993 | 0,638143003410094 | 3,63113641×10⁻⁵ |
| 0,7120758422562 | 0,638105620672795 | 0,638144072587047 | 3,84519143×10⁻⁵ |
| 0,7120758544625 | 0,638104605816857 | 0,638145085246926 | 4,04794301×10⁻⁵ |

O número de pontos positivos na grade por linha foi 7, 9, 11, 11, 13, 13, 15, 15 e 17, respectivamente. O incremento mínimo do expoente ao aumentar a amplitude em uma linha foi (1,567\times10^{-9}).

## Controles independentes

Em três amplitudes representativas, as fronteiras e os centros foram comparados com integração DOP853:
- discrepância máxima do expoente: (5,927\times10^{-16});
- erro máximo do determinante de Liouville: (2,776\times10^{-15}).

## Interpretação

No retângulo amostrado, a região (\mu_q>0) forma uma única janela contínua por linha de amplitude. A janela se alarga com (\varepsilon), e as duas curvas neutras deslocam-se para frequências menores à esquerda e maiores à direita. O resultado confirma e amplia a auditoria de cinco amplitudes.

A unicidade refere-se à grade local, ao ramo antiperiódico e à resolução testada. Não exclui outras regiões de instabilidade fora do retângulo ou em outros ramos. A tendência observada não deve ser extrapolada como lei universal.

## Próximo passo

Ampliar progressivamente o domínio em frequência e amplitude, mantendo a mesma auditoria de ramos, para procurar limites da janela e possíveis componentes adicionais. Antes de qualquer extrapolação, verificar se a família permanece no mesmo setor antiperiódico e se o método continua convergente.

## Limites

A grade contém 333 pontos, uma única família de ramo antiperiódico e uma janela restrita. A ausência de outras componentes vale somente no domínio e resolução testados. Não há derivação da modulação a partir das equações físicas do Espaço Nano-Oscilante.
