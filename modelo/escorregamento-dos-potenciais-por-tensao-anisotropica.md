# Diferença entre potenciais métricos gerada pela tensão anisotrópica

**Etapa 15 — relação de escorregamento gravitacional.**

## 1. Convenção

Usamos o gauge Newtoniano em tempo conforme:
\[
ds^2=a^2(\eta)\left[-(1+2\Psi)d\eta^2
+(1-2\Phi)\delta_{ij}dx^idx^j\right].
\]
Os símbolos \(\Phi\) e \(\Psi\) seguem a convenção da revisão de cosmologia e do formalismo de perturbações usado nas referências listadas ao final.

## 2. Um modo ao longo de x

Para o modo \(\delta\chi^1=A(t)\cos(kx)\), temos
\[
D=-kA\sin(kx),\qquad
\delta\rho=\frac{qD}{a^2}.
\]
A tensão anisotrópica mista é
\[
\delta\Pi^i{}_j
=\frac{qD}{a^2}
\begin{pmatrix}
4/3&0&0\\
0&-2/3&0\\
0&0&-2/3
\end{pmatrix}.
\]
Defina o projetor escalar
\[
P^i{}_j=\hat k^i\hat k_j-\frac13\delta^i{}_j
=\operatorname{diag}(2/3,-1/3,-1/3).
\]
Então
\[
P^i{}_j\delta\Pi^j{}_i
=\frac{4qD}{3a^2}.
\]

## 3. Relação exata de escorregamento

Na convenção citada, a equação traceless espacial de Einstein é
\[
k^2(\Phi-\Psi)
=12\pi G a^2(\bar\rho+\bar p)\pi,
\]
com
\[
(\bar\rho+\bar p)\pi
=-P^i{}_j\delta\Pi^j{}_i.
\]
Substituindo a fonte:
\[
\boxed{k^2(\Phi-\Psi)=-16\pi GqD.}
\]
Esta é uma restrição linear exata para o modo, no gauge e nas convenções definidos. A diferença dos potenciais não pode ser posta igual a zero quando \(qD\ne0\).

A amplitude espacial do escorregamento é
\[
|\Phi-\Psi|_{\rm amp}
=\frac{16\pi G|q|k|A|}{k^2}
=\frac{16\pi G|qA|}{k}.
\]
Ela depende dos parâmetros físicos \(q\) e \(A\), ainda não fixados.

## 4. Por que não usar Poisson quase estática automaticamente

A amplitude \(A(t)\) obedece
\[
\ddot A+3H\dot A+(k^2/a^2)A=0.
\]
No regime sub-Hubble, ela oscila tipicamente com frequência física da ordem de \(k/a\). Portanto, a fonte não varia lentamente em comparação com o tempo de propagação associado ao próprio modo. A aproximação quase estática, que despreza derivadas temporais dos potenciais, não é justificada apenas por \(k/a\gg H\).

A equação de vínculo \(00\), a restrição de momento \(0i\), a equação espacial de traço e a relação de escorregamento precisam ser resolvidas em conjunto. A resposta completa requer condições iniciais para os potenciais e compatibilidade dos vínculos.

## 5. Resultado e limite

**Resultado obtido:** a tensão anisotrópica do modo produz uma diferença não nula entre os potenciais gravitacionais, com amplitude proporcional a \(GqA/k\).

**Ainda não obtido:** as funções temporais completas \(\Phi_k(\eta)\) e \(\Psi_k(\eta)\), a resposta retardada e a correção média de segunda ordem.

Não se atribui valor numérico ao escorregamento porque o projeto ainda não especificou \(q\) e \(A\) em unidades físicas. Escolher esses parâmetros sem uma condição física seria inventar uma previsão.
