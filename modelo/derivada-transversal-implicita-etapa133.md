# Etapa 133 — derivada on-shell transversal sem resolver a curva numericamente

## 1. Estado inicial

HEAD inicial da branch \`main\`: \`9e1de674ae0ba4df07793d4be82f67def4b8db28\`.
Relidos o relatório e os verificadores das Etapas 131 e 132.

## 2. Derivada implícita da condição de energia

Na coordenada transversal da Etapa 130,
\[
\mathbf s(\theta)=S(\theta)
(\cos(\delta_*+\theta),\sin(\delta_*+\theta)).
\]
No ponto \(\theta=0\), escreva \(x=\cos\delta_*\), \(y=\sin\delta_*>0\),
\[
R_0=|\mathbf p+(Q-S_0)\hat{\mathbf q}|.
\]
A conservação é
\[
bR(\theta)+aS(\theta)=a(P+Q).
\]
Diferenciando em \(\theta=0\), obtém-se
\[
R'(0)=\frac{-(Q-S_0-Px)S'_0-PS_0y}{R_0},
\]
e portanto
\[
\boxed{
S'_0=
\frac{bPS_0y}
{aR_0-b(Q-S_0-Px)}.
}
\]
Para os parâmetros fixados, \(a=1/\sqrt3\), \(b=4/5\), \(P=1\),
\(Q=7/10\), a própria conservação fornece
\[
R_0=\frac{17-10S_0}{8\sqrt3}.
\]
Assim \(S'_0(t)\) é uma expressão radical explícita quando se insere
\(x(t)\) e \(S_0(t)\) da Etapa 132. Não é mais necessário resolver
numericamente a equação de energia em cada deslocamento angular.

## 3. Redução da derivada dos vértices

Para calcular a derivada transversal, basta usar a curva tangente
\[
S_{\rm tan}(\theta)=S_0+S'_0\theta.
\]
Ela tem o mesmo valor e a mesma primeira derivada que a solução on-shell
exata em \(\theta=0\). Logo, para qualquer função diferenciável dos
momentos e polarizações, sua derivada em zero coincide com a derivada
on-shell. O verificador constrói os vértices cúbicos diretamente com
essa curva tangente e calcula
\[
N_L'(0)=V_L'(0)V_R(0),
\]
pois \(V_L(0)=0\).

Esta é uma representação computacional explícita da derivada em função
de \(t\), \(S_0(t)\) e \(S'_0(t)\). A expansão simbólica totalmente
simplificada em uma única fração algébrica de \(t\) e
\(\sqrt{-51t^2-160t-84}\) ainda não foi obtida.

## 4. Conferência numérica

A nova implementação sem busca de raiz angular/on-shell reproduz os
onze valores da Etapa 131:

| \(t\) | \(S'_0\) | \(N_L'(0)\) |
|---:|---:|---:|
| -2,00 | 0,1912644599 | -0,0565433909649551 |
| -1,80 | 0,4334793940 | -0,370356037953001 |
| -1,60 | 0,5533022875 | -0,631035540176313 |
| -1,50 | 0,5813344239 | -0,663236442128579 |
| -1,40 | 0,5889852652 | -0,611336631618485 |
| -1,30 | 0,5729784420 | -0,479098925185504 |
| -1,20 | 0,5241232172 | -0,290191161828384 |
| -1,10 | 0,4162850934 | -0,0975054348888949 |
| -1,05 | 0,3128630525 | -0,0281692421774937 |
| -1,02 | 0,2055455038 | -0,00491232562146792 |
| -1,01 | 0,1472421091 | -0,00126372252091971 |

A concordância com a Etapa 131 serve como teste independente da fórmula
para \(S'_0\) e da substituição pela curva tangente.

## 5. Conclusões e limites

**Derivado analiticamente:** fórmula fechada para a derivada \(S'_0\)
da condição on-shell.

**Verificado numericamente:** a implementação tangente reproduz a
amostra de \(N_L'(0)\) da Etapa 131 sem resolver novamente a equação
de energia em cada avaliação angular.

**Ainda não demonstrado:** uma fatorização global de \(N_L'(0)(t)\) ou
a ausência de zeros interiores. A avaliação dos vértices continua
sendo feita numericamente em alta precisão, embora agora com dados
on-shell e derivada radial explícitos.

**Escopo:** somente o canal longitudinal. Nenhuma conclusão sobre a
amplitude total.

## 6. Próxima etapa

Usar a representação explícita obtida para extrair os fatores
dependentes de \(t\) e da raiz quadrada, reduzir a expressão de
\(N_L'(0)\) a uma forma algébrica menor e então aplicar análise de
sinal ou aritmética intervalar no intervalo físico.
