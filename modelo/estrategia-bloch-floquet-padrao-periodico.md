# Estratégia Bloch–Floquet para perturbações de um padrão periódico

## 1. Por que Fourier simples não basta

Em um fundo FLRW homogêneo, os coeficientes das equações lineares são independentes da posição e os modos de Fourier desacoplam. Em um fundo periódico, os coeficientes dependem de \(\mathbf x\); multiplicar uma perturbação por esses coeficientes mistura seus números de onda.

## 2. Expansão em setores de quase-momento

Para um padrão com período espacial \(L\) em cada eixo, os vetores recíprocos são combinações de \(2\pi/L\). Decompomos as perturbações em setores:
\[
\delta Y_{\mathbf q}(\mathbf x,t)
=e^{i\mathbf q\cdot\mathbf x}
\sum_{\mathbf n\in\mathbb Z^3}
Y_{\mathbf n}(t)e^{i(2\pi/L)\mathbf n\cdot\mathbf x}.
\]
Aqui \(Y\) representa conjuntamente campos e variáveis métricas, depois da escolha de gauge e imposição dos vínculos.

Cada quase-momento \(\mathbf q\) forma um sistema acoplado infinito de amplitudes \(Y_{\mathbf n}\). Uma truncagem numérica só é aceitável depois de demonstrar convergência com o número de harmônicos retidos.

## 3. Dependência temporal

Se o background também é periódico no tempo, o sistema linear tem coeficientes periódicos temporais. A análise de Floquet procura soluções da forma
\[
Y(t)=e^{\mu t}P(t),\qquad P(t+T)=P(t),
\]
onde \(\mu\) é um expoente de Floquet. Parte real positiva de algum expoente físico indica crescimento exponencial na aproximação linear.

Se a expansão cosmológica muda lentamente os parâmetros, o sistema não é exatamente periódico no tempo. Pode-se usar Floquet local/adiabático somente quando a variação de \(a(t)\) durante um período é pequena e o regime de validade é explicitado.

## 4. Vínculos e gauge

Antes da análise espectral:
- escolher gauge ou variáveis invariantes;
- resolver vínculos Hamiltoniano e de momento;
- remover modos puramente coordenados;
- testar propagação dos vínculos;
- verificar convergência da truncagem harmônica.

## 5. Limitação decisiva

Bloch–Floquet é uma ferramenta matemática para coeficientes periódicos. Sua aplicação não prova que o padrão periódico seja uma solução das equações de fundo. O background autoconsistente vem primeiro.
