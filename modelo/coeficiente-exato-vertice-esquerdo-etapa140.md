# Etapa 140 — coeficiente exato do vértice longitudinal esquerdo

## 1. Estado inicial

HEAD inicial confirmado em \`main\`: \`2e4a4bad9921aa95295fc61578b001c49bab71f9\`.
Relidos os artefatos da Etapa 139, a fórmula do vértice matricial da Etapa 133 e o coeficiente \(B\) da Etapa 138.

## 2. Expansão local regular

Usamos \(z=\sqrt{\varepsilon}>0\), \(t=-1-z^2\), e as séries cinemáticas exatas da Etapa 136. Os dois módulos que aparecem nas normalizações das polarizações internas têm limites
\[
|r|_0=\frac{40\sqrt3-50}{23}>0,\qquad
|q-s|_0=\frac{73-40\sqrt3}{23}>0.
\]
Assim, os ramos positivos das raízes são analíticos em uma vizinhança de \(z=0\); não há singularidade de normalização na expansão usada.

A derivada em \(\theta\) é calculada antes da expansão, por números duais. A identidade escalar da Etapa 139 converte a contração matricial em produtos escalares. Cada operação é truncada somente depois de efetuar sua regra de produto/quociente, preservando todos os coeficientes até \(z^2\).

## 3. Cancelamentos e coeficiente

A expansão simbólica do vértice derivado resulta em
\[
V'_L(0;z)=i\left(0+0z+A z^2+O(z^3)\right),
\]
com os coeficientes constante e linear exatamente nulos. O coeficiente quadrático simplifica para
\[
\boxed{
A=-\frac{1094656}{2645}
+\frac{391424\sqrt3}{1587}
}.
\]
Numericamente,
\[
A=13.341307688620180051472688580714924611355137786688\ldots.
\]
Esse valor coincide com a extrapolação independente das Etapas 137 e 139.

Como \(z^2=\varepsilon\), obtemos
\[
V'_L(0)=iA\varepsilon+O(\varepsilon^{3/2}).
\]

## 4. Coeficiente do produto

Com o coeficiente exato \(B\) da Etapa 138,
\[
B=-\frac{2507036}{13225}
+\frac{290976\sqrt3}{2645},
\]
e \(V_R(0)=iB\varepsilon+O(\varepsilon^2)\), segue
\[
N'_L(0)=V'_L(0)V_R(0)
=-AB\varepsilon^2+O(\varepsilon^{5/2}).
\]
O coeficiente exato é
\[
\boxed{
-AB=-\frac{5591716745216}{34980125}
+\frac{1936869932032\sqrt3}{20988075}
}
\]
e numericamente
\[
-AB=-13.003441130162024242189481455251523096893089093476\ldots.
\]

## 5. Classificação

- **Demonstrado simbolicamente nesta parametrização:** cancelamentos dos termos \(z^0,z^1\) de \(V'_L\) e coeficiente \(A\), usando as séries exatas da cinemática, as polarizações normalizadas e a contração escalar.
- **Demonstrado algebricamente:** coeficiente \(B\), já obtido na Etapa 138.
- **Consequência:** a ordem quadrática de \(N'_L\) e seu coeficiente principal exato seguem pela multiplicação das duas expansões.
- **Ainda em aberto:** sinal global de \(N'_L\) fora da vizinhança da fronteira, comportamento de outros canais e regularidade da amplitude total. Este resultado é local e específico à família de parâmetros estudada.

## 6. Próxima etapa

Auditar a expansão simbólica por uma segunda rota: reconstruir o coeficiente \(A\) diretamente da expressão matricial, sem usar a identidade escalar, e comparar termo a termo. Em seguida, investigar se a expressão exata admite fatorização ou interpretação estrutural mais simples.
