# Setor tensorial do benchmark de três gradientes

**Etapa 20 — ação quadrática, equação de onda e massa tensorial efetiva.**

## 1. Fundo e perturbação

Consideramos a ação
\[
S=\int d^4x\sqrt{-g}\left[
\frac{R-2\Lambda}{16\pi G}
-\frac12\sum_{I=1}^3g^{\mu\nu}\partial_\mu\chi^I\partial_\nu\chi^I
\right],
\]
com fundo
\[
\bar\chi^I=qx^I,
\qquad
ds^2=a^2(\eta)(-d\eta^2+\delta_{ij}dx^idx^j).
\]
A solução de fundo satisfaz
\[
\mathcal H^2=\frac{\Lambda a^2}{3}+4\pi Gq^2,
\qquad
\mathcal H'=\frac{\Lambda a^2}{3}.
\]

Introduzimos somente uma perturbação tensorial:
\[
ds^2=a^2\left[-d\eta^2+(e^h)_{ij}dx^idx^j\right],
\]
com
\[
\partial_i h_{ij}=0,\qquad h_{ii}=0.
\]
A parametrização exponencial garante \(\det(e^h)=1\), útil para expandir a ação sem misturar artificialmente o determinante com o traço.

## 2. Expansão do setor de matéria

Como os campos de fundo são independentes do tempo,
\[
S_m=-\frac{q^2}{2}\int d\eta\,d^3x\,a^2
\operatorname{Tr}(e^{-h}).
\]
Até segunda ordem:
\[
e^{-h}=I-h+\frac12h^2+O(h^3).
\]
Como \(\operatorname{Tr}h=0\):
\[
\operatorname{Tr}(e^{-h})
=3+\frac12h_{ij}h_{ij}+O(h^3).
\]
Logo, a contribuição quadrática da matéria é
\[
\boxed{
S_{m,T}^{(2)}
=-\frac{q^2}{4}\int d\eta\,d^3x\,a^2h_{ij}h_{ij}.
}
\]

## 3. Ação tensorial quadrática total

A parte tensorial quadrática de Einstein-Hilbert, avaliada sobre o background FLRW que satisfaz as equações de fundo, é
\[
S_{EH,T}^{(2)}
=\frac{M_{\rm Pl}^2}{8}\int d\eta\,d^3x\,a^2
\left[h'_{ij}h'_{ij}
-\partial_\ell h_{ij}\partial_\ell h_{ij}\right],
\]
onde \(M_{\rm Pl}^2=(8\pi G)^{-1}\).

Somando a matéria:
\[
\boxed{
S_T^{(2)}=\frac{M_{\rm Pl}^2}{8}
\int d\eta\,d^3x\,a^2
\left[
h'_{ij}h'_{ij}
-\partial_\ell h_{ij}\partial_\ell h_{ij}
-16\pi Gq^2h_{ij}h_{ij}
\right].
}
\]

A normalização do termo de massa resulta de
\[
\frac{M_{\rm Pl}^2}{8}(16\pi Gq^2)=\frac{q^2}{4}.
\]

## 4. Equação de movimento

A variação da ação fornece
\[
\boxed{
h_{ij}''+2\mathcal Hh_{ij}'
-\nabla^2h_{ij}+16\pi Gq^2h_{ij}=0.
}
\]
Para cada polarização de Fourier:
\[
\boxed{
h_\lambda''+2\mathcal Hh_\lambda'
+(k^2+16\pi Gq^2)h_\lambda=0.
}
\]
Em tempo cósmico:
\[
\ddot h_\lambda+3H\dot h_\lambda+
\left(\frac{k^2}{a^2}+\frac{16\pi Gq^2}{a^2}\right)h_\lambda=0.
\]
Portanto, a massa tensorial efetiva física é
\[
\boxed{m_T^2=\frac{16\pi Gq^2}{a^2}.}
\]

## 5. Relação com a densidade do background

O fundo tem
\[
\bar\rho=\frac{3q^2}{2a^2},
\qquad
\bar p=-\frac{q^2}{2a^2}.
\]
Assim:
\[
m_T^2=\frac{32\pi G}{3}\bar\rho.
\]
Pela equação de Friedmann:
\[
H^2=\frac{\Lambda}{3}+\frac{4\pi Gq^2}{a^2},
\]
obtemos ainda:
\[
\boxed{m_T^2=4\left(H^2-\frac{\Lambda}{3}\right).}
\]
Essa relação vale para este background específico, não para modelos cosmológicos genéricos.

## 6. Estabilidade tensorial linear

Para \(q\) real:
\[
\omega_{T,\mathrm{conf}}^2=k^2+16\pi Gq^2>0.
\]
Não há massa tensorial taquiônica neste benchmark. A expansão gera o termo de atrito \(2\mathcal Hh'\), e a frequência física local é
\[
\omega_{T,\mathrm{phys}}^2=\frac{k^2}{a^2}+m_T^2.
\]
Isso estabelece positividade do termo restaurador no setor tensorial linear. Não prova estabilidade não linear, nem estabilidade simultânea dos setores escalar e vetorial.

## 7. Interpretação e auditoria de novidade

O mecanismo é uma resposta tensorial do meio de campos com gradientes espaciais: uma deformação TT altera a contração espacial dos gradientes e produz um termo quadrático para \(h_{ij}\).

A estrutura geral de três campos escalares com valores de fundo proporcionais às coordenadas espaciais é conhecida na literatura de *solid inflation*. Endlich, Nicolis e Wang (2013) estudam três campos derivativamente acoplados e suas perturbações, inclusive consequências para os modos tensoriais. Portanto, não reivindicamos novidade para a ideia geral de gradientes escalares isotrópicos ou para a possibilidade de modificar a dinâmica tensorial.

O resultado aqui é a derivação explícita para o benchmark mais restrito de três campos canônicos livres, com potencial nulo, e a relação específica \(m_T^2=4(H^2-\Lambda/3)\). A eventual novidade dessa especialização ainda exigiria comparação técnica completa com a literatura.

## 8. Limitações

- O fundo é um modelo de controle, não uma estrutura nanométrica derivada de primeiros princípios.
- A frequência tensorial positiva não prova estabilidade dos modos escalares/vetoriais.
- Não calculamos espectro primordial, produção de ondas gravitacionais ou limites observacionais.
- Não se pode identificar automaticamente \(m_T\) com uma massa fundamental do gráviton em teorias de gravidade massiva; aqui é um termo efetivo dependente do background.
