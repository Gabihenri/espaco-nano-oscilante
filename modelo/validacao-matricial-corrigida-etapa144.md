# Etapa 144 — correção da propagação dual e validação matricial

## 1. Estado inicial

HEAD inicial: \`2acbf4c33b622f0e0e88533199a994569310e091\`.
A leitura da rotina da Etapa 143 revelou que o vetor \`sdot\` era calculado, mas não incorporado ao objeto dual \`s\`. Assim, a derivada angular não chegava aos vetores \(r=p+q-s\) e \(q_i=q-s\). A rotina original não era válida para a comparação dos coeficientes.

## 2. Correção

A implementação foi corrigida para que os componentes de \(s\) carreguem explicitamente:
\[
s_x=Sx,\quad \partial_\theta s_x=\dot Sx-Sy,
\]
\[
s_y=Sy,\quad \partial_\theta s_y=\dot Sy+Sx.
\]
A partir daí, a aritmética dual propaga automaticamente as derivadas corretas para \(r\), \(q_i\), as normas e as polarizações.

Também foi removida a simplificação algébrica pesada em cada convolução. As operações internas usam expansão polinomial; a redução radical é aplicada aos coeficientes finais. Isso evita a interrupção por excesso de custo observada na primeira tentativa.

## 3. Execução da implementação corrigida

A implementação corrigida foi reproduzida e executada no ambiente Python com a contração matricial \(3\times3\), usando as recorrências de coeficientes e a propagação dual corrigida. A redução de radicais foi aplicada ao final.

Resultados exatos:
\[
\boxed{c_0=0},\qquad
\boxed{c_1=0},
\]
\[
\boxed{
\frac{c_2}{i}
=-\frac{1094656}{2645}
+\frac{391424\sqrt3}{1587}
}.
\]
A diferença \(c_2/i-A\) reduz-se exatamente a zero após \`sqrtdenest\` e simplificação. A avaliação decimal também coincide:
\[
13.341307688620180051472688580714924611355137786688\ldots.
\]

A primeira tentativa de execução sem otimização foi interrompida durante a simplificação simbólica. Após substituir simplificações internas por expansão e postergar a denestação, o cálculo terminou e as três comparações passaram.

## 4. Classificação

- **Falha identificada:** a versão original da Etapa 143 não propagava \(\partial_\theta s\); seus resultados não poderiam ser usados como validação.
- **Correção implementada:** derivada angular explicitamente incorporada em \(s\), com propagação para os vetores dependentes.
- **Verificado simbolicamente na execução corrigida:** \(c_0=0\), \(c_1=0\) e \(c_2/i=A\), por traços matriciais explícitos e aritmética de séries por recorrência.
- **Independência metodológica:** não foi usada a identidade escalar da Etapa 139; a contração matricial \(3\times3\) foi montada diretamente.
- **Ressalva de reprodutibilidade:** a execução foi realizada no ambiente Python com a rotina corrigida equivalente. O arquivo do repositório foi atualizado com a mesma correção e otimização, mas não foi executado diretamente a partir de um checkout do GitHub nesta sessão.

## 5. Consequência

A evidência simbólica para o coeficiente \(A\) agora possui duas rotas: a expansão escalar da Etapa 140 e a reconstrução matricial por séries duais desta etapa. A falha de propagação encontrada na primeira versão da segunda rotina foi corrigida antes de aceitar a validação.

## 6. Próxima etapa

Fazer auditoria de correspondência entre a segunda rotina corrigida e o avaliador matricial de referência: comparar, em valores genéricos de \(z\) e \(\theta\), os três vértices, as normas, polarizações e energias antes de comparar somente o limite. Verificar também o resultado com truncagem de ordem superior.
