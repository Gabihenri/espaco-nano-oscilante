# Diário — resultado da fronteira neutra amortecida por Fourier–Hill

**Data:** 16/12/2026  
**CI:** [49803956122](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49803956122) — aprovada.

## Resultado

As duas raízes locais de (\mu_q=0) foram localizadas para cinco amplitudes. A largura cresce de 1,89290308×10⁻⁵ para 4,04794301×10⁻⁵. Os máximos líquidos crescem de 3,51632448×10⁻⁹ para 1,60805485×10⁻⁸, enquanto a frequência do máximo se desloca levemente para baixo.

A convergência das fronteiras entre truncagens N=8,12,16 foi melhor que 4,038×10⁻¹³. A comparação direta com DOP853 deu resíduos de expoente inferiores a 3,834×10⁻¹⁶ nas fronteiras e discrepância máxima de 2,553×10⁻¹⁶ no máximo. O erro máximo do determinante foi 3,664×10⁻¹⁵.

## Interpretação

A região positiva local é delimitada por duas raízes neutras. Sua largura cresce nas cinco amplitudes testadas. Isso não é nascimento de uma segunda banda: a banda estreita estava presente em toda a faixa e era subamostrada pela grade global anterior.

## Próximo passo

Expandir para uma malha bidimensional ((ε,Ω)) e verificar a continuidade e unicidade da curva neutra em uma região mais ampla.

- [Modelo e resultados](../modelo/C1-fronteira-neutra-fourier-hill-gamma003.md)
- [Método Fourier–Hill](../modelo/C1-fourier-hill-expoente-gamma003.md)
- [Verificador](../verificadores/C1_fronteira_neutra_fourier_hill_gamma003.py)
