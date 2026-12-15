# Etapa 96 — testes exatos em pontos das superfícies excepcionais

## Objetivo

A etapa 95 encontrou um limite transversal nulo em um ponto da superfície
\[
\mathcal B=2c_1(c_L^2+1)+c_2(3-c_L^2)=0.
\]
Esta etapa testa se o comportamento persiste em outros pontos e também inclui um ponto da superfície (c_1+c_2=0).

## Método

Para cada ponto racional, o verificador importa o gerador de vértices da etapa 54, monta a amplitude de árvore completa (contato quártico e trocas (s,t,u), com modos internos longitudinais e transversais), mantém aberta a polarização de saída e calcula
\[
\mathcal M_t=-s\mathcal M_x+c\mathcal M_y,
\qquad
\lim_{c\to1^-}\frac{\mathcal M_t}{s}.
\]
Um limite finito para (\mathcal M_t/s) implica (\mathcal M_t=O(s)) e, portanto, (\lim\mathcal M_t=0).

## Resultados exatos

| Superfície | (c_L) | (c_T) | (c_1) | (c_2) | (\lim \mathcal M_t/s) |
|---|---:|---:|---:|---:|---:|
| (mathcal B=0) | (1/2) | (3/4) | (1) | (-10/11) | (-450292/378125) |
| (mathcal B=0) | (2/3) | (1) | (1) | (-26/23) | (-1329536/991875) |
| (mathcal B=0) | (1/3) | (2/3) | (1) | (-10/13) | (12224/78975) |
| (c_1+c_2=0) | (1/2) | (3/4) | (1) | (-1) | (-58472/90625) |

Todos os quatro resultados são racionais exatos. Em cada ponto, (\mathcal M_t/s) tem limite finito, logo (\mathcal M_t\to0).

## Conclusão delimitada

**Demonstrado por cálculo exato nos quatro pontos:** o limite da amplitude transversal física completa é zero.

**Evidência adicional:** o resultado da etapa 95 não é isolado no ponto original; aparece em três pontos distintos de (mathcal B=0) e em um ponto de (c_1+c_2=0).

**Ainda não demonstrado:** uma fórmula uniforme para (\lim \mathcal M_t/s) em função dos parâmetros, nem que o limite seja zero em todos os pontos regulares das duas superfícies. A conclusão geral permanece aberta.

Os pontos testados são benchmarks algébricos; não se infere estabilidade gravitacional nem admissibilidade cosmológica.

## Verificador

`verificadores/verificar_pontos_excepcionais_etapa96.py` importa o gerador original e testa os quatro coeficientes exatos. A publicação do script não equivale à confirmação de execução literal a partir do clone do repositório.
