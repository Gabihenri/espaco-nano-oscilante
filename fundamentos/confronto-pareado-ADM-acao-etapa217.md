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


## 5. Resultados da execução

CI \`49669230034\`: três testes concluídos com sucesso.

| Diferença pareada | 90°: máximo absoluto | Instante | 45°: máximo absoluto | Instante |
|---|---:|---:|---:|---:|
| Direto geométrico − direto da ação | \(5.08\times10^{-21}\) | −2.94 | \(1.69\times10^{-21}\) | −2.99 |
| Lie − matéria–shift | \(4.4583\times10^{-8}\) | −0.66 | \(4.5573\times10^{-8}\) | −0.41 |
| Extrínseco − gravitação da ação | \(1.5727\times10^{-7}\) | 0.19 | \(7.8578\times10^{-8}\) | −0.07 |
| Resíduo total | \(1.6892\times10^{-7}\) | 0.26 | \(5.0389\times10^{-8}\) | 0.10 |

Normalizados pelo máximo absoluto da fonte geométrica total, os picos pareados são:
- 90°: Lie–shift \(0.2587\%\); extrínseco–gravitação \(0.9126\%\); resíduo total \(0.9802\%\).
- 45°: Lie–shift \(0.5289\%\); extrínseco–gravitação \(0.9119\%\); resíduo total \(0.5848\%\).

No instante do pico do resíduo total:
- 90°, \(t=0.26\): \(\Delta_{\rm Lie}=-1.3995\times10^{-8}\), \(\Delta_{\rm ext}=-1.5492\times10^{-7}\), soma \(-1.6892\times10^{-7}\).
- 45°, \(t=0.10\): \(\Delta_{\rm Lie}=-2.1919\times10^{-8}\), \(\Delta_{\rm ext}=+7.2308\times10^{-8}\), soma \(+5.0389\times10^{-8}\).

Fechamento da soma pareada: erro absoluto \(3.52\times10^{-21}\) (90°) e \(2.15\times10^{-21}\) (45°). O controle direto permanece em precisão de máquina.

## 6. Interpretação

O agrupamento extrínseco–gravitação apresenta picos próximos de \(0.912\%\) nas duas geometrias, enquanto o pareamento Lie–matéria–shift também deixa diferenças não nulas. Isso localiza quantitativamente os dois agrupamentos, mas **não prova** que a correspondência individual proposta seja a correspondência correta após integrações por partes. Em 45°, os dois resíduos pareados têm sinais opostos no pico total e parcialmente se cancelam; em 90°, reforçam-se.

Portanto, não há ainda identificação de um único termo errado. O próximo passo deve derivar a variação funcional em uma base comum de kernels independentes, explicitando a integração por partes antes de agrupar os termos.
