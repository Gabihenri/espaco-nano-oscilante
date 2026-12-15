# Ação escalar e potencial dos modos em FLRW — Etapa 185

**Data:** 15/12/2026  
**Projeto:** Espaço Nano-Oscilante  
**Escopo:** derivação de referência para um campo escalar de teste em FLRW; não é ainda uma ação do setor nano-oscilante.

## 1. Convenções explícitas

Adotamos assinatura métrica $(-,+,+,+)$, tempo conforme $\eta$, FLRW espacialmente plano
\[
 ds^2=a^2(\eta)(-d\eta^2+d\mathbf x^2),
\]
e convenção de curvatura para a qual
\[
 R=6\frac{a''}{a^3}.
\]
O fator de escala é positivo. Unidades naturais $c=\hbar=1$. Um primo indica $d/d\eta$.

A ação de um campo real livre, com acoplamento não mínimo, é
\[
 S=-\frac12\int d^4x\sqrt{-g}\left[
 g^{\mu\nu}\nabla_\mu\phi\nabla_\nu\phi
 +(m^2+\xi R)\phi^2\right].
\]
Com estas convenções, a equação covariante é
\[
 (\Box-m^2-\xi R)\phi=0.
\]
O valor conforme em quatro dimensões é $\xi=1/6$. Fontes com convenção oposta para $R$ ou sinal oposto na definição do operador podem exibir sinais diferentes; não se deve comparar $\xi$ sem comparar as convenções.

## 2. Redução canônica

Em coordenadas conformes, a ação é
\[
 S=\frac12\int d\eta d^3x\,a^2
 \left[\phi'^2-(\nabla\phi)^2-a^2(m^2+\xi R)\phi^2\right].
\]
Defina $\chi=a\phi$ e $\mathcal H=a'/a$. Então $a\phi'=\chi'-\mathcal H\chi$. Expandindo o termo cinético e integrando o termo cruzado por partes, o termo de volume contém $\mathcal H'+\mathcal H^2=a''/a$. Descartando apenas o termo de fronteira temporal (que deve ser tratado consistentemente na definição do momento canônico), obtemos
\[
 S_{\rm bulk}=\frac12\int d\eta d^3x\left[
 \chi'^2-(\nabla\chi)^2-
 \left(a^2m^2+\xi a^2R-\frac{a''}{a}\right)\chi^2
 \right].
\]
Como $a^2R=6a''/a$, o coeficiente de frequência é
\[
 \Omega_k^2(\eta)=k^2+a^2m^2+(6\xi-1)\frac{a''}{a},
 \qquad
 \chi_k''+\Omega_k^2\chi_k=0.
\]
Este é o potencial de modo derivado da ação, não um potencial externo arbitrário.

## 3. Casos de controle

- **Acoplamento mínimo** ($\xi=0$): $\Omega_k^2=k^2+a^2m^2-a''/a$.
- **Acoplamento conforme** ($\xi=1/6$): $\Omega_k^2=k^2+a^2m^2$. Se também $m=0$, o modo reescalado é exatamente uma onda plana para qualquer $a(\eta)$; é um controle negativo para produção por mistura de frequências.
- **Minkowski** ($a=1$): $\Omega_k^2=k^2+m^2$, constante para qualquer $\xi$. Não há espalhamento temporal neste fundo.
- **de Sitter plano exato** ($a=-1/(H\eta)$, $\eta<0$): $a''/a=2/\eta^2$. Para $m=0,\xi=0$, $\Omega_k^2=k^2-2/\eta^2$; para $m=0,\xi=1/6$, $\Omega_k^2=k^2$. O fundo de Sitter exato não possui uma região futura estática geral que defina automaticamente partículas de saída; amplificação de modos não deve ser confundida com um número de partículas in/out sem especificar estado e observador.

## 4. Quando existe um pulso localizado?

A equação tem a forma de oscilador com frequência variável. Para interpretar um coeficiente de Bogoliubov in/out, é necessário declarar estados assintóticos nos quais a frequência se aproxime de constantes positivas. Se $a(\eta)\to a_\pm$ e $a''/a\to0$ em cada extremo, então
\[
 \omega_\pm^2=k^2+a_\pm^2m^2.
\]
Se $a_+\ne a_-$, as frequências assintóticas diferem: trata-se de uma transição cosmológica, não necessariamente de um pulso sobre o mesmo baseline. Se $a_+=a_-$ e as derivadas decaem suficientemente rápido, pode-se definir uma perturbação localizada em torno do fundo assintótico comum. Para massa nula, o termo de massa não gera baseline.

Portanto, a ação padrão fornece uma classe de potenciais determinados por $a(\eta),m,\xi$. Ela não seleciona por si só um pulso gaussiano, sech ou lorentziano. Essa seleção exigiria uma solução física para $a(\eta)$, ou graus de liberdade adicionais e sua ação efetiva.

## 5. O que esta derivação não estabelece

1. Não identifica o campo escalar com um grau de liberdade físico do Espaço Nano-Oscilante.
2. Não deriva o fator de escala nem uma perturbação localizada de $a(\eta)$.
3. Não fornece massa de referência, escala temporal ou comprimento físico em nanômetros.
4. Não calcula backreaction nem demonstra uma assinatura experimental.
5. Não prova novidade: a redução de modos em FLRW, o acoplamento conforme e a criação cosmológica de partículas são resultados estabelecidos na literatura.

## 6. Referências e auditoria inicial

- L. Parker, “Quantized Fields and Particle Creation in Expanding Universes. I”, *Physical Review* **183**, 1057 (1969), DOI: [10.1103/PhysRev.183.1057](https://doi.org/10.1103/PhysRev.183.1057). Trabalho fundador sobre quantização e criação em fundos cosmológicos.
- N. D. Birrell e P. C. W. Davies, *Quantum Fields in Curved Space* (Cambridge University Press, 1982), especialmente capítulos 3 e 5; [capítulo 5](https://doi.org/10.1017/CBO9780511622632.007) trata exemplos cosmológicos e criação de partículas.
- L. Parker e D. Toms, *Quantum Field Theory in Curved Spacetime: Quantized Fields and Gravity* (Cambridge University Press, 2009), capítulos 2–3.
- “Quantum field corrections to the equation of state of freely streaming matter in the FLRW space-time”, *Classical and Quantum Gravity* (2024), DOI: [10.1088/1361-6382/ace495](https://doi.org/10.1088/1361-6382/ace495), apresenta ação escalar, equação de Klein–Gordon e acoplamentos mínimo/conforme.

Esta é uma auditoria inicial das referências de base, não uma revisão exaustiva de toda a literatura.

## 7. Conclusão

**Demonstrado analiticamente:** a ação escalar livre não minimamente acoplada em FLRW conduz ao potencial de modo $a^2m^2+(6\xi-1)a''/a$ sob as convenções declaradas.

**Resultado conhecido usado como controle:** o campo sem massa com acoplamento conforme não sofre mistura de frequências no modo reescalado em FLRW conformalmente plano.

**Em aberto para o projeto:** qual ação, campo e solução de fundo poderiam selecionar um perfil temporal localizado relevante ao Espaço Nano-Oscilante. Até resolver isso, os perfis da Etapa 184 permanecem ansätze de teste.
