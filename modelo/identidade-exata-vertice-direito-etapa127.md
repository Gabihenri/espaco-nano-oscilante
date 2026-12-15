# Etapa 127 — identidade exata do vértice direito na curva de polos

## 1. Estado inicial

Branch `main`; HEAD inicial verificado: `d9f2e1cf640216d58b09fbbc49b334ec86797925`. Foram relidos o relatório e o verificador da Etapa 126, além da redução EFT da Etapa 125.

Objetivo: provar, sem ajuste numérico, a identidade do vértice direito na curva longitudinal degenerada e determinar seu domínio.

## 2. Geometria e polarizações

Na curva de polo,
\[
\mathbf q=Q\mathbf n,\qquad
\mathbf s=\lambda Q\mathbf n,\qquad
\mathbf q_{\rm int}=\mathbf q-\mathbf s=(1-\lambda)Q\mathbf n.
\]
Na vizinhança do ponto de referência, \(0<\lambda<1\). As três pernas do vértice direito têm momentos e frequências
\[
(\mathbf k_1,\omega_1)=(Q\mathbf n,aQ),\quad
(\mathbf k_2,\omega_2)=(-\lambda Q\mathbf n,-a\lambda Q),\quad
(\mathbf k_3,\omega_3)=(-(1-\lambda)Q\mathbf n,-a(1-\lambda)Q).
\]
As polarizações utilizadas são todas \(\mathbf e_i=\mathbf n\). Note-se que as polarizações das pernas 2 e 3 não apontam no sentido dos respectivos momentos; essa convenção é a mesma do verificador das etapas anteriores.

Defina os escalares assinados
\[
\kappa_1=Q,\quad \kappa_2=-\lambda Q,\quad
\kappa_3=-(1-\lambda)Q.
\]
Então \(\mathbf k_i=\kappa_i\mathbf n\), \(\omega_i=a\kappa_i\), \(\mathbf e_i=\mathbf n\).

## 3. Prova exata

Para cada escolha de perna \(i\), com as outras duas pernas \(j,k\), os tensores da forma cúbica são
\[
A_i=i(\mathbf k_i\otimes\mathbf e_i+
\mathbf e_i\otimes\mathbf k_i)
=2i\kappa_i\,\mathbf n\otimes\mathbf n,
\]
\[
D_{jk}=(\omega_j\omega_k-\mathbf k_j\cdot\mathbf k_k)
(\mathbf e_j\otimes\mathbf e_k+\mathbf e_k\otimes\mathbf e_j)
=2(a^2-1)\kappa_j\kappa_k\,
\mathbf n\otimes\mathbf n.
\]
Como \(\mathbf n\) é unitário e \((\mathbf n\otimes\mathbf n)^2=\mathbf n\otimes\mathbf n\),
\[
\operatorname{tr}(A_i)\operatorname{tr}(D_{jk})
=\operatorname{tr}(A_iD_{jk})
=4i(a^2-1)\kappa_1\kappa_2\kappa_3.
\]
Logo, as contribuições dos operadores multiplicadas por \(c_1\) e \(c_2\) são exatamente iguais em cada uma das três parcelas da soma simetrizada do vértice. Somando:
\[
V_R=24i(a^2-1)(c_1+c_2)\kappa_1\kappa_2\kappa_3.
\]
Mas
\[
\kappa_1\kappa_2\kappa_3
=\lambda(1-\lambda)Q^3.
\]
Portanto,
\[
\boxed{
V_R(\delta)=-i\,24(1-a^2)\lambda(\delta)
[1-\lambda(\delta)]Q^3(c_1+c_2).
}
\]
Esta identidade é exata ao longo de qualquer trecho da curva em que a parametrização e as polarizações acima sejam válidas, em particular \(Q>0\) e \(0<\lambda<1\). Não depende dos valores particulares de \(b,P\), exceto pela determinação de \(\lambda(\delta)\) através da conservação de energia.

Para \(a=1/\sqrt3\), o fator torna-se
\[
B(\delta)=16\lambda(\delta)[1-\lambda(\delta)]Q^3.
\]
No ponto de referência \(P=1,Q=0.7,b=4/5\):
\[
\lambda(0)=-\frac{569}{161}+\frac{400\sqrt3}{161},
\]
\[
B(0)=-\frac{2507036}{13225}
+\frac{290976\sqrt3}{2645}
=0.974675154314419418314641461631\ldots,
\]
reproduzindo o valor numérico da Etapa 125.

## 4. Consequência na reta especial

A identidade prova que
\[
c_1+c_2=0\quad\Longrightarrow\quad V_R(\delta)=0
\]
em todo o trecho admissível da curva considerado. Assim, o produto de fatorização longitudinal \(N_L=V_LV_R\) é identicamente nulo nessa reta para este canal, esta escolha de polarizações e esta curva, independentemente da expansão de \(V_L\).

Isso é mais forte que o teste em pontos isolados da Etapa 126. Contudo, não prova que a amplitude total seja regular em todas as configurações da reta especial: outros canais, polarizações, contato e correções de loop não foram classificados.

## 5. Verificação reproduzível

O verificador usa SymPy para reduzir simbolicamente os traços dos tensores de posto um e confirmar a igualdade das duas estruturas cúbicas. Em seguida, confere a expressão fechada de \(B(0)\) e compara seu valor com a constante numérica publicada anteriormente.

## 6. Classificação

- **Demonstrado analiticamente:** \(V_R=-i24(1-a^2)\lambda(1-\lambda)Q^3(c_1+c_2)\) na curva e com as polarizações declaradas.
- **Demonstrado analiticamente:** o vértice direito e o numerador de fatorização deste canal anulam-se em toda a curva quando \(c_1+c_2=0\).
- **Verificado simbolicamente/numericamente:** a constante \(B(0)\) reproduz o resultado da Etapa 125.
- **Em aberto:** forma fechada de \(V_L(\delta)\), amplitude total na reta especial, outros estados internos/externos e loops.
- **Não afirmado:** cancelamento universal de polos da teoria, regularidade global ou originalidade bibliográfica.

## 7. Próxima etapa

Derivar simbolicamente o vértice esquerdo na mesma curva e identificar se seu início cúbico em \(\delta\), observado para \((c_1,c_2)=(1,-1)\), é uma identidade estrutural ou um cancelamento adicional dependente dos parâmetros cinemáticos.
