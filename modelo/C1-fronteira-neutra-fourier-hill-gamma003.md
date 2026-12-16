# C1 — fronteira neutra amortecida por Fourier–Hill (γ = 0,03)

## Pergunta

Qual é a faixa local de frequências em que o expoente de Mathieu supera o amortecimento, para cinco amplitudes próximas à banda estreita? A fronteira é determinada pelo método espectral Fourier–Hill, não por contagem de pontos numa grade uniforme.

## Definição

Com (\mu_q(\varepsilon,\Omega)=\Omega\sigma(\varepsilon,\Omega)/2-\gamma), as duas fronteiras locais satisfazem
\[
\mu_q(\varepsilon,\Omega_-)=0,
\qquad
\mu_q(\varepsilon,\Omega_+)=0.
\]
A largura local é (\Delta\Omega=\Omega_+-\Omega_-). O expoente (\sigma) vem do setor antiperiódico (\nu=1-i\sigma) da matriz de Hill.

## Protocolo

- (\gamma=0,03);
- cinco amplitudes entre 0,7120757568125 e 0,7120758544625;
- truncagens (N=8,12,16);
- raízes em intervalos locais (\Omega_-\in[0,63808;0,63812485]) e (\Omega_+\in[0,63812485;0,63817]);
- máximo interno do expoente por otimização limitada;
- comparação direta com DOP853 nas duas fronteiras e no máximo;
- controle do determinante de Liouville.

## Estado

Verificador e workflow criados; CI pendente. Os intervalos de busca são locais e definidos para a família de parâmetros testada.

## Limites

Cinco amplitudes não determinam uma lei universal nem o diagrama completo de Mathieu. A fronteira neutra é uma propriedade do toy model amortecido com modulação prescrita, não uma demonstração de instabilidade física do Espaço Nano-Oscilante.
