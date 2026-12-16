# Etapa 263 — auditoria de consistência do fundo escalar

**Data:** 16/12/2026  
**Escopo:** reconciliação entre o fundo FLRW usado na evolução temporal (Etapas 254–258), o potencial reconstruído e o valor de referência imposto na Etapa 260.

## Derivação

O modelo temporal define
\[
H(t)=\frac3{10}-\frac15\tanh t,\qquad
\dot\phi(t)=\sqrt{\frac25}\,\operatorname{sech}t,
\]
\[
V(t)=3H(t)^2-\frac15\operatorname{sech}^2t.
\]
A regra da cadeia exige
\[
V_\phi=\frac{\dot V}{\dot\phi}.
\]
Derivando exatamente e avaliando em \(t=0\):
\[
H(0)=\frac3{10},\quad \dot\phi(0)=\sqrt{\frac25},\quad
V(0)=\frac7{100},
\]
mas
\[
V_\phi(0)=-\frac9{10}\sqrt{\frac25}\ne0.
\]
A derivada seguinte também diverge do valor imposto na Etapa 260:
\[
V_{\phi\phi\phi}(0)=\frac9{10\sqrt{2/5}}\ne0.
\]

A mesma expressão satisfaz a equação de Klein–Gordon
\[
\ddot\phi+3H\dot\phi+V_\phi=0.
\]
Se for imposto \(V_\phi(0)=0\), o resíduo da equação em \(t=0\) torna-se
\[
\frac9{10}\sqrt{\frac25}\ne0.
\]

## Diagnóstico

A Etapa 260 fixou manualmente \(V_\phi(0)=0\), enquanto o fundo autoconsistente codificado em background_at nas Etapas 256–258 calcula \(V_\phi=\dot V/\dot\phi\). Esses dados não são compatíveis.

Portanto, o certificado algébrico da Hessiana da Etapa 260 **não pode ser transferido ao fundo temporal autoconsistente** sem refazer a substituição dos dados de fundo, os coeficientes, as majorantes e a cota espectral. O resultado algébrico daquela etapa continua sendo uma identidade para a matriz construída com os parâmetros que foram impostos, mas sua interpretação como certificado do fundo dinâmico fica suspensa.

## Resultado verificável e limites

O verificador SymPy desta etapa testa identidades exatas, sem aritmética de ponto flutuante. Ele não resolve qual fundo físico deve ser adotado; confirma que, para as funções acima e para a equação canônica do escalar, o valor correto é o derivado pela regra da cadeia.

A Etapa 262 permanece não homologada até que seu teste de referência seja corrigido em conformidade com esta auditoria. Nenhuma positividade intervalar da Hessiana é afirmada.

## Próxima decisão técnica

Recalcular a Hessiana da Etapa 260 com o fundo autoconsistente e \(V_\phi(0)=-\frac9{10}\sqrt{2/5}\), verificando novamente a estrutura afim, os coeficientes e a cota de Frobenius antes de retomar a certificação intervalar.
