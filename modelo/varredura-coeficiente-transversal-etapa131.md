# Etapa 131 — varredura dos zeros transversais na família EFT

## 1. Pergunta

Na Etapa 130 foi encontrado um ponto em que \(V_L(0)=0\), mas
\(N_L'(0)\ne0\), produzindo \(\mathcal M_L\sim C/\theta\). A questão agora
é se o coeficiente linear \(N_L'(0)\) pode também se anular ao variar
os coeficientes EFT, mantendo a condição de raiz angular de \(V_L\).

## 2. Parametrização

Mantemos a cinemática
\[
a=1/\sqrt3,\quad b=4/5,\quad P=1,\quad Q=7/10
\]
e escrevemos \(t=c_2/c_1\), com \(c_1=1\). A condição angular da Etapa 129
torna-se
\[
x_*(t)=\cos\delta_*=-\frac{2+t}{6+7t}.
\]
Para cada \(t\), fixamos \(\delta_*(t)\), resolvemos a conservação de energia
on-shell para \(S_0\), e diferenciamos os vértices cúbicos diretamente,
sem extrapolar a fórmula válida apenas sobre \(D_L=0\) para pontos fora
da curva.

Como \(V_L(0)=0\), o coeficiente de primeira ordem do numerador é
\[
N_L'(0)=V_L'(0)V_R(0).
\]
Ambos os fatores foram avaliados numericamente em alta precisão.

## 3. Amostra no ramo fisicamente admissível

O verificador percorre os seguintes valores de \(t\), todos com
\(-1<x_*(t)<1\) e solução on-shell encontrada com \(0<\lambda_*=S_0/Q<1\):

| \(t\) | \(\cos\delta_*\) | \(\lambda_*\) | \(N_L'(0)\) |
|---:|---:|---:|---:|
| -2,00 | 0 | 0,0557738491 | -0,05654339096 |
| -1,80 | 0,0303030303 | 0,1687047208 | -0,37035603795 |
| -1,60 | 0,0769230769 | 0,2833146576 | -0,63103554018 |
| -1,50 | 0,1111111111 | 0,3442978861 | -0,66323644213 |
| -1,40 | 0,1578947368 | 0,4096014393 | -0,61133663162 |
| -1,30 | 0,2258064516 | 0,4811223573 | -0,47909892519 |
| -1,20 | 0,3333333333 | 0,5615605899 | -0,29019116183 |
| -1,10 | 0,5294117647 | 0,6551189558 | -0,09750543489 |
| -1,05 | 0,7037037037 | 0,7088905537 | -0,02816924218 |
| -1,02 | 0,8596491228 | 0,7441163808 | -0,00491232562 |
| -1,01 | 0,9252336449 | 0,7564352088 | -0,00126372252 |

Os valores reproduzem a Etapa 130 em \(t=-1{,}1\). Em toda a amostra,
\(N_L'(0)\) é real e negativo, sem mudança de sinal.

## 4. O limite especial \(t\to-1^-\)

A condição angular satisfaz
\[
\lim_{t\to-1^-}x_*(t)=1,\qquad
\lim_{t\to-1^-}\delta_*(t)=0.
\]
Ao mesmo tempo, \(c_1+c_2=1+t\to0\). Pela identidade já demonstrada
na Etapa 127, \(V_R(0)\) é proporcional a \(c_1+c_2\); portanto
\(V_R(0)\to0\), e consequentemente \(N_L'(0)\to0\) nesse limite.

Esse limite não fornece, porém, um ponto interior da família angular:
em \(t=-1\), a raiz cai no extremo \(\delta_*=0\), e não em
\(0<\delta_*<\pi\). A anulação observada de \(N_L'(0)\) é, nesta
parametrização, uma degeneração de fronteira acompanhada pela
anulação do outro vértice, não um exemplo estabelecido de cancelamento
transversal em uma raiz angular interior.

## 5. Interpretação e limites

**Resultado numérico:** em onze pontos do ramo admissível amostrado,
\(N_L'(0)\ne0\), sempre com o mesmo sinal. O caso da Etapa 130 é
reproduzido.

**Resultado algébrico:** o limite \(t\to-1^-\) leva a
\(\delta_*\to0\) e \(c_1+c_2\to0\); pela fórmula da Etapa 127,
\(V_R(0)\to0\).

**Não demonstrado:** que \(N_L'(0)\) seja não nulo em todo o ramo
admissível; a amostragem não exclui zeros isolados entre os pontos.
Também não foi obtida uma expressão fechada geral para \(N_L'(0)(t)\)
nem uma classificação global de suas raízes.

**Não concluído:** regularidade da amplitude total. Esta etapa permanece
restrita ao canal longitudinal.

## 6. Próxima questão matemática

Obter uma expressão simbólica ou uma representação algébrica certificável
para \(N_L'(0)(t)\), eliminar a variável on-shell \(S_0(t)\) e estudar
as raízes no intervalo admissível. Um certificado por intervalos ou
uma fatorização exata será necessário antes de transformar a evidência
numérica em afirmação global.
