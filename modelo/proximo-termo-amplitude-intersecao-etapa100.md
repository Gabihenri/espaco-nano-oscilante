# Etapa 100 — próximo termo frontal no locus de cancelamento

## 1. Pergunta e parametrização

Na interseção não degenerada das superfícies excepcionais:
\[
c_L=a=\frac1{\sqrt3},\qquad c_2=-c_1.
\]
O coeficiente de (s=\sin\theta) zera quando
\[
g:=\frac{c_1q^2}{\ell Z}
=\frac{\sqrt3(3b^2-1)^2}
{36\sqrt3 b^2+96b-12\sqrt3},
\qquad b=c_T>\frac1{\sqrt3}.
\]
Nesta etapa foi reconstruída a amplitude completa de árvore, contato mais trocas (s,t,u), com a polarização transversal física projetada. A expansão foi feita em (s=\varepsilon\), (c=\sqrt{1-\varepsilon^2}).

## 2. Próximo coeficiente não nulo

Em unidades (q=\ell=Z=1), com (c_1=g), obteve-se
\[
\boxed{\mathcal M_t(\varepsilon)=C_3(b)\varepsilon^3+O(\varepsilon^5).}
\]
A dependência geral de normalização restaura o fator (1/(q^2Z)):
\[
\mathcal M_t(\varepsilon)=\frac{C_3(b)}{q^2Z}\varepsilon^3+O(\varepsilon^5),
\]
onde
\[
\boxed{
C_3(b)=
\frac{32b(3b^2-1)^3P(b)}
{(3b+\sqrt3)^2(\sqrt3b+1)(b^2+2\sqrt3b+3)
(3b^2-2\sqrt3b+1)^2
(3\sqrt3b^2+8b-\sqrt3)^2
(9b^4+18\sqrt3b^3+24b^2+2\sqrt3b-1)}
}
\]
e
\[
\begin{aligned}
P(b)={}&243\sqrt3b^{12}+2430b^{11}+2565\sqrt3b^{10}
+2511b^9+918\sqrt3b^8+5274b^7\\
&+2160\sqrt3b^6-504b^5+89\sqrt3b^4+744b^3
-13\sqrt3b^2-87b+6\sqrt3.
\end{aligned}
\]

## 3. Prova de não cancelamento adicional no intervalo físico de velocidades

Defina (t=b-1/\sqrt3>0). A expansão exata do polinômio é
\[
\begin{aligned}
P(t+1/\sqrt3)={}&243\sqrt3t^{12}+5346t^{11}
+16821\sqrt3t^{10}+90531t^9\\
&+104841\sqrt3t^8+255834t^7+156216\sqrt3t^6
+222192t^5\\
&+80752\sqrt3t^4+64864t^3+12160\sqrt3t^2
+\frac{12800}{3}t+\frac{2048\sqrt3}{9}.
\end{aligned}
\]
Todos os coeficientes são estritamente positivos. Os fatores do denominador também são positivos para (b>1/\sqrt3): em particular, (3b^2-2\sqrt3b+1=(\sqrt3b-1)^2+0) é positivo (equivalentemente, (3b^2-2\sqrt3b+1=(\sqrt3b-1)^2+0)), e os demais fatores têm coeficientes positivos ou são claramente positivos no intervalo. Portanto
\[
\boxed{C_3(b)>0\quad\text{para todo }b>1/\sqrt3.}
\]
O termo cúbico não pode ser cancelado adicionalmente nesse ramo.

## 4. Conclusão e alcance

No locus (C_{\cap}=0), a amplitude transversal física não é identicamente nula: ela começa em ordem (s^3), com coeficiente estritamente positivo para (b>1/\sqrt3). Assim, a anulação do coeficiente linear é um cancelamento de ordem frontal, não uma ausência completa de espalhamento.

A demonstração é de árvore e vale no ramo paramétrico descrito. Não demonstra validade perturbativa, unitariedade, estabilidade gravitacional completa ou regularidade de loops. A escala (b\to1/\sqrt3) é fronteira degenerada (c_T=c_L) e não está incluída.

## 5. Auditoria

O verificador importa os vértices (V_3,V_4) do gerador etapa 54, monta contato e todos os canais de troca com modos internos L/T, mantém o índice cartesiano externo aberto e projeta na polarização transversal. A derivação foi feita em unidades (q=\ell=Z=1); a restauração do fator (1/(q^2Z)) segue a homogeneidade dos termos de contato e troca.

- **Demonstrado algebricamente:** (C_1=0) no locus da etapa 99.
- **Demonstrado no cálculo simbólico completo de árvore:** coeficiente (C_3(b)) acima.
- **Demonstrado:** (C_3(b)>0) para (b>1/\sqrt3).
- **Em aberto:** execução literal do verificador em clone independente, correções de loop, validade perturbativa e compatibilidade com estabilidade gravitacional completa.
