# Etapa 175 — protótipo independente de coeficientes preguiçosos

## Objetivo

Evitar o monkey-patching global de `Jet`. O protótipo implementa uma árvore de expressões própria (`Expr`) e uma série truncada (`LazyJet`). As operações constroem nós imutáveis; a conversão para SymPy ocorre apenas em `materialize()`, usando operações canônicas normais.

## Testes incluídos

1. Soma e convolução truncada comparadas coeficiente a coeficiente com o motor original da Etapa 151.
2. Produto de séries pares/ímpares, com (u=z^2), comparado com a álgebra de referência.
3. Regra do produto para um dual cujo valor e derivada são jatos pares/ímpares, comparada exatamente com a referência.

O código não modifica `Jet`, `PJet`, `Dual` nem estado global.

## Limites

O protótipo ainda não implementa inverso, divisão, raiz formal, derivada angular ou os operadores matriciais. Também não mede desempenho nem é usado no cálculo físico. A passagem dos testes valida somente as identidades algébricas explicitamente testadas.

## Próximo critério

Se a execução passar, a próxima etapa deve ampliar a cobertura para inverso/raiz e integração com a cinemática, ainda sem ativar o DAG na construção física. Só após equivalência exata em todos esses pontos será razoável fazer benchmark de desempenho.
