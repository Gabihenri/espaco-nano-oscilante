# Etapa 142 — auditoria de regularidade, cinemática e truncagem

## 1. Estado inicial

HEAD inicial confirmado em \`main\`: \`a091aadf7d16fae61c368acbea22f10292ff9a95\`.
Foram relidos os verificadores das Etapas 140, 141 e 133.

## 2. Regularidade da curva e das normas

Com \(z=\sqrt{\varepsilon}>0\), \(t=-1-z^2\), as expressões da Etapa 140 satisfazem:
\[
x(0)=1,\qquad \lim_{z\to0^+}\frac{y}{z}=4,
\]
\[
S(0)=\frac{40\sqrt3}{23}-\frac{569}{230},\qquad
R(0)=\frac{40\sqrt3-50}{23}.
\]
O denominador da derivada implícita tem limite
\[
\lim_{z\to0^+}\left[aR-b(Q-S-x)\right]
=\frac{2\sqrt3}{3}>0.
\]
Além disso,
\[
\lim_{z\to0^+}\frac{\dot S}{z}
=\frac{192}{23}-\frac{2276\sqrt3}{575}.
\]
Logo \(\dot S=O(z)\) e a derivada radial é regular na fronteira.

Os limites das duas normas usadas na normalização são
\[
|r|_0=\frac{40\sqrt3-50}{23}>0,\qquad
|q-s|_0=\frac{73-40\sqrt3}{23}>0.
\]
A primeira desigualdade equivale a \(3\cdot40^2>50^2\); a segunda, a \(73^2>3\cdot40^2\). Assim, as raízes positivas escolhidas para as normas são analíticas localmente em \(z\).

## 3. Auditoria das regras duais

Para um vetor \(v(z,\theta)\) e \(n=\|v\|\), em qualquer ponto onde \(n>0\),
\[
\partial_\theta n=\frac{v\cdot\partial_\theta v}{n},
\qquad
\partial_\theta\left(\frac{v}{n}\right)
=\frac{\partial_\theta v}{n}
-\frac{v\,\partial_\theta n}{n^2}.
\]
Essas são exatamente as regras implementadas por \`norm\` e \`divide_vector\` no verificador da Etapa 140.

A auditoria também confirma os vetores cinemáticos usados:
\[
r=p+q-s,\qquad q_i=q-s,
\]
e, portanto, o fechamento do momento:
\[
p+(-r)+q_i=0.
\]
As energias da tripla esquerda,
\[
aP,\quad -b|r|,\quad b|r|-aP,
\]
somam zero identicamente. A polarização \(e_{mr}\) é unitária e perpendicular a \(m_r=-r\); \(e_i=q_i/|q_i|\) é unitária. A polarização externa \(e_p=(-1,0)\) também tem norma unitária.

## 4. Ordem de truncagem

O operador \`tr(e,4)\` conserva os termos de \(z^0,z^1,z^2,z^3\). O alvo é o coeficiente \(z^2\).

Como os termos constantes das duas normas e do denominador radial são estritamente positivos, inversos e raízes são operações regulares no anel local de séries. Soma, produto, inversão e composição por raiz quadrada, quando o termo constante é positivo, não fazem coeficientes de ordem \(z^4\) ou superior retroagirem sobre coeficientes de ordem \(z^0,z^1,z^2\). A diferenciação em \(\theta\) é representada pelo segundo componente dual e aplica as regras de produto e quociente antes da truncagem.

Portanto, truncar cada operação em \(O(z^4)\) é suficiente para determinar corretamente os coeficientes até \(z^2\), desde que cada operação seja realizada com as fórmulas duais corretas. O novo verificador documenta e testa as condições algébricas que sustentam esse argumento.

## 5. Resultado da auditoria e ressalva

- **Confirmado simbolicamente:** regularidade dos denominadores e das normas na fronteira; fechamento de momento e energia; regras diferenciais usadas para norma e vetor normalizado.
- **Justificado formalmente:** truncagem em \(O(z^4)\) preserva os coeficientes até \(z^2\), dadas as condições de não anulação verificadas.
- **Não equivale a uma prova independente do coeficiente \(A\):** esta etapa audita a estrutura e as condições da implementação da Etapa 140. A identidade \(c_2=A\) continua dependendo da execução simbólica integral daquele verificador.
- **Ponto residual:** a polarização \(e_p=(-1,0)\) foi mantida como definida no avaliador de referência; esta auditoria não altera convenções de gauge nem redefine o modelo.

## 6. Próxima etapa

Executar uma auditoria cruzada integral da derivação simbólica: implementar uma segunda rotina de séries duais, com ordem de truncagem configurável, e comparar separadamente \(c_0,c_1,c_2\) com a rotina da Etapa 140. Não aceitar apenas a coincidência do coeficiente final.
