# Etapa 65 — transições entre setores puros e mistos

## Escopo e benchmark

HEAD de `main` verificado antes do cálculo: `d1c89d3a63be197f1a9290287d8831f7778826b7`.

Benchmark mantido:
\[
c_1=\frac12,\quad c_2=1,\quad \Lambda_{\rm EFT}^4=100b,\quad Z=\frac9{10},
\]
\[
c_T^2=\frac{43}{45},\quad c_L^2=\frac{13}{15},\quad
p/k=\frac{\sqrt{1677}}{39}.
\]
As amplitudes são em unidades \(k^4/b\), com \(c=\cos\theta\). A polarização longitudinal é paralela ao momento físico de cada perna; a base transversal é \((\hat t,\hat z)\).

## Resultado computacional

Foram calculadas diretamente 12 transições, somando o vértice quártico de contato e os três canais de troca \(s,t,u\). Não foram inferidas por simetria.

| Inicial | Final | Resultado |
|---|---|---|
| \(TT_{zz}\) | \(TL_z\) | zero |
| \(TT_{zz}\) | \(TL_t\) | não nulo |
| \(TT_{yy}\) | \(TL_z\) | zero |
| \(TT_{yy}\) | \(TL_t\) | não nulo |
| \(TT_{zz}\) | \(LT_z\) | zero |
| \(TT_{zz}\) | \(LT_t\) | não nulo |
| \(TT_{yy}\) | \(LT_z\) | zero |
| \(TT_{yy}\) | \(LT_t\) | não nulo |
| \(LL\) | \(TL_z\) | zero |
| \(LL\) | \(TL_t\) | não nulo |
| \(LL\) | \(LT_z\) | zero |
| \(LL\) | \(LT_t\) | não nulo |

As expressões racionais completas, incluindo os fatores \(\sqrt{1-c^2}\) e \(\sqrt{1677}\), são impressas pelo verificador e podem ser reproduzidas sem amplitudes pré-calculadas.

## Interpretação limitada

A geometria coplanar produz uma seleção recorrente: transições envolvendo polarização transversal fora do plano \(z\) aparecem nulas nesses canais examinados, enquanto as componentes transversais no plano \(t\) geram amplitudes não nulas. Isso é uma propriedade da base e da configuração escolhidas, não uma regra geral para todos os ângulos, bases helicoidais ou estados simetrizados.

## Verificação e limites

O script foi executado com SymPy e terminou com código de saída zero. Os 12 elementos são resultados de amplitudes diretas no benchmark.

**Não está demonstrado nesta etapa:**
- reciprocidade de cada uma das 12 transições com o processo reverso e as polarizações transportadas;
- todas as entradas da matriz ordenada \(9\times9\);
- relações de Bose e paridade em toda a base;
- transformação para helicidades e projeção em ondas parciais;
- normalização final de fluxo/estados idênticos ou unitariedade.

A tentativa de automatizar alguns reversos na mesma execução excedeu o tempo de cálculo disponível. Por isso, não registramos reciprocidade para os novos elementos nesta etapa.

## Próxima etapa

Auditar cada reverso com convenções físicas de momento e polarização consistentes; em seguida completar a matriz de nove canais, impondo Bose apenas depois de verificar explicitamente as relações angulares.


## Correção posterior — auditoria cinemática da etapa 66

**As 12 amplitudes mistas desta etapa ficam invalidadas.** Nos estados TL e LT, os dois momentos espaciais foram construídos com módulos diferentes k e p. Para um estado de centro de massa de duas partículas, os momentos devem ser p e −p, com o mesmo módulo, ainda que as velocidades e energias individuais sejam diferentes. A lista de quatro pernas usada na etapa 65, portanto, não satisfazia conservação do momento espacial. O montador de diagramas não detectava essa inconsistência por conta própria.

Não usar os zeros, não zeros, nem relações inferidas desta etapa como elementos físicos da matriz. O recálculo com cinemática correta começa em modelo/correcao-cinematica-mistos-etapa66.md.
