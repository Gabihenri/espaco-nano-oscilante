# Normalização canônica e estimativa de forte acoplamento local

**Etapa 44 — expansão das interações fônicas até quarta ordem e power counting no segundo ponto.**

## 1. Escopo

Usamos a EFT local
\[
F(B)=-\frac12 I_1+\frac{c_1}{\Lambda_{\rm EFT}^4}I_1^2
+\frac{c_2}{\Lambda_{\rm EFT}^4}I_2,
\quad I_1=\operatorname{Tr}B,\quad I_2=\operatorname{Tr}(B^2),
\]
em referencial ortonormal, com fator de escala congelado. O fundo local é
\[
\bar\chi^I=q_{\rm phys}x^I,\qquad B_0=bI,\qquad b=q_{\rm phys}^2.
\]
Escrevemos \(\chi^I=\bar\chi^I+\pi^I\), e definimos
\[
(\delta B_1)_{ij}=q_{\rm phys}(\partial_i\pi_j+\partial_j\pi_i),
\]
\[
(\delta B_2)_{ij}=\partial_i\pi_k\partial_j\pi_k-\dot\pi_i\dot\pi_j.
\]
Assim \(B=bI+\delta B_1+\delta B_2\). Esta análise é local e desacoplada da gravidade; não substitui a ação cosmológica ADM.

## 2. Expansão exata por ordem em \(\pi\)

Como \(F\) é quadrática nos invariantes, a expansão para flutuações de primeira derivada termina na quarta ordem em \(\pi\):
\[
\mathcal L_2=f\operatorname{Tr}(\delta B_2)
+\frac{c_1}{\Lambda_{\rm EFT}^4}[\operatorname{Tr}(\delta B_1)]^2
+\frac{c_2}{\Lambda_{\rm EFT}^4}\operatorname{Tr}(\delta B_1^2),
\]
onde
\[
f=-\frac12+\frac{(6c_1+2c_2)b}{\Lambda_{\rm EFT}^4}.
\]
A parte cinética é \(-f\dot\pi_i\dot\pi_i\), consistente com a etapa 26.

As interações cúbicas são
\[
\boxed{
\mathcal L_3=
\frac{2c_1}{\Lambda_{\rm EFT}^4}
\operatorname{Tr}(\delta B_1)\operatorname{Tr}(\delta B_2)
+\frac{2c_2}{\Lambda_{\rm EFT}^4}
\operatorname{Tr}(\delta B_1\delta B_2).
}
\]
As interações quárticas são
\[
\boxed{
\mathcal L_4=
\frac{c_1}{\Lambda_{\rm EFT}^4}
[\operatorname{Tr}(\delta B_2)]^2
+\frac{c_2}{\Lambda_{\rm EFT}^4}
\operatorname{Tr}(\delta B_2^2).
}
\]
Não há termos de ordem superior nesta expansão de primeira derivada porque \(\delta B\) é no máximo quadrático em \(\pi\) e \(F\) é quadrática em \(B\). Isso não exclui operadores independentes com mais derivadas, que não foram incluídos na ação.

## 3. Normalização canônica

Para \(f<0\), definimos
\[
\boxed{\pi_{c,i}=\sqrt{-2f}\,\pi_i,}
\]
de modo que \(\mathcal L_{\rm kin}=\frac12\dot\pi_{c,i}^2\). A normalização é comum aos três deslocamentos neste fundo isotrópico local. Os termos espaciais mantêm as velocidades locais da etapa 26.

Após a substituição, os coeficientes dos operadores cúbicos são proporcionais a
\[
\frac{c_i q_{\rm phys}}
{\Lambda_{\rm EFT}^4(-2f)^{3/2}},
\]
e os quárticos a
\[
\frac{c_i}
{\Lambda_{\rm EFT}^4(-2f)^2}.
\]
Os fatores numéricos e contrações de índices dependem do canal de espalhamento; por isso, as escalas abaixo são estimativas conservadoras de power counting, não limites rigorosos de unitariedade.

## 4. Aplicação consistente ao segundo ponto

O ponto estudado na etapa 42 é
\[
x=\frac{c_1b}{\Lambda_{\rm EFT}^4}=\frac1{200},\qquad
y=\frac{c_2b}{\Lambda_{\rm EFT}^4}=\frac1{100}.
\]
Como \(y/x=2\), escolhemos \(c_1=1/2\), \(c_2=1\), e
\[
\Lambda_{\rm EFT}^4=100b.
\]
A escolha anterior \(c_1=c_2=1\) era incompatível com \(x\ne y\) e foi corrigida nesta auditoria. Agora:
\[
f=-\frac12+6x+2y=-\frac9{20},\qquad Z=-2f=\frac9{10}.
\]

Para um envelope conservador dos coeficientes dos operadores, usamos
\(2(|c_1|+|c_2|)=3\), não 4. As escalas de power counting correspondentes são estimadas por
\[
|g_3|\lesssim\frac{6q_{\rm phys}}
{\Lambda_{\rm EFT}^4Z^{3/2}},\qquad
|g_4|\lesssim\frac{3}
{\Lambda_{\rm EFT}^4Z^2}.
\]
Definindo \(|g_3|=\Lambda_3^{-2}\) e
\(|g_4|=\Lambda_4^{-4}\), resulta
\[
\boxed{\Lambda_3\gtrsim
\left[\frac{100Z^{3/2}}6\right]^{1/2}b^{1/4}
\simeq3.77230\,b^{1/4},}
\]
\[
\boxed{\Lambda_4\gtrsim
\left[\frac{100Z^2}3\right]^{1/4}b^{1/4}
=3^{3/4}b^{1/4}
\simeq2.27951\,b^{1/4}.}
\]
Adotamos provisoriamente o menor envelope,
\[
\Lambda_{\rm pc}=2.27951\,b^{1/4}.
\]
É power counting dos operadores deste truncamento, não prova de unitariedade; a etapa 46 calcula um vértice de contato específico.

## 5. Comparação com Hubble

No segundo ponto, para \(\Lambda=0\),
\[
H=\sqrt{\frac{19}{40}}\frac{b^{1/2}}{M_{\rm Pl}}.
\]
Portanto
\[
\boxed{
\frac{H}{\Lambda_{\rm pc}}
\simeq0.3023471\frac{b^{1/4}}{M_{\rm Pl}}.
}
\]
No exemplo ilustrativo \(b^{1/4}/M_{\rm Pl}=10^{-6}\),
\[
H/\Lambda_{\rm pc}\simeq3.0235\times10^{-7}.
\]
Escolhendo \(p_{\rm phys}=\sqrt{H\Lambda_{\rm pc}}\):
\[
\boxed{p_{\rm phys}/H\simeq1818.6,\qquad
p_{\rm phys}/\Lambda_{\rm pc}\simeq5.4986\times10^{-4}.}
\]
O parâmetro de grande momento da redução escalar é
\[
r=\frac{M_{\rm Pl}^2p_{\rm phys}^2}{b}
\simeq1.5710\times10^6.
\]
Assim, dentro do power counting local adotado, o momento escolhido é sub-horizonte, abaixo da escala de interação estimada e já na região de grande \(r\). Isso torna relevante a instabilidade assintótica encontrada na etapa 42, mas somente sob as hipóteses explícitas desta estimativa.

## 6. Limitações que permanecem decisivas

1. \(\Lambda_{\rm pc}\) foi estimada a partir dos operadores cúbicos e quárticos presentes em \(F(I_1,I_2)\), não obtida por cálculo completo de amplitudes parciais de onda.
2. Operadores independentes com derivadas adicionais podem reduzir o cutoff e modificar a dispersão antes do momento escolhido.
3. A análise de normalização foi local e desacoplada da gravidade. A normalização do modo escalar cosmológico após eliminar lapse e shift deve ser comparada com esta normalização local.
4. Não foram calculadas amplitudes de espalhamento para cada canal longitudinal/transversal, loops quânticos ou correções radiativas.
5. A escala \(b^{1/4}\) ainda não foi identificada com uma escala nanométrica observável.

## 7. Conclusão classificada

**Derivado:** expansão de \(F\) até quarta ordem em deslocamentos de primeira derivada; normalização canônica local; estimativas de power counting cúbico/quártico para o segundo ponto.

**Indicação condicional:** há uma hierarquia numérica \(H\ll p_{\rm phys}\ll\Lambda_{\rm pc}\) no exemplo sub-Planckiano, e o momento geométrico correspondente está em grande \(r\).

**Não demonstrado:** cutoff físico completo, unitariedade em todos os canais, estabilidade da EFT incluindo operadores superiores, nem viabilidade do mecanismo nano-oscilante original.

## 8. Próxima etapa

Calcular explicitamente as amplitudes locais de espalhamento longitudinal/transversal a partir de \(\mathcal L_3+\mathcal L_4\), incluindo os propagadores com as velocidades distintas. Em paralelo, comparar a normalização canônica local com a variável escalar cosmológica da ação ADM reduzida. Não declarar a EFT controlada antes dessas duas verificações.
