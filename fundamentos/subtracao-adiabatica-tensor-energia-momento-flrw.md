# Subtração adiabática do tensor energia-momento: estrutura e limites

**Data:** 15/12/2026  
**Fundo de teste:** FLRW espacialmente plano, \(ds^2=a^2(\eta)(-d\eta^2+d\mathbf x^2)\).  
**Campo de referência:** escalar livre, minimamente acoplado, massa \(m\).  
**Escopo:** derivação da estrutura de subtração adiabática até quarta ordem e verificação da recorrência WKB. Ainda não é uma avaliação numérica de \(\langle T_{\mu\nu}\rangle_{\rm ren}\).

## 1. Separar o campo de referência da perturbação cosmológica

Para um campo escalar livre \(\varphi\) com ação
\[
S_\varphi=-\frac12\int d^4x\sqrt{-g}
\left[g^{\mu\nu}\nabla_\mu\varphi\nabla_\nu\varphi+m^2\varphi^2\right],
\]
a variável canônica \(v=a\varphi\) obedece
\[
v_k''+\left(k^2+m^2a^2-\frac{a''}{a}\right)v_k=0.
\]
Este é um campo de teste bem definido, com tensor energia-momento obtido por variação da ação.

**Cuidado de escopo:** a variável \(Q\) das perturbações escalares cosmológicas estudadas anteriormente tem uma massa efetiva que inclui termos gravitacionais e resulta de um sistema com vínculos. Não se deve atribuir a ela automaticamente o tensor energia-momento de um escalar livre minimamente acoplado. A análise desta etapa constrói primeiro a técnica de renormalização em um campo de referência inequívoco.

## 2. Expansão adiabática iterativa

Defina
\[
\omega_k^2=k^2+m^2a^2,\qquad
v_k^{\rm WKB}=\frac{1}{\sqrt{2W_k}}
\exp\left(-i\int^\eta W_k(\tilde\eta)d\tilde\eta\right).
\]
A frequência satisfaz
\[
W_k^2=\omega_k^2-\frac{a''}{a}
-\frac{W_k''}{2W_k}
+\frac34\left(\frac{W_k'}{W_k}\right)^2.
\]
Escrevendo \(W_k=\omega_k+W_k^{(2)}+W_k^{(4)}+\cdots\), obtemos:
\[
W_k^{(2)}=
-\frac{a''}{2a\omega_k}
-\frac{\omega_k''}{4\omega_k^2}
+\frac{3(\omega_k')^2}{8\omega_k^3},
\]
\[
\begin{aligned}
W_k^{(4)}={}&
-\frac{(W_k^{(2)})^2}{2\omega_k}
-\frac{(W_k^{(2)})''}{4\omega_k^2}
+\frac{\omega_k''W_k^{(2)}}{4\omega_k^3}\\
&+\frac{3\omega_k'(W_k^{(2)})'}{4\omega_k^3}
-\frac{3(\omega_k')^2W_k^{(2)}}{4\omega_k^4}.
\end{aligned}
\]
As ordens ímpares desaparecem para esse problema sem estrutura adicional dependente de derivadas ímpares.

## 3. Por que a subtração deve ser feita conjuntamente em densidade e pressão

Em FLRW, a expectativa homogênea e isotrópica assume forma de fluido perfeito. A conservação é
\[
\rho'+3\mathcal H(\rho+p)=0,\qquad \mathcal H=a'/a.
\]
A equação de movimento dos modos implica essa identidade para o tensor não regularizado. A expansão adiabática do tensor deve ser organizada ordem a ordem; subtrair termos compatíveis em \(\rho\) e \(p\) preserva a identidade de conservação.

Em quatro dimensões, as contribuições UV divergentes da densidade e pressão aparecem até quarta ordem adiabática. Assim, esquematicamente,
\[
\rho_{\rm ren}=\int_0^\infty dk\,
\left[\rho_k-\rho_k^{(0)}-\rho_k^{(2)}-\rho_k^{(4)}\right],
\]
\[
p_{\rm ren}=\int_0^\infty dk\,
\left[p_k-p_k^{(0)}-p_k^{(2)}-p_k^{(4)}\right],
\]
com as medidas espectrais e fatores angulares incluídos nas definições de \(\rho_k,p_k\). Essas expressões são um esquema, não fórmulas numéricas completas: a definição exata dos integrandos deve ser derivada do tensor obtido pela ação, incluindo a convenção de acoplamento e eventuais termos de fronteira.

A conservação renormalizada precisa ser verificada após regularização dos integrais e tratamento consistente dos limites UV/IR. Não basta testar a conservação dos modos antes da subtração.

## 4. Verificação computacional desta etapa

O verificador usa o fundo de teste suave \(a(\eta)=\eta^2\), \(\eta>0\), e \(m=1\). Com SymPy:
1. constrói \(\omega_k\), \(W_k^{(2)}\) e \(W_k^{(4)}\);
2. avalia o resíduo da equação de Riccati da frequência truncada em vários \(k\);
3. verifica a positividade de \(W_k\) na amostra;
4. verifica o Wronskiano \(i\) dos dados iniciais WKB.

A aprovação verifica a recorrência e a normalização dos modos WKB; não calcula o tensor renormalizado nem comprova a conservação de uma integral subtraída.

## 5. Ambiguidades finitas e interpretação física

A subtração adiabática remove os termos UV definidos pela expansão, mas a definição renormalizada do tensor admite ambiguidades locais correspondentes a termos geométricos na ação gravitacional renormalizada (constante cosmológica, termo de Einstein e termos quadráticos em curvatura). Uma comparação física exige declarar as condições de renormalização desses acoplamentos.

Também é necessário controlar o infravermelho. Uma expansão UV não deve ser aplicada cegamente a \(k\to0\): para certos campos e fundos, a subtração adiabática pode introduzir singularidades IR artificiais. O esquema deve ser adaptado ao estado e ao fundo, sem alterar a remoção UV.

## 6. Limites para a hipótese nano-oscilante

Nada nesta etapa demonstra que:
- o mecanismo nano-oscilante seja descrito pelo escalar de teste \(\varphi\);
- a variável cosmológica \(Q\) possa receber o mesmo tensor energia-momento;
- a contribuição renormalizada produza energia escura;
- a retroação semiclassica seja pequena ou estável.

A ponte necessária é derivar uma ação microscópica covariante para o mecanismo proposto, identificar os graus de liberdade e então obter seu tensor energia-momento por variação.

## 7. Referências

1. T. Sasaki, *Analytical Study on Cosmological Perturbations with Exact Solutions*, tese de doutorado, Hokkaido University (2020), Apêndice C, especialmente a expansão WKB e a conservação do tensor em FLRW. [Repositório institucional](https://doi.org/10.14943/doctoral.k13908).
2. “A massless scalar field in Robertson-Walker spacetimes: Adiabatic regularization and Green’s function”, *Chinese Physics C* 44 (2020), 095104. [DOI](https://doi.org/10.1088/1674-1137/44/9/095104).
3. S. Pla e E. Winstanley, “Equivalence of the adiabatic expansion and Hadamard renormalization for a charged scalar field”, *Physical Review D* 107, 025004 (2023). [DOI](https://doi.org/10.1103/PhysRevD.107.025004).

## 8. Próximo passo

Derivar sem ambiguidades os integrandos espectrais \(\rho_k\) e \(p_k\) a partir da ação do escalar minimamente acoplado, expandi-los até quarta ordem e testar numericamente a conservação após subtração em um fundo e estado explicitamente escolhidos. Em seguida, repetir a construção somente se uma ação efetiva para o setor nano-oscilante estiver especificada.
