# Etapa 86 — correção da fatoração e simplificação da amplitude LL→TL_t

## Motivação e correção

A etapa 85 afirmou que os polinômios (P_{10}) e (Q_6), conforme publicados na etapa 84, eram coprimos. A auditoria literal dos coeficientes publicados mostra que essa afirmação estava errada: o script da etapa 85 contém divergências de transcrição em dois coeficientes de (P_{10}). O cálculo desta etapa usa os coeficientes do documento da etapa 84, sem substituí-los pelos valores incorretos do verificador antigo.

## Fator comum exato

No corpo (K=\mathbb Q(\sqrt{1677})), a fatoração exata dá
\[
\gcd(P_{10},Q_6)=G_4(c),
\]
onde
\[
G_4(c)=
\left(c-\frac{19}{2}+\frac{10\sqrt{1677}}{39}\right)^3
\left(c-\frac{10\sqrt{1677}}{39}+\frac{19}{2}\right).
\]
Logo o máximo divisor comum tem grau quatro, não grau zero. A etapa 85 deve ser considerada substituída por esta auditoria.

Escrevendo
\[
P_{10}=G_4\,P_6,\qquad Q_6=G_4\,Q_2,
\]
os quocientes exatos têm graus 6 e 2, respectivamente. Suas formas mônicas são:
\[
\widehat P_6(c)=c^6+
\left(\frac{24239324}{22881375}-\frac{566957\sqrt{1677}}{33050875}\right)c^4
+\left(-\frac{1205757583}{297457875}
+\frac{19231028\sqrt{1677}}{2320171425}\right)c^2
+\frac{78698687\sqrt{1677}}{11600857125}
+\frac{618544736}{297457875},
\]
\[
\widehat Q_2(c)=
\left(c+\frac1{43}+\frac{40\sqrt{1677}}{1677}\right)
\left(c-\frac{40\sqrt{1677}}{1677}-\frac1{43}\right).
\]
Os fatores escalares líderes de (P_6) e (Q_2) permanecem incluídos na razão (P_6/Q_2); portanto, as formas mônicas acima descrevem a parte polinomial reduzida, não autorizam descartar a razão dos coeficientes líderes.

## Contagem de raízes após a redução

A contagem exata de raízes reais em ([-1,1]), no corpo algébrico (K), fornece:
\[
N_{[-1,1]}(G_4)=0,\qquad
N_{[-1,1]}(P_6)=0,\qquad
N_{[-1,1]}(Q_2)=0.
\]
Além disso, \(\gcd(P_6,Q_2)=1\). Assim, o fator comum não zera no intervalo físico e pode ser cancelado sem criar singularidade interna.

A amplitude reduzida é
\[
\mathcal M_t(c)=
\frac{32c}{236925\sqrt{1-c^2}}\frac{P_6(c)}{Q_2(c)}.
\]
Como os fatores reduzidos não se anulam em ([-1,1]), o único zero no intervalo aberto continua sendo (c=0). Não há polo interno proveniente do denominador reduzido.

## Limite colinear: o que foi e não foi resolvido

Nos extremos (c=\pm1), os fatores reduzidos (P_6) e (Q_2) são não nulos. Portanto, a redução algébrica não remove o fator explícito
\[
(1-c^2)^{-1/2}.
\]
A expressão ainda diverge nos limites colineares. Isso é uma propriedade da expressão reduzida nesta parametrização; não basta, por si só, para classificá-la como divergência física.

O próximo teste deve calcular a amplitude diretamente em componentes cartesianas e acompanhar o limite das polarizações e dos propagadores (s,t,u), antes de qualquer projeção angular ou interpretação física.

## Classificação

**Demonstrado por cálculo algébrico exato:** o par publicado (P_{10},Q_6) tem fator comum de grau quatro; a forma reduzida tem graus 6 e 2; o fator comum e os dois quocientes não têm raízes em ([-1,1]); a amplitude reduzida não tem polo interno polinomial e tem zero interior em (c=0).

**Correção explícita:** a coprimalidade alegada na etapa 85 estava incorreta devido a divergências entre o script e os coeficientes do documento da etapa 84.

**Em aberto:** natureza do limite colinear, regularidade física da base e interpretação dos propagadores. Nenhuma conclusão sobre unitariedade ou ondas parciais é feita.
