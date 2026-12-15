# Etapa 156 — comparação numérica na variável assinada

## Objetivo

Construir um avaliador independente de alta precisão para
\[
F(z)=\left.\frac{\partial V_L}{\partial\theta}\right|_{\theta=0}V_R(0),
\qquad u=z^2,
\]
e confrontá-lo com os 11 valores de referência registrados no avaliador matricial da Etapa 133. A continuação assinada
\[
y(z)=\frac{4z\sqrt{1+3z^2}}{1+7z^2}
\]
é usada para que a função tenha uma extensão bilateral analítica perto de zero.

## Implementação

Foi publicado `verificadores/comparacao_numerica_assinada_etapa156.py`. O script reimplementa a contração matricial com mpmath, diferencia o vértice esquerdo em \(\theta\), multiplica por \(V_R(0)\), compara os 11 pontos da Etapa 133 e calcula coeficientes de Taylor por diferenciação numérica de alta precisão.

A implementação foi reproduzida nesta sessão com 80 dígitos de precisão. O código publicado foi relido, mas não foi executado diretamente a partir de um checkout GitHub; portanto, a evidência de execução refere-se à reprodução independente do seu núcleo algorítmico.

## Comparação com a Etapa 133

Os 11 pontos de referência foram reproduzidos dentro da tolerância de \(3\times10^{-15}\). Exemplos:
- \(t=-1.5\): \(F=-0.6632364421285787371841598871\ldots\)
- \(t=-1.1\): \(F=-0.0975054348888947610\ldots\)
- \(t=-1.01\): \(F=-0.0012637225209197118839491458\ldots\)

A diferença no último algarismo exibido para alguns pontos decorre da precisão e do arredondamento das referências antigas; todos satisfazem a tolerância declarada.

## Paridade e expansão local

A avaliação bilateral verificou \(F(z)=F(-z)\) nos pontos positivos testados. A diferenciação em \(z=0\) produziu coeficientes ímpares numericamente nulos até ordem sete e:
\[
F(z)=c_4z^4+c_6z^6+c_8z^8+O(z^{10}),
\]
com
\[
c_0=0,\qquad c_2\approx 0,
\]
\[
c_4=-13.00344113016202424218948145525152309689308909\ldots,
\]
\[
c_6=37.12092286741205573945111579987521385494922519\ldots,
\]
\[
c_8=-50.38702734023984932863461557878601906818895160\ldots.
\]

Estes números são aproximações de alta precisão, não expressões algébricas exatas.

## Distinção importante

Os coeficientes acima pertencem ao produto \(F=V_L'(0)V_R(0)\). Não devem ser confundidos com coeficientes da derivada isolada \(V_L'(0)\), que é imaginária na convenção matricial usada. Assim, os candidatos PSLQ anteriores não são automaticamente candidatos para os coeficientes de \(F\); é necessário manter explícita a quantidade expandida em cada tabela.

## Classificação

- **Verificado numericamente:** reprodução dos 11 valores da Etapa 133 dentro da tolerância estabelecida.
- **Verificado numericamente:** paridade bilateral em amostras e anulação dos coeficientes ímpares até ordem sete na diferenciação de alta precisão.
- **Obtido numericamente:** \(c_4,c_6,c_8\) da expansão de \(F\).
- **Em aberto:** certificação simbólica/exata dos coeficientes e execução integral do verificador formal da Etapa 154.

## Próxima etapa

Usar estes coeficientes numéricos de \(F\) como alvos de reconhecimento algébrico, mas primeiro separar rigorosamente a expansão de \(V_L'\) daquela de \(V_L'V_R\). Em seguida, obter formas exatas e certificados por substituição na expressão algébrica.
