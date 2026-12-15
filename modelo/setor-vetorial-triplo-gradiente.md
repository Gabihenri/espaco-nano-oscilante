# Setor vetorial do benchmark de três gradientes

**Etapa 21 — eliminação do shift e ação efetiva do modo transversal.**

## 1. Decomposição e gauge

Partimos da ação de Einstein mais três campos canônicos livres, com fundo
\[
\bar\chi^I=qx^I,\qquad
ds^2=a^2(-d\eta^2+\delta_{ij}dx^idx^j).
\]
No setor vetorial, a decomposição usual contém um vetor transversal no shift e um vetor transversal na métrica espacial. Usamos a liberdade de difeomorfismos espaciais transversais para fixar o vetor da métrica espacial em zero. O ansatz ADM fica
\[
ds^2=a^2\left[-d\eta^2+\delta_{ij}(dx^i+S^i d\eta)(dx^j+S^j d\eta)\right],
\qquad \partial_iS_i=0.
\]
Os campos são parametrizados por
\[
\chi^I=q(x^I+\pi^I),\qquad \partial_i\pi_i=0.
\]
A perturbação \(\pi_i\) é o modo transversal físico remanescente nesse gauge. A análise é para \(k\ne0\); o modo homogêneo exige tratamento separado.

## 2. Ação de matéria até segunda ordem

Com lapse unitário na métrica conformal ADM, a densidade lagrangiana de matéria é
\[
\mathcal L_m=\frac{a^2}{2}\sum_I
\left[(\chi^{I\prime}-S^j\partial_j\chi^I)^2
-\delta^{ij}\partial_i\chi^I\partial_j\chi^I\right].
\]
Até segunda ordem no setor vetorial, usando \(\partial_i\pi_i=0\):
\[
\boxed{
S_{m,V}^{(2)}=\frac{q^2}{2}\int d\eta d^3x\,a^2
\left[(\pi_i'-S_i)^2-\partial_j\pi_i\partial_j\pi_i\right].
}
\]
Termos lineares proporcionais a \(\partial_i\pi_i\) desaparecem por transversalidade.

## 3. Termo gravitacional do shift

A contribuição vetorial da combinação ADM \(K_{ij}K^{ij}-K^2\), após integração espacial e usando \(\partial_iS_i=0\), é
\[
\boxed{
S_{EH,V}^{(2)}=\frac{M_{\rm Pl}^2}{4}
\int d\eta d^3x\,a^2
(\partial_iS_j)(\partial_iS_j),
}
\]
com \(M_{\rm Pl}^2=(8\pi G)^{-1}\). O shift não possui derivada temporal: é uma variável de restrição, não um grau de liberdade propagante.

A ação total é
\[
S_V^{(2)}=\frac12\int d\eta d^3x\,a^2
\left[
q^2(\pi_i'-S_i)^2-q^2(\partial_j\pi_i)^2
+\frac{M_{\rm Pl}^2}{2}(\partial_jS_i)^2
\right].
\]

## 4. Eliminação algébrica do shift

Para um modo Fourier com número de onda comóvel \(k\), a equação de \(S_i\) é
\[
q^2(S_i-\pi_i')+\frac{M_{\rm Pl}^2}{2}k^2S_i=0.
\]
Logo:
\[
\boxed{
S_i=\frac{q^2}{q^2+M_{\rm Pl}^2k^2/2}\,\pi_i'.
}
\]
Substituindo de volta:
\[
\boxed{
S_{V,\rm eff}^{(2)}
=\frac12\int d\eta\,\frac{d^3k}{(2\pi)^3}a^2
\left[
K_V(k)|\pi_i'|^2-q^2k^2|\pi_i|^2
\right],
}
\]
onde
\[
K_V(k)=\frac{q^2(M_{\rm Pl}^2k^2/2)}
{q^2+M_{\rm Pl}^2k^2/2}
=\frac{q^2k^2}{k^2+16\pi Gq^2}.
\]

## 5. Dispersão e estabilidade local

Como \(K_V(k)>0\) para \(q\ne0\) e \(k\ne0\), a energia cinética reduzida é positiva. A equação de movimento é
\[
\pi_i''+2\mathcal H\pi_i'
+\omega_{V,\rm conf}^2(k)\pi_i=0,
\]
com
\[
\boxed{
\omega_{V,\rm conf}^2(k)
=\frac{q^2k^2}{K_V(k)}
=k^2+16\pi Gq^2.
}
\]
Portanto, depois de eliminar o shift, a velocidade de fase/propagação de alta frequência é luminal no limite de grandes \(k\), enquanto o termo gravitacional aparece como um gap positivo na frequência conforme:
\[
\omega_{V,\rm conf}^2=k^2+16\pi Gq^2.
\]
A velocidade de grupo é
\[
v_g=\frac{d\omega}{dk}
=\frac{k}{\sqrt{k^2+16\pi Gq^2}}<1
\]
para \(q\ne0\), no referencial comóvel e para \(k>0\).

## 6. Interpretação cautelosa

O resultado indica, neste benchmark:
- o shift vetorial é não dinâmico e pode ser eliminado;
- o modo transversal do campo tem coeficiente cinético positivo para \(q\ne0,k\ne0\);
- a frequência ao quadrado é positiva;
- não aparece instabilidade vetorial taquiônica no nível quadrático analisado.

O limite \(q\to0\) é singular para a variável \(\pi_i\): sem gradiente de fundo, a decomposição em deslocamento do campo deixa de representar um modo físico normalizado. O limite \(k\to0\) também não deve ser inferido da expressão reduzida, pois o shift homogêneo é uma restrição global/gauge distinta.

## 7. Verificações que ainda faltam

A derivação usa gauge espacial vetorial fixado e integração por partes para modos não homogêneos. Ainda é necessário:
1. comparar a normalização com a formulação gauge-invariante completa;
2. verificar explicitamente a restrição vetorial linear de Einstein;
3. testar a ação reduzida por substituição na equação vetorial original;
4. estudar os acoplamentos escalares-vetoriais além da ordem linear;
5. confrontar a dispersão com a literatura de solid inflation e teorias de campos sólidos.

O resultado não demonstra estabilidade não linear nem existência física de oscilações nanométricas.
