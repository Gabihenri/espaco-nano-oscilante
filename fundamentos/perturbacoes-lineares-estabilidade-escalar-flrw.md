# Perturbações lineares e estabilidade do campo escalar canônico em FLRW

**Data:** 15/12/2026  
**Natureza:** análise linear padrão de um único campo escalar canônico minimamente acoplado. Não constitui ainda um modelo microscópico nano-oscilante.  
**Convenções:** assinatura \((-+++ )\), \(c=1\), \(M_{\rm Pl}^{-2}=8\pi G_N\), tempo conforme \(d\tau=dt/a\).

## 1. Perturbação escalar gauge-invariante

Para um fundo FLRW espacialmente plano com campo homogêneo \(\chi(t)\), a perturbação escalar física pode ser representada pela variável de Mukhanov–Sasaki
\[
v=z\,\mathcal R,\qquad
z=a\frac{\dot\chi}{H},
\]
onde \(\mathcal R\) é a perturbação de curvatura comóvel. A ação quadrática reduzida, após resolver as restrições escalares lapse/shift, é
\[
S^{(2)}=\frac12\int d\tau\,d^3x
\left[
(v')^2-(\nabla v)^2+\frac{z''}{z}v^2
\right].
\]
A equação de modo para número de onda comóvel \(k\) é
\[
\boxed{v_k''+\left(k^2-\frac{z''}{z}\right)v_k=0.}
\]
O termo \(z''/z\) é um potencial efetivo dependente do fundo. Ele não altera o sinal do termo de gradiente \(k^2\).

A variável \(\mathcal R\) e a expressão \(z\) exigem cuidado quando \(\dot\chi=0\): a escolha de fatia comóvel torna-se degenerada nesse instante. Para atravessar pontos de retorno do campo, deve-se usar uma variável regular, como a perturbação de campo em gauge espacialmente plano \(Q\), ou uma formulação gauge-invariante equivalente.

## 2. Forma em termos de Q

Definindo \(v=aQ\), a equação pode ser escrita, em regiões onde a transformação é regular, como
\[
Q_k''+2\mathcal H Q_k'
+\left(k^2+a^2M_Q^2\right)Q_k=0,
\qquad \mathcal H=\frac{a'}a,
\]
com
\[
M_Q^2=V_{,\chi\chi}
-\frac{1}{M_{\rm Pl}^2a^3}
\frac{d}{dt}\left(\frac{a^3\dot\chi^2}{H}\right).
\]
Para o potencial quadrático, \(V_{,\chi\chi}=m^2\). O termo gravitacional adicional depende da solução de fundo; portanto, não se deve concluir estabilidade completa apenas de \(m^2>0\).

## 3. O que estabilidade significa aqui

- **Ghost:** o coeficiente de \((v')^2\) na ação reduzida é positivo para o campo canônico. Não aparece um grau de liberdade escalar com energia cinética de sinal errado neste modelo de um campo.
- **Instabilidade de gradiente:** o termo espacial tem sinal padrão, equivalente a velocidade de som \(c_s^2=1\). Não há instabilidade de gradiente de alta frequência no modelo canônico.
- **Instabilidade tachyônica/transiente:** o potencial efetivo \(-z''/z\), ou equivalentemente \(M_Q^2\), pode afetar modos de grande comprimento de onda. Seu sinal e duração dependem do fundo e das condições iniciais. Isso exige integração explícita; não é decidido apenas pelo potencial \(V=\tfrac12m^2\chi^2\).
- **Modos tensorais:** para cada polarização tensorial canonicamente normalizada \(u\), a equação é
  \[
  u_k''+\left(k^2-\frac{a''}{a}\right)u_k=0.
  \]
  O campo escalar canônico não muda a velocidade de propagação tensorial, que permanece igual a 1 na relatividade geral.

## 4. Limite de alta frequência e relação com a hipótese nano

Para \(k^2\gg |z''/z|\), os modos escalares obedecem aproximadamente
\[
v_k''+k^2v_k\simeq0,
\]
com frequência conforme \(\omega_\tau\simeq k\) e frequência física \(\omega_{\rm phys}\simeq k/a\). O termo de massa do campo aparece na evolução do fundo e em \(M_Q^2\), não como uma alteração arbitrária da velocidade de propagação.

Isso fornece um teste de consistência para qualquer proposta nano-oscilante: ela precisa especificar quais graus de liberdade oscilam, como entram na ação quadrática, qual é a velocidade de propagação e se surgem modos adicionais. Uma escala microscópica postulada não pode ser inserida simplesmente substituindo \(k\) ou \(m\) sem derivação.

## 5. Escopo e tarefas pendentes

**Derivado no modelo canônico:** ação quadrática de Mukhanov–Sasaki e equação linear de modos, sob as hipóteses de um único campo canônico e fundo FLRW regular.  
**Estabilidade de alta frequência:** sinal cinético e gradiente são saudáveis; \(c_s^2=1\).  
**Não demonstrado:** estabilidade global para qualquer solução de fundo, ausência de crescimento transitório em todos os modos, compatibilidade com observações ou geração de oscilações espaciais nano.  
**Próximo teste:** escolher condições iniciais de fundo, integrar Friedmann/Klein–Gordon e então calcular numericamente \(z''/z\), \(M_Q^2\) e espectros de modos, tratando separadamente pontos em que \(\dot\chi=0\).

Referências clássicas para a formulação de perturbações cosmológicas: Mukhanov, Feldman & Brandenberger, *Theory of cosmological perturbations*, Physics Reports 215 (1992); Mukhanov, *Physical Foundations of Cosmology* (2005).

Este estudo não valida a integração DAG da Etapa 178 nem destrava a Etapa 179.
