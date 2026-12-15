# Klein–Gordon perturbada no background de três gradientes

**Etapa 16 — acoplamento entre campo e métrica.**

## 1. Background e gauge

O background de controle é
\[
\bar\chi^1=qx,\qquad \bar\chi^2=qy,\qquad
\bar\chi^3=qz,
\]
em FLRW plano. Em gauge Newtoniano, no tempo conforme:
\[
ds^2=a^2[-(1+2\Psi)d\eta^2+
(1-2\Phi)\delta_{ij}dx^idx^j].
\]
Para cada campo canônico sem potencial:
\[
\Box\chi^I=0.
\]

## 2. Derivação pela forma divergente

A equação é
\[
\partial_\mu(\sqrt{-g}g^{\mu\nu}\partial_\nu\chi^I)=0.
\]
Até primeira ordem:
\[
\sqrt{-g}g^{00}=-a^2(1-\Psi-3\Phi),
\qquad
\sqrt{-g}g^{ij}=a^2(1+\Psi-\Phi)\delta^{ij}.
\]
Inserindo \(\chi^I=qx^I+\delta\chi^I\), resulta:
\[
\boxed{
\delta\chi^{I\prime\prime}
+2\mathcal H\delta\chi^{I\prime}
-\nabla^2\delta\chi^I
-q\,\partial_I(\Psi-\Phi)=0.
}
\]
Aqui \(\mathcal H=a'/a\). O último termo é o acoplamento da métrica com o gradiente espacial do campo de background. Ele desapareceria incorretamente se tratássemos o background como homogêneo.

## 3. Modo axial

Considere o setor ao longo de \(x\):
\[
\delta\chi^1=X(\eta)\cos(kx),\quad
\Phi=F(\eta)\sin(kx),\quad
\Psi=P(\eta)\sin(kx).
\]
Os outros dois campos não recebem fonte direta desse modo axial, pois
\(\partial_y(\Psi-\Phi)=\partial_z(\Psi-\Phi)=0\).
A equação para a amplitude é
\[
\boxed{
X''+2\mathcal H X'+k^2X-qk(P-F)=0.
}
\]

## 4. Inserção condicional do escorregamento da etapa 15

A relação obtida para a fonte axial foi
\[
k^2(F-P)=16\pi GqkX,
\]
equivalente a
\[
F-P=\frac{16\pi Gq}{k}X.
\]
Se essa relação for satisfeita simultaneamente pelas demais equações de Einstein, a equação de Klein–Gordon reduz-se a
\[
\boxed{
X''+2\mathcal H X'
+\left(k^2+16\pi Gq^2\right)X=0.
}
\]
O termo \(16\pi Gq^2\) atua como uma contribuição positiva à frequência ao quadrado, nesta combinação e convenção.

**Cuidado lógico:** a redução acima usa a equação traceless espacial, mas ainda não prova que a restrição \(00\), a restrição \(0i\) e a equação espacial de traço sejam satisfeitas. Portanto, não é ainda uma solução completa do sistema Einstein–Klein–Gordon.

## 5. Teste de consistência que falta

É necessário substituir \(F,P,X\) simultaneamente nas quatro equações escalares de Einstein e na Klein–Gordon perturbada, com sinais e definições de momento fixados a partir de \(\delta T^\mu{}_\nu\). Se surgir uma condição adicional incompatível com a equação de evolução, o ansatz restrito deve ser ampliado ou descartado.

O resultado desta etapa é a equação de campo corretamente acoplada e uma redução condicional, não uma demonstração de estabilidade nem uma solução gravitacional fechada.
