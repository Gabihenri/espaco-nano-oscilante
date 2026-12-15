# Etapa 137 — fatores do numerador na fronteira

## 1. Estado inicial

HEAD inicial confirmado em \`main\`: \`c5c7ad24d9be25310d6f4b2d7f3e2d61099a264f\`.
Relidos o relatório e o verificador da Etapa 136 e o avaliador de vértices da Etapa 133.

## 2. Estratégia

Com \(z=\sqrt{\varepsilon}\) e \(t=-1-z^2\), foram avaliados separadamente
\[
V'_L(0;z),\qquad V_R(0;z)
\]
usando as séries cinemáticas já verificadas e o avaliador dos vértices cúbicos. A precisão foi configurada depois da importação do módulo-base para evitar a sobrescrita identificada na Etapa 136.

## 3. Evidência para os termos dominantes

Os quocientes numéricos estabilizam:
\[
\frac{V'_L(0;z)}{i\varepsilon}
\longrightarrow
13.3413076886201800514726885807149\ldots,
\]
\[
\frac{V_R(0;z)}{i\varepsilon}
\longrightarrow
0.9746751543144194183146414616305\ldots.
\]

A avaliação em \(\varepsilon=10^{-40}\) reproduz os algarismos apresentados. Isso sustenta os candidatos
\[
V'_L(0)=iA\varepsilon+o(\varepsilon),\qquad
V_R(0)=iB\varepsilon+o(\varepsilon),
\]
com \(A,B>0\), e consequentemente
\[
N'_L(0)=V'_LV_R
=-AB\,\varepsilon^2+o(\varepsilon^2).
\]

O produto dos limites numéricos é
\[
-AB=-13.003441130162024242189481455\ldots,
\]
coincidindo com o candidato da Etapa 135.

## 4. Classificação

- **Verificado numericamente em alta precisão:** estabilização separada de \(V'_L/\varepsilon\) e \(V_R/\varepsilon\), até escala \(10^{-40}\).
- **Consistência interna:** produto dos dois coeficientes reproduz o coeficiente candidato de \(N'_L/\varepsilon^2\).
- **Ainda não demonstrado:** os limites \(A\) e \(B\) não foram derivados simbolicamente nem certificados por aritmética intervalar. Portanto, as expansões com \(o(\varepsilon)\) continuam conjecturais.
- **Sem conclusão:** sinal global em todo o intervalo e regularidade da amplitude total.

## 5. Próxima etapa

Derivar simbolicamente os limites \(A\) e \(B\) a partir dos vetores de momento e das polarizações normalizadas. Uma alternativa é expressar cada polarização por uma base local regular em \(z\), eliminar as raízes de normalização por identidades algébricas e só então expandir o vértice.
