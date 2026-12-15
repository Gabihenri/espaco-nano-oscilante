# Background autoconsistente: triplo gradiente escalar

**Etapa 12 — solução de controle exata.** Esta configuração não é o padrão nano-oscilatório; serve para testar a consistência Einstein–Klein-Gordon antes de abordar fundos periódicos.

## 1. Teoria

Considere três campos reais canônicos, sem potencial, e uma constante cosmológica:
\[
S=\int d^4x\sqrt{-g}\left[
\frac{R-2\Lambda}{16\pi G}
-\frac12\sum_{I=1}^{3}g^{\mu\nu}
\partial_\mu\chi^I\partial_\nu\chi^I
\right].
\]
Adotamos assinatura \((-+++ )\) e métrica espacialmente plana
\[
ds^2=-dt^2+a(t)^2\delta_{ij}dx^idx^j.
\]

## 2. Ansatz de fundo

Escolha
\[
\bar\chi^1=qx,\qquad
\bar\chi^2=qy,\qquad
\bar\chi^3=qz.
\]
Os gradientes são constantes:
\[
\partial_i\bar\chi^I=q\delta_i^I,\qquad
\partial_t\bar\chi^I=0.
\]
Embora os valores dos campos dependam das coordenadas, seus gradientes e o tensor energia-momento são homogêneos. O conjunto de três direções ortogonais iguais é isotrópico sob rotações espaciais acompanhadas da rotação correspondente no espaço interno dos campos.

## 3. Equações de Klein-Gordon

Para cada campo sem potencial,
\[
\Box\chi^I=0.
\]
No fundo FLRW,
\[
\Box\bar\chi^I
=\frac{1}{a^3}\partial_i
\left(a^3a^{-2}\delta^{ij}\partial_j\bar\chi^I\right)=0,
\]
pois \(a=a(t)\) e os gradientes espaciais são constantes. Portanto, o ansatz resolve exatamente as três equações de Klein-Gordon.

## 4. Tensor energia-momento

\[
T_{\mu\nu}=\sum_I\left[
\partial_\mu\chi^I\partial_\nu\chi^I
-\frac12g_{\mu\nu}(\partial\chi^I)^2
\right].
\]
Calculando as componentes:
\[
T_{00}=\rho=\frac{3q^2}{2a^2},\qquad T_{0i}=0,
\]
\[
T_{ij}=-\frac{q^2}{2}\delta_{ij}.
\]
Como \(T_{ij}=a^2p\delta_{ij}\), segue
\[
\boxed{p=-\frac{q^2}{2a^2},\qquad
w=\frac p\rho=-\frac13.}
\]
A fonte é homogênea e isotrópica ponto a ponto, não apenas após uma média estatística.

A conservação é verificada:
\[
\dot\rho+3H(\rho+p)
=-3H\frac{q^2}{a^2}
+3H\frac{q^2}{a^2}=0.
\]

## 5. Equação de Friedmann autoconsistente

A equação de Einstein \(G_{\mu\nu}+\Lambda g_{\mu\nu}=8\pi GT_{\mu\nu}\) dá
\[
3H^2=\Lambda+8\pi G\rho.
\]
Logo,
\[
\boxed{H^2=\frac{\Lambda}{3}
+\frac{4\pi Gq^2}{a^2}.}
\]
A equação de aceleração é
\[
\frac{\ddot a}{a}
=-\frac{4\pi G}{3}(\rho+3p)+\frac{\Lambda}{3}
=\frac{\Lambda}{3}.
\]
As duas equações são compatíveis com a conservação acima.

## 6. Solução explícita para o fator de escala

Para \(\Lambda>0\), defina \(H_\Lambda=\sqrt{\Lambda/3}\) e \(C=4\pi Gq^2\). Então
\[
\dot a^2=H_\Lambda^2a^2+C,
\]
cuja solução em um ramo em expansão é
\[
\boxed{a(t)=\frac{\sqrt C}{H_\Lambda}
\sinh[H_\Lambda(t-t_0)].}
\]
Para \(\Lambda=0\), resulta \(a(t)=\sqrt C(t-t_0)\), escolhendo o ramo em expansão e a origem temporal no limite \(a=0\).

No caso \(q=0\), recupera-se o vácuo com constante cosmológica. A solução com \(q\ne0\) tem expansão linear em tempos iniciais quando \(\Lambda=0\), e tende a expansão exponencial quando \(\Lambda>0\) e o termo cosmológico domina.

## 7. O que esta solução demonstra — e o que não demonstra

**Demonstra:** existe um fundo FLRW exato, com três campos escalares canônicos e gradientes espaciais não nulos, cuja fonte é isotrópica e cuja dinâmica gravitacional pode ser resolvida sem tratar os campos como fontes de teste.

**Não demonstra:** periodicidade nanométrica, oscilações estacionárias, energia escura gerada por oscilações, estabilidade do triplo padrão anterior ou uma nova solução cosmológica. O valor \(w=-1/3\) é fixo e não corresponde a aceleração causada pelos campos.

O ansatz \(\chi^I=qx^I\) não é periódico como função dos campos. A homogeneidade da fonte decorre da simetria de deslocamento interna e da combinação isotrópica dos três gradientes.

## 8. Papel no programa de pesquisa

Este fundo é um benchmark para:
1. testar o cálculo de \(T_{\mu\nu}\);
2. testar as restrições Hamiltoniana e de momento;
3. verificar a implementação das equações Einstein–Klein-Gordon;
4. comparar perturbações numéricas com um background analítico;
5. depois introduzir modulações periódicas e medir o resíduo que elas geram nas equações de fundo.

A próxima extensão não deve chamar o fundo periódico de solução exata. Deve introduzir uma deformação controlada,
\[
\chi^I=qx^I+\epsilon\,\varphi^I_{\rm per}(t,\mathbf x),
\]
e calcular explicitamente o resíduo nas equações de campo e de Einstein, incluindo os termos de ordem \(\epsilon\) e \(\epsilon^2\).
