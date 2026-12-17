# Diário — calibração condicional de (k_c) e escala de 1 nm

**Data:** 17/12/2026  
**Etapa:** 182  
**Frente:** normalização dimensional e escala física.

## Pergunta

Que massa de referência seria necessária para que o corte adimensional atual correspondesse a 1 nm, e qual definição de comprimento estaria sendo usada?

## Derivação

Da auditoria da Etapa 181, (k_{c,SI}=\bar k_c m_{ref}c/\hbar). Portanto,

\[
\lambda_{c,phys}=\frac{2\pi a\hbar}{\bar k_c m_{ref}c}
=\frac{2\pi a}{\bar k_c}\ell_{C,ref}.
\]

Com (\hbar c=197.326980459\,\mathrm{eV\,nm}), para (a_0=1):

- impor (1/k_c=1\,\mathrm{nm}) requer (m_{ref}c^2=197.326980459/\bar k_c\,\mathrm{eV});
- impor (2\pi/k_c=1\,\mathrm{nm}) requer (m_{ref}c^2=1239.841984/\bar k_c\,\mathrm{eV}).

Para (\\bar{k}_c=1), as escalas são aproximadamente 197,327 eV e 1,23984 keV, respectivamente. A diferença é exatamente o fator (2\pi) da convenção de comprimento.

## Interpretação e limites

A conversão evidencia uma ambiguidade dimensional que precisa ser decidida antes de chamar (k_c) de escala nanométrica. Não há base para escolher (m_{ref}) com o objetivo de obter 1 nm. O parâmetro (k_c) pertence ao filtro espectral do benchmark; o filtro não é um modo monocromático e o campo Hadamard continua sendo um escalar livre de teste, não o setor físico nano-oscilante.

## Classificação

**Demonstrado:** relações dimensionais e fator (2\pi).  
**Condicional:** valores de massa-energia associados a cada definição de 1 nm.  
**Em aberto:** origem física de (k_c), massa de referência e acoplamento à geometria.  
**Não demonstrado:** escala métrica nanométrica real, limites experimentais ou backreaction.

## Próximo passo

Auditar a cadeia que define o filtro (f_k) e determinar se existe alguma equação de movimento ou princípio variacional capaz de produzir (k_c) sem ajuste ad hoc. Manter separado esse problema do recálculo numérico dos coeficientes da dobra C1.


## Nota operacional — recálculo C1 em precisão arbitrária

A execução `49996143008` do workflow `C1 — recálculo de coeficientes da dobra em precisão arbitrária` terminou com conclusão `failure` no job `154111154775`. O endpoint de logs retornou indisponibilidade do arquivo e não há artefato listado; portanto, não foi possível identificar a exceção ou distinguir falha numérica de interrupção/cancelamento. **Não** se declara erro matemático nem resultado homologado. A rotina e a execução precisam ser diagnosticadas com log persistente antes de usar os coeficientes C–I como resultado de alta precisão. Esta pendência é independente da derivação dimensional da Etapa 182.
