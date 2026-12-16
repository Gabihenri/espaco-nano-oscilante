# C1 — interpolação subgrade do máximo espectral para γ = 0,03

## Resultado anterior

A CI 49780860524 foi aprovada, mas a curvatura do ajuste em amplitude não convergiu: -0,2702667 na resolução 6401/2048 e +0,5747500 e +0,5729793 nas resoluções 12801/2048 e 12801/4096. A inclinação permaneceu próxima de 0,1287. As segundas diferenças das grades finas oscilaram fortemente. A curvatura segue **não homologada**.

## Hipótese numérica a testar

O máximo do expoente de Floquet é selecionado numa grade discreta de frequência. À medida que a amplitude muda, o índice da frequência vencedora pode saltar entre pontos vizinhos, produzindo rugosidade artificial na função máximo(amplitude). Testaremos uma correção local subgrade por interpolação parabólica de três pontos em torno do máximo amostrado.

Para pontos adjacentes (x_-,y_-), (x_0,y_0), (x_+,y_+), a estimativa do deslocamento relativo é
\[
\delta=\frac{1}{2}\frac{y_- - y_+}{y_- -2y_0+y_+},
\]
e o vértice interpolado é aceito somente se a parábola for côncava e |δ|≤1. Casos no limite da janela ou sem concavidade usam o máximo bruto e são contabilizados.

## Protocolo

- γ=0,03, ordem 3, 13 amplitudes centradas em ε=0,7120788574;
- janela espectral semi-largura 0,16;
- resoluções 6401/2048, 12801/2048 e 12801/4096;
- registrar fração de interpolações aceitas, inclinação, curvatura, resíduos, segundas diferenças, frequência do pico e erro do determinante;
- tolerância do determinante: 5×10⁻¹⁰.

## Critérios

A interpolação é apenas uma estimativa local, não certifica o máximo contínuo. A curvatura só poderá ser promovida se sinal e magnitude forem estáveis entre refinamentos e as segundas diferenças não mostrarem saltos. Se persistir instabilidade, investigar múltiplos máximos concorrentes, largura da janela e método de otimização contínua.

## Limites físicos

O teste permanece no oscilador de Mathieu amortecido com coeficientes prescritos. Não deriva a modulação das equações do Espaço Nano-Oscilante e não demonstra ressonância física nem compatibilidade cosmológica.
