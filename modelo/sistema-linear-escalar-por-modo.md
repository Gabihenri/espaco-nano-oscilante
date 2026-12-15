# Sistema linear escalar por modo: equações e condições de solução

## 1. Métrica e convenções

No gauge Newtoniano:
\[
ds^2=a^2[-(1+2\Psi)d\eta^2+(1-2\Phi)\delta_{ij}dx^idx^j].
\]
\(\mathcal H=a'/a\), e \(k\) é o número de onda comóvel.

## 2. Equações de Einstein

Para cada modo escalar, as equações lineares podem ser organizadas em:
\[
k^2\Phi+3\mathcal H(\Phi'+\mathcal H\Psi)
=-4\pi Ga^2\delta\rho,
\]
\[
k^2(\Phi'+\mathcal H\Psi)
=4\pi Ga^2(\bar\rho+\bar p)\theta,
\]
\[
\Phi''+\mathcal H(\Psi'+2\Phi')
+(2\mathcal H'+\mathcal H^2)\Psi
+\frac{k^2}{3}(\Phi-\Psi)
=4\pi Ga^2\delta p,
\]
\[
k^2(\Phi-\Psi)=12\pi Ga^2(\bar\rho+\bar p)\pi.
\]
A definição de \(\theta\) e \(\pi\) deve seguir a mesma convenção da decomposição de energia-momento: \((\bar\rho+\bar p)\pi=-P^i{}_j\delta\Pi^j{}_i\). A segunda equação é a restrição de momento. As duas primeiras não devem ser tratadas como condições iniciais independentes arbitrárias.

## 3. Fonte do benchmark

Para o modo ao longo de x:
\[
\delta\rho=\frac{qD}{a^2},\qquad
\delta p=-\frac{qD}{3a^2},\qquad D=-kA\sin(kx),
\]
\[
\delta T_{0x}=q\dot A\cos(kx),
\]
e
\[
(\bar\rho+\bar p)\pi=-\frac{4qD}{3a^2}.
\]
Logo, a quarta equação fornece
\[
k^2(\Phi-\Psi)=-16\pi GqD.
\]

## 4. Equação de Klein-Gordon perturbada

Para o campo canônico sem potencial, no gauge Newtoniano e com a convenção métrica acima:
\[
\delta\chi''+2\mathcal H\delta\chi'+k^2\delta\chi
-\bar\chi'(\Psi'+3\Phi')=0
\]
para um campo de fundo homogêneo. **Essa fórmula não pode ser aplicada diretamente** ao nosso triplo de campos, pois \(\bar\chi^I=qx^I\) tem gradientes espaciais. Para o benchmark, a equação correta deve ser obtida da expressão covariante da etapa 11, mantendo os termos \(\partial_i\bar\chi^I\) e os componentes espaciais de \(h_{\mu\nu}\). A condição \(\delta\chi^I=A\cos(kx^I)\) em FLRW fixo deixa de ser a solução completa quando \(h_{\mu\nu}\ne0\).

## 5. Estratégia de solução

1. Fixar uma convenção única para \(\theta\) e para o potencial de anisotropia.
2. Inserir as fontes de matéria e a relação de escorregamento.
3. Usar as restrições \(00\) e \(0i\) para determinar os dados compatíveis.
4. Resolver a equação espacial de traço junto com a Klein-Gordon perturbada, que contém os gradientes de fundo.
5. Verificar a propagação dos vínculos e a conservação covariante.
6. Comparar as soluções para as três direções e testar a simetria cúbica.

A etapa atual determina a relação algébrica entre os potenciais, mas não declara resolvido o sistema diferencial acoplado.
