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

## Diagnóstico e resolução

A Etapa 260 havia fixado manualmente \(V_\phi(0)=0\) e \(V_{\phi\phi\phi}(0)=0\), embora o fundo temporal autoconsistente determine valores não nulos. A inconsistência foi corrigida na reconstrução algébrica da Hessiana: o verificador da Etapa 260 agora usa os valores derivados pela regra da cadeia.

A CI de revalidação 49695696149 passou com seis testes. Os coeficientes exatos das quatro amplitudes, as majorantes racionais, \(C=30039/500000\), \(r=250000/30039\) e a cota inferior \(1/2\) permaneceram idênticos. Assim, o certificado em \(t=0\) foi revalidado para o fundo autoconsistente e para a truncagem especificada.

## Resultado verificável e limites

O verificador SymPy desta etapa testa identidades exatas, sem aritmética de ponto flutuante. Ele não resolve qual fundo físico deve ser adotado; confirma que, para as funções acima e para a equação canônica do escalar, o valor correto é o derivado pela regra da cadeia.

A Etapa 262 também foi corrigida: a expressão temporal de (V_{\phi\phi\phi}) foi ajustada e as referências não nulas no instante zero foram implementadas. A CI 49695775333 passou com seis testes. Ela homologa somente os enclosures intervalares do fundo homogêneo em ([-3,3]); nenhuma positividade intervalar da Hessiana é afirmada.

## Próxima decisão técnica

Acoplar as enclosures intervalares do fundo à expressão matricial da Hessiana, sem conversões prematuras para ponto flutuante. Validar inclusão entrada a entrada e somente depois construir cotas espectrais com subdivisão temporal e do cubo de amplitudes.
