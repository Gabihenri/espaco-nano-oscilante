# Etapa 183 — Comparação de Born com a solução numérica exata

**Data:** 15/12/2026  
**Projeto:** Espaço Nano-Oscilante  
**Escopo:** espalhamento temporal de um modo escalar de teste; não é ainda um modelo microscópico do setor nano-oscilante.

## 1. Pergunta

A expressão gaussiana obtida na Etapa 182, \(\beta_q^{\rm Born}=b e^{-q^2}\), continua precisa quando a equação de modos é integrada sem truncar a interação na primeira ordem?

## 2. Problema adimensional

Com \(x=k_c\eta\), \(q=k/k_c\), \(s=k_c\sigma=1/\sqrt2\) e \(\sigma=1/(\sqrt2 k_c)\), a equação fica
\[
\frac{d^2v_q}{dx^2}+[q^2+\widetilde U(x)]v_q=0,
\qquad
\widetilde U(x)=\frac{b}{\sqrt{2\pi}s^3}x
\exp\!\left(-\frac{x^2}{2s^2}\right).
\]
As variáveis \(x,q,\widetilde U\) são adimensionais.

## 3. Condições in/out e extração

Como o pulso tende rapidamente a zero, a integração é feita em \(x_i=-10s\) até \(x_f=10s\). No extremo inicial impõe-se
\[
v(x_i)=\frac{e^{-iqx_i}}{\sqrt{2q}},\qquad
v'(x_i)=-iqv(x_i).
\]
No extremo final escreve-se
\[
v=\alpha_q\frac{e^{-iqx}}{\sqrt{2q}}+
\beta_q\frac{e^{+iqx}}{\sqrt{2q}},
\]
e extrai-se
\[
\alpha_q=\frac{\sqrt{2q}}2
\left(v+\frac{i}{q}v'\right)e^{iqx_f},\qquad
\beta_q=\frac{\sqrt{2q}}2
\left(v-\frac{i}{q}v'\right)e^{-iqx_f}.
\]
A conservação canônica exige \(|\alpha_q|^2-|\beta_q|^2=1\).

## 4. Resultado numérico

Integração com SciPy solve_ivp, método DOP853, tolerâncias relativas \(2\times10^{-11}\) e absolutas \(2\times10^{-13}\). A faixa principal é \(0.25\le q\le2\), evitando interpretar erros relativos em caudas UV onde \(\beta\) se torna extremamente pequeno.

| amplitude \\(b\\) | maior erro relativo complexo de \\(\\beta_q\\), \\(0.25\\le q\\le2\\) |
|---:|---:|
| 0,01 | 0,83% |
| 0,05 | 4,12% |
| 0,10 | 8,21% |
| 0,20 | 16,25% |

A diferença de módulo isolada é muito menor: os máximos em \\(0.25\\le q\\le2\\) são 0,0032%, 0,080%, 0,320% e 1,26%, respectivamente. Portanto, a discrepância complexa é dominada pela fase induzida pelo espalhamento. Para \\(b=0.01\\), os erros relativos complexos nos cinco valores \\(q=(0.25,0.5,1,1.5,2)\\) são aproximadamente 0,82%, 0,45%, 0,33%, 0,41% e 0,74%. Para \\(b=0.05\\), são aproximadamente 4,11%, 2,26%, 1,64%, 2,05% e 3,68%.

O resíduo \(\big||\alpha|^2-|\beta|^2-1\big|\) permaneceu abaixo de \(2\times10^{-8}\) nos testes automatizados. A ampliação do intervalo de integração de \(8s\) para \(12s\) alterou \(\beta\) em menos de \(2\times10^{-9}\) no caso de controle \((q,b)=(0.25,0.05)\).

## 5. Interpretação

**Demonstrado numericamente para este pulso e esta faixa:** a aproximação de Born reproduz o coeficiente complexo de Bogoliubov, incluindo sua fase com erro inferior a 1% para \(b=0.01\), e inferior a 5% para \(b=0.05\), na faixa \(0.25\le q\le2\). A identidade canônica é preservada pela integração dentro da tolerância dos testes.

**Aproximação:** a discrepância absoluta entre a solução numérica e Born apresenta comportamento compatível com termo omitido de ordem \(b^2\) no regime fraco. A validade não é uniforme em \(q\): na cauda UV, o valor de \(\beta\) é muito pequeno e o erro relativo deixa de ser uma métrica estável.

**Não demonstrado:** que o pulso \(\widetilde U\) exista no Espaço Nano-Oscilante, que derive de uma ação covariante, ou que o campo escalar de teste represente os graus de liberdade físicos da hipótese. Não se infere escala nanométrica nem se inicia cálculo de backreaction.

## 6. Próximo problema

A etapa seguinte deve estudar a dependência da fase de \(\beta_q\), a sensibilidade à forma temporal do pulso e se a gaussiana do módulo é robusta ou específica da escolha ímpar-gaussiana. A conexão com o modelo físico permanece bloqueada até haver ação e escala de referência justificadas.

## 7. Reprodutibilidade

Verificador: [verificadores/born_vs_exato_etapa183.py](../verificadores/born_vs_exato_etapa183.py).  
Workflow: .github/workflows/born-vs-exato-etapa183.yml.
