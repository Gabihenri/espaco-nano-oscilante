# Diário — resultado do mapa local bidimensional Fourier–Hill C1

**Data:** 16/12/2026  
**CI:** [49804302034](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49804302034) — aprovada.

## Resultado

A malha de 9 amplitudes × 37 frequências apresentou uma única componente positiva amostrada em cada linha. O número de pontos positivos foi 7, 9, 11, 11, 13, 13, 15, 15 e 17. O expoente cresceu estritamente com amplitude em cada frequência amostrada; o incremento mínimo entre linhas foi 1,567×10⁻⁹.

A largura da janela neutra aumentou de 1,89290308×10⁻⁵ para 4,04794301×10⁻⁵ ao longo das nove amplitudes. As fronteiras foram refinadas por Brent. A comparação com DOP853 em três amplitudes teve discrepância máxima de 5,927×10⁻¹⁶ e erro máximo do determinante 2,776×10⁻¹⁵.

## Interpretação

No retângulo amostrado, há uma única janela local de crescimento líquido positivo por linha de amplitude. A largura aumenta com ε. Isso não é uma afirmação global sobre o diagrama de Mathieu, nem exclui outras janelas fora do domínio estudado.

## Próximo passo

Expandir gradualmente o domínio ((ε,Ω)), monitorando mudanças de ramo e convergência das fronteiras.

- [Modelo e resultados](../modelo/C1-mapa-2d-fourier-hill-gamma003.md)
- [Fronteiras neutras](../modelo/C1-fronteira-neutra-fourier-hill-gamma003.md)
- [Verificador](../verificadores/C1_mapa_2d_fourier_hill_gamma003.py)
