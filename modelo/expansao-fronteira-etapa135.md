# Etapa 135 — expansão de fronteira em \(t=-1\)

## 1. Estado inicial

HEAD inicial confirmado em \`main\`: \`c3d202b7f71a5344f88c49d898e697266c8c0ab3\`.
Relidos o relatório e o verificador da Etapa 134, além do avaliador-base da Etapa 133.

Defina \(\varepsilon=-(t+1)>0\), isto é, \(t=-1-\varepsilon\), e considere \(\varepsilon\to0^+\).

## 2. Expansão da geometria on-shell

Da expressão fechada de \(x(t)=\cos\delta_*\),
\[
x(-1-\varepsilon)=\frac{1-\varepsilon}{1-7\varepsilon}
=1+6\varepsilon+42\varepsilon^2+O(\varepsilon^3).
\]
A expressão acima requer atenção ao sinal: no ramo físico usado no código, a forma correta é
\[
x(-1-\varepsilon)=\frac{1-\varepsilon}{1+7\varepsilon}
=1-8\varepsilon+56\varepsilon^2+O(\varepsilon^3).
\]
Consequentemente,
\[
\sin\delta_*=4\sqrt{\varepsilon}+O(\varepsilon^{3/2}).
\]

A substituição \(t=-1\) na fórmula radical da Etapa 132 dá
\[
\boxed{S_*=\lim_{\varepsilon\to0^+}S_0(-1-\varepsilon)
=\frac{400\sqrt3-569}{230}}
\]
e numericamente \(S_*=0.5383492305545692061\ldots\).

A fórmula implícita da Etapa 133 fornece
\[
\boxed{
S'_0(-1-\varepsilon)
=\frac{8\sqrt3}{5}S_*\sqrt{\varepsilon}
+O(\varepsilon^{3/2})
}
\]
com coeficiente \(1.4919171512578004868\ldots\).

## 3. Escala do numerador longitudinal

Usando o avaliador de vértices da Etapa 133, agora em precisão de 90 dígitos, calculamos
\[
C(\varepsilon)=
\frac{N_L'(-1-\varepsilon)}{\varepsilon^2}.
\]
A sequência numérica estabiliza em
\[
\boxed{
C_*=-13.003441130162024242189481455\ldots
}
\]
e, portanto, os dados sustentam a conjectura assintótica
\[
\boxed{
N_L'(-1-\varepsilon)
=C_*\varepsilon^2+o(\varepsilon^2).
}
\]

A convergência numérica foi testada até \(\varepsilon=10^{-35}\). O script registra os valores e compara a estabilidade entre escalas.

## 4. Correção de sinal importante

A expansão de \(x\) deve ser obtida diretamente da definição
\(x=-(t+2)/(7t+6)\). Com \(t=-1-\varepsilon\),
\[
x=\frac{1-\varepsilon}{1+7\varepsilon},
\]
não \((1-\varepsilon)/(1-7\varepsilon)\). A forma incorreta foi identificada durante a redação e não é usada nos cálculos do verificador.

## 5. Classificação e limites

- **Exato:** limite \(S_*\) obtido por substituição na expressão radical.
- **Derivado por expansão:** comportamento \(\sin\delta_*\sim4\sqrt\varepsilon\) e \(S'_0\sim(8\sqrt3/5)S_*\sqrt\varepsilon\).
- **Conjectura numérica de alta precisão:** coeficiente \(C_*\) e ordem quadrática de \(N_L'\).
- **Ainda não demonstrado:** expansão simbólica dos vértices que prove \(C_*\) e o resto \(o(\varepsilon^2)\); sinal global no intervalo interior.
- **Escopo:** canal longitudinal; nada aqui estabelece regularidade da amplitude total.

## 6. Próximo passo

Obter uma expansão simbólica dos vértices em \(\sqrt\varepsilon\), mantendo as polarizações e normalizações consistentes, para identificar \(C_*\) em forma exata ou como expressão algébrica verificável. Depois, separar o problema de sinal interior da análise da fronteira.
