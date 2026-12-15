# Etapa 141 — auditoria matricial independente do coeficiente A

## 1. Estado inicial

HEAD inicial confirmado em \`main\`: \`b997c86f2d6ac2569fc8157015d7214e33bb89b9\`.
Relidos o relatório e o verificador da Etapa 140 e o avaliador matricial da Etapa 133.

## 2. Segunda rota: contração matricial direta

A auditoria foi feita pelo avaliador matricial original:
\[
V_L=\sum_{i=1}^3\left[
2\operatorname{tr}(A_i)\operatorname{tr}(D_{jk})
+2t\operatorname{tr}(A_iD_{jk})\right],
\]
com matrizes \(3\times3\) explícitas. A derivada em \(\theta\) foi calculada diretamente por diferenciação numérica de alta precisão do avaliador matricial, sem usar a identidade escalar da Etapa 139.

Após importar o avaliador, a precisão foi elevada para 100 dígitos. Para cada \(\varepsilon\), calculou-se
\[
A(\varepsilon)=\operatorname{Re}\frac{V'_L(0;-1-\varepsilon)}{i\varepsilon}.
\]

## 3. Comparação com o valor exato proposto

O candidato da Etapa 140 é
\[
A_*=-\frac{1094656}{2645}+\frac{391424\sqrt3}{1587}
=\frac{256(7645\sqrt3-12828)}{7935}.
\]

A rota matricial direta produziu:

| \(\varepsilon\) | \(A(\varepsilon)\) |
|---:|---:|
| \(10^{-8}\) | 13.34130679035124310306826093590071949878… |
| \(10^{-12}\) | 13.34130768853035315186993216872732143892… |
| \(10^{-16}\) | 13.34130768862017106878272824599456208218… |
| \(10^{-20}\) | 13.34130768862018005057441958468145198431… |
| \(10^{-24}\) | 13.34130768862018005147259875381532126409… |
| \(10^{-30}\) | 13.34130768862018005147268858062509771175… |
| \(10^{-40}\) | 13.34130768862018005147268858071492461135… |

O erro em relação a \(A_*\) decresce aproximadamente como \(8.9826894\times10^{-7}\) em \(10^{-8}\), \(8.98269\times10^{-15}\) em \(10^{-16}\), e \(8.98269\times10^{-39}\) em \(10^{-40}\). Esse padrão é compatível com correção relativa de ordem \(\varepsilon\).

## 4. Forma algébrica e sinal

A simplificação é
\[
A_*=\frac{256(7645\sqrt3-12828)}{7935}>0,
\]
pois \(7645^2\cdot3=175338075 \) e, diretamente, \(7645\sqrt3>12828\) (ambos positivos e a comparação dos quadrados confirma a desigualdade).

Seu polinômio mínimo sobre \(\mathbb Q\) é
\[
39675X^2+32839680X-445186048=0.
\]
A expressão radical seleciona a raiz positiva.

## 5. Classificação e limite

- **Verificado por segunda rota numérica independente:** o avaliador matricial direto converge ao mesmo \(A_*\), até 40 casas decimais na escala \(\varepsilon=10^{-40}\).
- **Demonstrado algebricamente:** a reescrita de \(A_*\) na forma fatorada e seu polinômio mínimo decorrem da expressão radical proposta na Etapa 140.
- **Não realizado nesta etapa:** uma segunda derivação simbólica completa do coeficiente por expansão matricial. A expansão matricial direta é computacionalmente mais pesada e não foi concluída simbolicamente.
- **Consequência:** a evidência independente fortalece substancialmente \(A_*\), mas a prova simbólica primária continua sendo a derivação truncada da Etapa 140, ainda sujeita a auditoria de implementação.
- **Escopo:** resultado local para a família e parâmetros fixados; nada aqui prova sinal global de \(N'_L\), nem regularidade geral da amplitude.

## 6. Próxima etapa

Auditar o verificador da Etapa 140 em nível de implementação: conferir ordem de truncagem, derivação das normas e correspondência exata entre os vetores usados e as ondas do avaliador matricial. Buscar também uma prova curta da positividade de \(A_*\).
