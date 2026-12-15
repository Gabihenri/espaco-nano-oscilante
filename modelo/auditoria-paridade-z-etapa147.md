# Etapa 147 — auditoria da paridade na variável z

## Pergunta

Os coeficientes ímpares observados como nulos na Etapa 146 decorrem de uma simetria exata sob (z\mapsto-z)?

## Identidade algébrica

Defina (u=z^2) e mantenha (t=-1-z^2=-1-u). Da relação cinemática
\[
x=-\frac{t+2}{7t+6}
\]
segue
\[
x=\frac{1-u}{1+7u}.
\]
Consequentemente,
\[
1-x^2
=\frac{16u(1+3u)}{(1+7u)^2}.
\]
Na ramificação física (z>0),
\[
\boxed{y=\sqrt{1-x^2}
=\frac{4z\sqrt{1+3z^2}}{1+7z^2}.}
\]

Essa identidade é exata. Ela mostra que, embora (t) e (x) dependam apenas de (z^2), (y) possui um fator linear em (z). Além disso, a inclinação tangente usada na construção contém (y):
\[
\dot S=\frac{bPS_0y}{aR_0-b(Q-S_0-x)}.
\]
Logo, a derivada angular não pode ser declarada função apenas de (z^2) sem demonstrar cancelamentos adicionais.

## Reprodução numérica

O verificador publicado refaz a avaliação matricial (3\times3), diferencia em \(\theta\) e calcula a expansão numérica em (z=0), a 80 dígitos. A execução reproduz:
\[
c_0\simeq0,\quad c_1\simeq0,\quad c_2=iA,
\]
\[
c_3\simeq0,\quad
c_4\simeq-89.8268996033472627103640165533524\,i,
\]
\[
c_5\simeq0,\quad
c_6\simeq590.850722764921147556813111782462\,i.
\]
Os valores ímpares são compatíveis com zero na precisão numérica empregada. Isso não demonstra que sejam exatamente nulos.

## Conclusão e classificação

- **Demonstrado algebricamente:** a expressão de (y(z)) acima, na ramificação (z>0).
- **Demonstrado por inspeção estrutural:** a dependência somente em (z^2) de (t) e (x), isoladamente, não prova paridade da função completa, pois (y) e (dot S) dependem de (z).
- **Verificado numericamente:** os coeficientes ímpares até (z^5) permanecem compatíveis com zero a 80 dígitos na rotina matricial.
- **Em aberto:** identificar uma identidade que force os cancelamentos ímpares, ou encontrar o primeiro coeficiente ímpar não nulo em ordem superior.
- **Não demonstrado nesta etapa:** paridade exata da derivada angular; fórmulas simbólicas exatas para (c_4) e (c_6).

## Próxima etapa

Reescrever a avaliação em termos de (z) separando explicitamente as partes pares e ímpares de cada vetor, energia e polarização. A seguir, testar simbolicamente se a contração matricial cancela a parte ímpar. Não impor paridade como hipótese.
