# Etapa 177 — integração isolada do DAG com a cinemática

## Objetivo

Avaliar se o motor independente da Etapa 175, ampliado na Etapa 176, reproduz os jatos cinemáticos canônicos da Etapa 152. O cálculo físico original permanece intacto.

## Expressões cobertas

Em (u=z^2), são reconstruídas no DAG:
- (x(u)=(1-u)/(1+7u));
- (ar y(u)=4\sqrt{1+3u}/(1+7u));
- (S_0(u)), usando o radicando (25+58u-51u^2);
- (R_0(u)=(17-10S_0)/(8\sqrt3));
- (D(u)=R_0/\sqrt3-(4/5)(7/10-S_0-x));
- (overline{\dot S}(u)=(4/5)S_0\bar y/D).

## Critério de aprovação

O workflow compara, coeficiente a coeficiente e por simplificação simbólica exata, os jatos DAG com os objetos do verificador canônico da Etapa 152, até ordem (u^6). Também confere (D(0)=2\sqrt3/3\ne0) e o termo constante de (overline{\dot S}).

## Limites

A validação, se aprovada, cobre somente a cinemática escalar indicada. Não valida polarizações, derivadas angulares, vértices (V_L,V_R), coeficientes físicos (c_4,c_6,c_8), nem desempenho. O DAG não deve ainda substituir o motor canônico no cálculo do vértice.
