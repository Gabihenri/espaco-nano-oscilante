# Estados de Bogoliubov e dependência dos observáveis de dois pontos

**Data:** 15/12/2026  
**Modelo de referência:** campo escalar canônico com \(V(\chi)=\chi^2/2\), FLRW plano, \(M_{\rm Pl}=m=1\).  
**Escopo:** transformações entre estados gaussianos puros de modos já normalizados; não é uma seleção do estado físico do espaço nano-oscilante.

## 1. Transformação canônica

Se \(v_k\) é uma solução de referência com
\[
W[v_k,v_k^*]\equiv v_kv_k^{*'}-v_k^*v_k'=i,
\]
outra solução normalizada pode ser escrita
\[
\widetilde v_k=\alpha_kv_k+\beta_kv_k^*.
\]
A transformação preserva a relação canônica se
\[
|\alpha_k|^2-|\beta_k|^2=1.
\]
O momento transforma-se da mesma maneira:
\[
\widetilde\pi_k=\alpha_k\pi_k+\beta_k\pi_k^*.
\]
Substituindo na forma bilinear do Wronskiano,
\[
W[\widetilde v_k,\widetilde v_k^*]
=(|\alpha_k|^2-|\beta_k|^2)W[v_k,v_k^*]=i.
\]
Logo, a normalização canônica não seleciona um único par \((\alpha_k,\beta_k)\).

## 2. Observável de dois pontos

Para um estado gaussiano homogêneo e isotrópico, a contribuição modal ao espectro de \(v\) é proporcional a \(|v_k|^2\). Na variável \(Q=v/a\), em um mesmo fundo e instante, o fator \(a^{-2}\) cancela na razão entre estados:
\[
\frac{\widetilde{\mathcal P}_Q(k,\tau)}
{\mathcal P_Q(k,\tau)}
=\frac{|\alpha_kv_k+\beta_kv_k^*|^2}{|v_k|^2}.
\]
Expandindo,
\[
\frac{\widetilde{\mathcal P}_Q}{\mathcal P_Q}
=|\alpha_k|^2+|\beta_k|^2
+2\operatorname{Re}\left(\alpha_k\beta_k^*
\frac{v_k^2}{|v_k|^2}\right).
\]
A razão depende da fase relativa do modo e dos coeficientes de Bogoliubov. Portanto, estados distintos podem compartilhar a mesma normalização Wronskiana e ainda produzir amplitudes de dois pontos diferentes.

## 3. Experimento numérico finito

Usamos os seis pares \((\chi_0,k)\) que satisfizeram o corte adiabático inicial no estudo anterior, restringindo aqui a amostra a \(k=3,10\), mas mantendo apenas os pares que satisfazem o corte adiabático inicial. A solução de referência é inicializada por WKB de primeira ordem em \(t=0\), e evoluída até \(t=1\).

Testamos
\[
\beta_k=r e^{i\theta},\qquad
\alpha_k=\sqrt{1+r^2},
\]
com \(r\in\{0.1,0.5\}\) e \(\theta\in\{0,\pi/2,\pi\}\). Essa parametrização satisfaz exatamente \(|\alpha|^2-|\beta|^2=1\).

Para cada um dos seis pares admissíveis \((\chi_0,k)\), verificamos a identidade de Bogoliubov, o Wronskiano da solução de referência e o Wronskiano da solução transformada no início e no final da integração. São 36 transformações no total.

## 4. Dependência explícita já no instante inicial

A condição WKB usada aqui escolhe \(v_k(0)\) real e positivo. Portanto, no instante inicial,
\[
\frac{|\widetilde v_k(0)|^2}{|v_k(0)|^2}
=|\alpha+\beta|^2.
\]
Para as fases amostradas, os fatores são independentes de \(k\) e do fundo:

| \(r=|\beta|\) | \(\theta=0\) | \(\theta=\pi/2\) | \(\theta=\pi\) |
|---:|---:|---:|---:|
| 0,1 | 1,2210 | 1,0200 | 0,8190 |
| 0,5 | 2,6180 | 1,5000 | 0,3820 |

Os valores da tabela são arredondados a quatro casas. A fase \(\theta=\pi/2\) produz \(1+r^2\), não exatamente 1. O contraste entre fases mostra que preservar o Wronskiano não preserva o espectro de dois pontos.

O script também calcula a razão no instante final \(t=1\), que depende da fase acumulada do modo no fundo dinâmico. Nas 36 transformações validadas, essa razão variou de 0,575004 a 2,617575. Portanto, a dependência de estado persiste após a evolução, e não se reduz ao efeito da condição inicial.

## 5. Validação e limites

- A transformação preserva exatamente a identidade \(|\alpha|^2-|\beta|^2=1\) por construção; o código verifica numericamente a identidade e o Wronskiano.
- A evolução é integrada com DOP853, \(rtol=10^{-11}\), \(atol=10^{-13}\), passo máximo 0,002.
- O intervalo é finito, \(0\leq t\leq1\), e a amostra contém apenas os modos selecionados pelo critério adiabático inicial.
- \(\beta_k\) é escolhido como parâmetro de comparação entre estados; não é calculado como produção dinâmica de partículas.
- Não calculamos tensor energia-momento renormalizado, retroação, espectro primordial observado, nem limites cosmológicos sobre estados excitados.
- Não existe ainda uma ação microscópica que ligue estes modos ao mecanismo nano-oscilante.

**Conclusão limitada:** a normalização canônica é compatível com uma família de estados de Bogoliubov. Mesmo no mesmo fundo, as amplitudes de dois pontos dependem de \(\alpha_k,\beta_k\) e da fase do modo. Assim, qualquer alegação observacional exige uma prescrição física do estado inicial, não apenas a equação de movimento.

## 6. Reprodutibilidade

Script: [bogoliubov_estados_modos_escalar_flrw.py](../verificadores/bogoliubov_estados_modos_escalar_flrw.py). Dependências: NumPy e SciPy.
