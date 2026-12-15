# Etapa 109 — segundo zero de M1 e persistência da ordem cúbica

## 1. Questão

Na etapa 108, a amplitude completa no corte \(b=4/5\), \(c_L=1/\sqrt3\), \(q=\Lambda_{EFT}=Z=1\), com \(c_1=g_*(4/5)\) e \(c_2=-c_1+p\), apresentou
\[
M_1(p)=Ap^2+Bp.
\]
Além do zero ajustado \(p=0\), existe um segundo zero não trivial. Nesta etapa investigamos se esse segundo zero cancela apenas o termo linear ou produz outra supressão de ordem superior.

## 2. Segundo zero exato

A partir da expressão simbólica completa de \(M_1(p)\), o segundo zero é
\[
\boxed{
p_*=
\frac{-7102049903018285349
+93113590594547204800\sqrt3}
{23376442270682068725300}
}
\]
e numericamente
\[
p_*\approx0.00659533294659070238392921872859.
\]
O valor foi obtido resolvendo exatamente \(M_1(p)=0\), excluindo a raiz trivial \(p=0\).

## 3. Expansão da amplitude completa no segundo zero

Recalculamos a amplitude completa de árvore no ponto \(p=p_*\), incluindo contato, trocas \(s,t,u\), modos internos L/T e projeção transversal física. A expansão simbólica exata verifica
\[
M_0=M_1=M_2=M_4=M_6=0,
\]
enquanto
\[
M_3\ne0,\qquad M_5\ne0,\qquad M_7\ne0.
\]
Os valores numéricos são
\[
M_3\approx-4.17356484787964797235,
\]
\[
M_5\approx288.87411428824826746918,
\]
\[
M_7\approx-19273.2049732380946.
\]
Portanto,
\[
\boxed{
\mathcal M_t(s;p_*)=
M_3s^3+M_5s^5+M_7s^7+O(s^8),
\quad M_3\ne0.
}
\]
A supressão cúbica reaparece em um segundo ponto isolado da fatia, mas com coeficiente cúbico negativo. Não é uma nova família aberta de parâmetros.

## 4. Interpretação

O resultado altera a leitura da etapa 108 de forma importante. A perturbação genérica \(p\ne0\) restaura o termo linear, mas não é correto dizer que todo \(p\ne0\) o faz: há um segundo valor isolado \(p_*\) em que o coeficiente linear também se anula. A reconstrução completa mostra que, nesse ponto, os coeficientes constante e quadrático também são nulos, e o termo cúbico é o primeiro não nulo.

Assim, na fatia unidimensional escolhida, há pelo menos dois pontos com comportamento cúbico: \(p=0\) e \(p=p_*\). O primeiro pertence à família ajustada geral da etapa 106; o segundo é um cancelamento isolado específico de \(b=4/5\) e dos demais parâmetros fixados.

A paridade observada (coeficientes pares nulos) é compatível com a estrutura angular/projeção deste canal. A etapa não promove essa observação a um teorema para outras fatias ou canais.

## 5. Conclusão e limites

**Demonstrado simbolicamente nesta fatia:** a amplitude completa tem ordem cúbica também no segundo zero não trivial de \(M_1\), com \(M_3\ne0\). O ponto é isolado na variável \(p\) para os demais parâmetros fixos.

**Não demonstrado:** existência de uma superfície multidimensional de cancelamento, codimensão global, regularidade em ângulos finitos, extensão para outros canais, loops ou estabilidade física.

O resultado continua restrito à amplitude de árvore e a um canal transversal específico. Não demonstra unitariedade, estabilidade gravitacional completa, validade da EFT até o cutoff ou existência física de oscilações nanométricas.
