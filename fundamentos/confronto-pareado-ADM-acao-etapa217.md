# Confronto pareado dos blocos não diretos ADM–ação — Etapa 217

## 1. Objetivo

A Etapa 216 localizou o resíduo no conjunto não direto. Aqui separamos esse conjunto em dois pares funcionais candidatos, sem pressupor equivalência:
- bloco de Lie do shift versus termo matéria–shift da ação;
- produtos da curvatura extrínseca versus termos gravitacionais \(A_{\rm grav}-\dot B\).

O vértice direto permanece como controle independente.

## 2. Comparação em unidades comuns

Todos os termos são convertidos para a fonte da equação tensorial:
\[
S_{\rm ação}=\frac{8\kappa}{a^3}
(A_{\rm dir}+A_{\rm shift}+A_{\rm grav}-\dot B).
\]
Definimos diferenças pareadas:
\[
\Delta_{\rm dir}=S_{\rm mat}-\frac{8\kappa}{a^3}A_{\rm dir},
\]
\[
\Delta_{\rm Lie}=S_{\rm Lie}-\frac{8\kappa}{a^3}A_{\rm shift},
\]
\[
\Delta_{\rm ext}=S_{\rm ext}
-\frac{8\kappa}{a^3}(A_{\rm grav}-\dot B),
\]
e
\[
\Delta_{\rm total}=\Delta_{\rm dir}+\Delta_{\rm Lie}+\Delta_{\rm ext}.
\]

A correspondência Lie↔matéria–shift e extrínseco↔gravitação é uma hipótese de organização dos termos, não uma identidade previamente assumida. A variação funcional pode misturar esses blocos por integrações por partes e uso das restrições.

## 3. Medidas reportadas

Para cada diferença são registrados:
- máximo absoluto no intervalo \([-3,3]\);
- instante do máximo;
- sinal nesse instante;
- razão pelo máximo absoluto da fonte geométrica total.

Também registramos as três diferenças simultaneamente no instante em que o resíduo total atinge seu máximo, para evitar somar picos que ocorrem em tempos distintos. Uma identidade de fechamento verifica que a soma pareada reproduz exatamente o resíduo total.

## 4. Verificações

O verificador reutiliza os kernels Fourier publicados na Etapa 214 e a derivada analítica \(\dot B\) validada na Etapa 215. Não introduz fatores de calibração nem ajusta os termos para reduzir o resíduo.

**Verificado:** fechamento algébrico do orçamento pareado e controle direto.

**Diagnóstico:** as diferenças pareadas quantificam em qual agrupamento está o resíduo numérico. Mesmo que uma diferença pareada seja não nula, isso não prova que o termo correspondente esteja errado: integrações por partes e restrições podem transferir contribuições entre agrupamentos.

**Em aberto:** demonstrar a identidade funcional entre a variação completa da ação e a equação ADM, incluindo todas as contribuições de fronteira, derivadas espaciais e convenções de índices. O resultado não é uma prova independente da ação cúbica.
