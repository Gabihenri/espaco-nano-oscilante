# Solução linear consistente — modo axial

**Etapa 19 — fechamento das equações escalares no benchmark triplo-gradiente.**

## 1. Hipóteses e convenções

Três campos canônicos livres:
\[
\bar\chi^I=qx^I,\qquad
S=\int d^4x\sqrt{-g}\left[\frac{R-2\Lambda}{16\pi G}
-\frac12\sum_{I=1}^3(\partial\chi^I)^2\right].
\]
Métrica FLRW plana, em tempo conforme, e gauge Newtoniano:
\[
ds^2=a^2[-(1+2\Psi)d\eta^2+(1-2\Phi)\delta_{ij}dx^idx^j].
\]
\(\mathcal H=a'/a\). Consideramos um modo axial:
\[
\delta\chi^1=X(\eta)\cos(kx),\quad
\Phi=F(\eta)\sin(kx),\quad
\Psi=P(\eta)\sin(kx).
\]
Os outros dois campos não têm perturbação nesse modo.

As equações de fundo são:
\[
\mathcal H^2=\frac{\Lambda a^2}{3}+4\pi Gq^2,
\qquad
\mathcal H'=\frac{\Lambda a^2}{3}.
\]

## 2. Fontes lineares completas

Com \(D=-kX\sin(kx)\):
\[
\delta\rho=\frac{-qkX+3q^2F}{a^2}\sin(kx),
\]
\[
\delta p=\frac{qkX/3-q^2F}{a^2}\sin(kx)
=-\frac13\delta\rho.
\]
O fluxo misto é
\[
\delta T^0{}_x=-\frac{qX'}{a^2}\cos(kx).
\]
A tensão anisotrópica é
\[
\delta\Pi^i{}_j=\frac{-qkX}{a^2}\sin(kx)
\operatorname{diag}(4/3,-2/3,-2/3).
\]

## 3. Restrições Hamiltoniana e de momento

A componente 00 de Einstein dá:
\[
k^2F+3\mathcal H(F'+\mathcal HP)
=4\pi GqkX-12\pi Gq^2F.
\]
A componente 0x dá:
\[
F'+\mathcal HP=\frac{4\pi Gq}{k}X'.
\]
Eliminando a combinação temporal:
\[
\boxed{
F=\frac{4\pi Gq}{k^2+12\pi Gq^2}
\left(kX-\frac{3\mathcal H}{k}X'\right).
}
\]

## 4. Equação sem traço

A componente espacial sem traço fornece:
\[
k^2(F-P)=-16\pi GqD_{\rm amp}
=16\pi GqkX,
\]
onde \(D_{\rm amp}=-kX\). Portanto:
\[
\boxed{P=F-\frac{16\pi Gq}{k}X.}
\]
A diferença dos potenciais não é nula quando \(qX\ne0\).

## 5. Klein–Gordon acoplada

A equação perturbada do campo é:
\[
X''+2\mathcal H X'+k^2X-qk(P-F)=0.
\]
Substituindo a relação sem traço:
\[
\boxed{
X''+2\mathcal H X'
+(k^2+16\pi Gq^2)X=0.
}
\]
Como \(k^2+16\pi Gq^2>0\) para \(k\ne0\) e \(q\) real, o oscilador linear tem frequência ao quadrado positiva. A expansão ainda produz amortecimento. Isso é estabilidade linear do modo de campo nesta redução, não estabilidade não linear do espaço-tempo completo.

## 6. Verificação da equação espacial de traço

A equação de traço é
\[
F''+\mathcal H(P'+2F')
+(2\mathcal H'+\mathcal H^2)P
+\frac{k^2}{3}(F-P)
=4\pi Ga^2\delta p_k.
\]
Usando as expressões algébricas de \(F,P\), a equação de evolução de \(X\) e as duas equações de fundo, o resíduo reduz-se identicamente a zero.

Antes de usar a relação de Friedmann, o resíduo é proporcional a
\[
3\mathcal H^2-\Lambda a^2-12\pi Gq^2,
\]
que é exatamente o vínculo de Friedmann do background. A verificação algébrica reproduzível está no script 'verificadores/verificar_modo_axial_linear.py'.

## 7. Conclusão e limites

**Resultado demonstrado dentro do benchmark e da teoria linear:**
- a restrição 00 determina \(F\) em termos de \(X,X'\);
- a restrição 0x é satisfeita;
- a equação sem traço determina \(P-F\);
- a Klein–Gordon fornece a evolução de \(X\);
- a equação espacial de traço é consequência das equações anteriores e das equações de fundo.

Logo, o modo axial admite uma resposta métrica escalar linear consistente para \(k\ne0\), \(q\) real, sob as hipóteses explicitadas.

**Não demonstrado:** estabilidade de todos os setores (vetorial e tensorial), estabilidade não linear, existência de um estado oscilatório nanométrico fisicamente selecionado, compatibilidade com limites observacionais, nem efeito equivalente a energia escura. O background de três gradientes continua sendo um benchmark de controle, não uma explicação física estabelecida.
