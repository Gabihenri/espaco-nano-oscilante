# Projeção TT dos canais ressonantes de Fourier — Etapa 237

## 1. Escopo e convenção geométrica

As Etapas 235–236 classificaram os canais pelo fechamento vetorial. Aqui avaliamos a contração tensorial do slot \(\mathbf s\) que aparece no kernel lapse–shift:
\[
C_{\mathbf g\mathbf s}=e_{ij}(\mathbf g)s_i s_j.
\]
Mantemos o setor planar de modos escalares \(\mathbf p,\mathbf q\in\mathbb R^2\), embutido em três dimensões, como nas etapas ADM anteriores. Para \(\mathbf g\ne0\), definimos
\[
\hat{\mathbf n}=\frac{(g_x,g_y,0)}{|\mathbf g|},\quad
\hat{\mathbf u}=\frac{(-g_y,g_x,0)}{|\mathbf g|},\quad
\hat{\mathbf v}=(0,0,1).
\]
Uma base TT ortonormal é
\[
e^+_{ij}=\frac{u_i u_j-v_i v_j}{\sqrt2},\qquad
e^\times_{ij}=\frac{u_i v_j+v_i u_j}{\sqrt2}.
\]
Ambos satisfazem transversalidade e traço nulo, com \(e^A_{ij}e^B_{ij}=\delta^{AB}\).

## 2. Contração exata

Como \(\mathbf s=(s_x,s_y,0)\), segue que
\[
e^\times_{ij}s_i s_j=0,
\]
e
\[
\boxed{
C^+_{\mathbf g\mathbf s}
=\frac{(g_xs_y-g_ys_x)^2}
{\sqrt2(g_x^2+g_y^2)}.
}
\]
O verificador calcula exatamente o coeficiente racional que multiplica \(1/\sqrt2\). Portanto, para saída não nula, a projeção TT do slot é não nula se e somente se \(\mathbf s\) não for paralelo a \(\mathbf g\). O sinal da polarização cruzada é zero para vetores escalares confinados ao plano.

## 3. Canais genéricos 90° e 45°

Para os dois ordenamentos genéricos, os slots são \(-\mathbf p,-\mathbf q\) ou \(-\mathbf q,-\mathbf p\). A contração depende do segundo slot, mas ambos os valores coincidem:
\[
C^+_{\mathbf g,\mathbf p}
=C^+_{\mathbf g,\mathbf q}
=\frac{[\mathbf p\times\mathbf q]^2}
{\sqrt2|\mathbf p+\mathbf q|^2}.
\]
Para os vetores inteiros de controle das etapas anteriores:

| Geometria | \(\mathbf p\) | \(\mathbf q\) | Coeficiente racional de \(1/\sqrt2\) |
|---|---|---|---:|
| 90° | (2,0) | (0,1) | \(4/5\) |
| 45° | (2,0) | (1,1) | \(2/5\) |

Os dois ordenamentos são TT-ativos em ambas as geometrias. Isso não torna seus kernels completos iguais: o coeficiente \(B\) continua contendo \(\alpha_{\mathbf r}\chi_{\mathbf s}\), e a troca dos slots pode alterar os fatores dinâmicos.

## 4. Canais ressonantes adicionais

- \(\mathbf q=-3\mathbf p\) e \(\mathbf p=-3\mathbf q\): todos os vetores são colineares com a saída; os três canais ordenados por saída têm \(C^+=0\).
- \(\mathbf p=\mathbf q\): a saída é paralela ao único modo independente; o canal único tem \(C^+=0\).
- Uma entrada nula: os canais contêm apenas o modo zero e o modo paralelo à saída; todas as contrações são nulas.
- \(\mathbf p=-\mathbf q\): a saída é zero. A base TT definida pela direção de \(\mathbf g\) não existe; não atribuímos valor zero por continuidade nem usamos o projetor não homogêneo. Esse setor homogêneo exige uma prescrição independente.

Logo, as multiplicidades extras das ressonâncias diagonais encontradas na Etapa 236 são cinematicamente permitidas, mas TT-nulas neste setor planar.

## 5. Relação com os núcleos anteriores

Na Etapa 231, o coeficiente do canal de shift foi escrito como
\[
B_{\mathbf g\mathbf r\mathbf s}
=-\frac{a}{4\kappa}
C_{\mathbf g\mathbf s}\alpha_{\mathbf r}\chi_{\mathbf s}.
\]
A Etapa 237 verifica somente a contração geométrica \(C\). Não avalia nem simetriza \(\alpha_{\mathbf r}\chi_{\mathbf s}\), não altera a soma ordenada e não introduz fator de multiplicidade.

A projeção TT da tensão escalar direta na Etapa 203 também usa o projetor na saída \(\mathbf g\), não nos modos pais. O presente resultado é compatível com essa regra, mas não substitui a reconstrução completa da fonte ADM.

## 6. Verificação

O verificador usa aritmética racional exata para o coeficiente de \(1/\sqrt2\) e testa:
- duas ordenações nas geometrias 90° e 45°;
- polarização cruzada nula para vetores no plano;
- anulação TT das ressonâncias \(q=-3p\) e \(p=-3q\);
- coincidência \(p=q\);
- entrada homogênea;
- rejeição explícita da saída zero;
- condição de não anulação para modos não colineares.

## 7. Classificação

**Demonstrado no setor planar embutido em 3D:** fórmula exata da contração TT, atividade dos dois canais genéricos 90°/45°, anulação das ressonâncias diagonais colineares, anulação da polarização cruzada para modos escalares planares.

**Em aberto:** projeção para vetores gerais 3D; prescrição do modo tensorial zero; avaliação da soma completa com kernels dinâmicos e normalização de Fourier; equivalência da fonte ADM com a fonte variacional total; compatibilidade FLRW global.

## 8. Reprodução

Executar `python verificadores/projecao-TT-canais-fourier-etapa237.py`.
