# C1 — fronteira neutra amortecida por Fourier–Hill (γ = 0,03)

## Pergunta

Qual é a faixa local de frequências em que o expoente de Mathieu supera o amortecimento, para cinco amplitudes próximas à banda estreita? A fronteira é determinada pelo método espectral Fourier–Hill, não por contagem de pontos numa grade uniforme.

## Definição

Com
\[
\mu_q(\varepsilon,\Omega)=\frac{\Omega}{2}\sigma(\varepsilon,\Omega)-\gamma,
\]
as duas fronteiras locais satisfazem
\[
\mu_q(\varepsilon,\Omega_-)=0,
\qquad
\mu_q(\varepsilon,\Omega_+)=0.
\]
A largura local é (\Delta\Omega=\Omega_+-\Omega\). O expoente (\sigma) vem do setor antiperiódico (\nu=1-i\sigma) da matriz de Hill.

## Resultado homologado — CI 49803956122

A CI foi aprovada para cinco amplitudes e truncagens (N=8,12,16). As fronteiras foram confrontadas com integração temporal direta DOP853; os expoentes nos pontos neutros ficaram dentro de aproximadamente (4\times10^{-16}) de zero.

| ε | Ω inferior | Ω superior | largura ΔΩ | Ω do máximo | μ máximo |
|---:|---:|---:|---:|---:|---:|
| 0,7120757568125 | 0,638115389800762 | 0,638134318831556 | 1,89290308×10⁻⁵ | 0,638124854319423 | 3,51632448×10⁻⁹ |
| 0,7120757812250 | 0,638111829283049 | 0,638137874957289 | 2,60456742×10⁻⁵ | 0,638124852126638 | 6,65738016×10⁻⁹ |
| 0,7120758056375 | 0,638109050824913 | 0,638140649023197 | 3,15981983×10⁻⁵ | 0,638124849934032 | 9,79843591×10⁻⁹ |
| 0,7120758300500 | 0,638106692045993 | 0,638143003410094 | 3,63113641×10⁻⁵ | 0,638124847741174 | 1,29394920×10⁻⁸ |
| 0,7120758544625 | 0,638104605816857 | 0,638145085246926 | 4,04794301×10⁻⁵ | 0,638124845547842 | 1,60805485×10⁻⁸ |

## Convergência e controles

- espalhamento máximo das fronteiras entre (N=8,12,16): (4,038\times10^{-13});
- maior discrepância entre Fourier–Hill e DOP853 no máximo: (2,553\times10^{-16});
- maior expoente residual direto nas fronteiras: (3,834\times10^{-16});
- erro máximo do determinante de Liouville: (3,664\times10^{-15});
- largura cresce monotonicamente nas cinco amplitudes amostradas;
- frequência do máximo desloca-se levemente para baixo, de 0,6381248543 para 0,6381248455.

## Interpretação

A auditoria estabelece uma faixa local de instabilidade líquida do oscilador amortecido para cada uma das cinco amplitudes. O resultado resolve o que a contagem global de componentes não resolvia: as duas raízes de (\mu_q=0) delimitam uma única janela positiva local, cuja largura cresce nas amplitudes testadas.

Isso não deve ser confundido com o nascimento de uma segunda banda no intervalo de amplitudes. A banda positiva já estava presente; a grade global anterior a subamostrava. A largura crescente é uma tendência em cinco amostras, não uma lei universal.

## Próximo passo

Expandir o mapeamento local para uma malha bidimensional em ((\varepsilon,\Omega)), com uma região de controle ao redor da janela, para verificar se a curva neutra permanece única e suave no domínio maior. Manter o método espectral e a checagem temporal em pontos selecionados.

## Limites

Cinco amplitudes, um ramo antiperiódico e intervalos locais de busca. Não é um mapa global de estabilidade de Mathieu. O oscilador continua sendo um toy model com modulação prescrita, sem derivação a partir das equações geométricas do Espaço Nano-Oscilante.
