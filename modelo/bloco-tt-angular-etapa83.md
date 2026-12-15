# Etapa 83 — dependência angular exata do bloco tensorial TT

## Escopo

Nesta etapa foi obtida e auditada a dependência angular exata do bloco TT de quatro estados ordenados. Não se afirma que a matriz dinâmica completa (9\times9) já esteja em forma angular fechada.

Defina (c=\cos\theta\). A ordem é
\[
(TT_{yy},TT_{yz},TT_{zy},TT_{zz}).
\]

## Matriz angular

As funções escalares são
\[
A(c)=\frac{8(50625c^2+136969)}{1279395},
\]
\[
B(c)=\frac{8(79335c^2+253747)}{7053075},
\]
\[
D(c)=\frac{8(222750c^4+476645c^2+238607)}{6396975},
\]
\[
F(c)=\frac{16c(4250475c^2+9421109)}{275069925},
\]
\[
G(c)=-\frac{32(431505c^2-90992)}{275069925}.
\]

Logo,
\[
\boxed{
\mathcal M_{TT}(c)=
\begin{pmatrix}
D&0&0&B\\
0&(F+G)/2&(F-G)/2&0\\
0&(F-G)/2&(F+G)/2&0\\
B&0&0&A
\end{pmatrix}.}
\]

O subespaço (TT_{yz},TT_{zy}) diagonaliza nas combinações de troca simétrica e antissimétrica:
\[
|+\rangle=(|yz\rangle+|zy\rangle)/\sqrt2,\quad
|-\rangle=(|yz\rangle-|zy\rangle)/\sqrt2,
\]
com amplitudes (F(c)) e (G(c)), respectivamente.

## Zeros angulares exatos

\[
F(c)=0\iff c=0
\]
no intervalo físico. O canal de troca antissimétrica se anula quando
\[
c=\pm\sqrt{90992/431505}
\simeq\pm0.459207200445.
\]
São zeros de amplitudes específicas, não polos nem singularidades da matriz.

## Positividade do bloco yy/zz

O bloco (\begin{psmallmatrix}D&B\\B&A\end{psmallmatrix}) é positivo definido para todo (c\in\mathbb R), pois (A,D>0) e
\[
AD-B^2=
\frac{128}{75663463639505625}
\left(
52126632421875c^6+
247786771065075c^4+
327000749835905c^2+
102104721514073
\right)>0.
\]
Isso é uma propriedade algébrica desse bloco de amplitudes, não uma afirmação de unitariedade física.

## Controle de polos no setor misto TT–LL

As expressões de acoplamento TT–LL da etapa 61 contêm o fator
\[
1677c^2-1681.
\]
Seus zeros reais são (c=\pm\sqrt{1681/1677}\), cujo módulo é aproximadamente (1.00119189554>1). Portanto, esse denominador não produz polo no intervalo angular físico ([-1,1]). A conclusão se limita a esse denominador, não a todos os canais da matriz global.

## Auditoria computacional

O verificador SymPy:
- reconstrói a matriz (4\times4);
- confirma simetria e diagonalização nas combinações de troca;
- verifica os zeros exatos;
- prova a positividade do bloco (yy/zz) por coeficientes positivos;
- confirma ausência de polo físico no denominador misto TT–LL;
- reproduz o bloco numérico da etapa 82 em (c=3/5).

## Classificação

**Demonstrado:** bloco TT angular fechado e suas propriedades algébricas listadas.

**Ainda em aberto:** expressões angulares fechadas para todos os blocos TL/LT, normalização multicanal por fluxo e densidade de estados, transformação helicoidal global e projeção em ondas parciais. Nenhuma conclusão de unitariedade é reivindicada.

## Próxima etapa

Derivar e auditar a dependência angular dos blocos (TT\leftrightarrow TL/LT) e (LL\leftrightarrow TL/LT), com as mesmas convenções ordenadas, e comparar as expressões em ângulos de controle.
