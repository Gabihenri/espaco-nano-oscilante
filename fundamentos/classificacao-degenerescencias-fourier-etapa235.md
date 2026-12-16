# Classificação de degenerescências na soma de Fourier — Etapa 235

## 1. Objetivo

A Etapa 234 contou quatro canais ordenados para duas tríades genéricas. Aqui removemos rótulos artificiais de modos coincidentes e verificamos quando essa contagem muda. A enumeração usa conjuntos de vetores físicos, não listas com entradas repetidas.

## 2. Regra de enumeração

Para vetores de entrada p e q, definimos o conjunto de modos escalares
\[
\mathcal S(p,q)=\{p,-p,q,-q\}_{\rm distintos}.
\]
Para cada saída tensorial \(g=\pm(p+q)\), os canais são
\[
\mathcal C_g=\{(r,s)\in\mathcal S\times\mathcal S:
g+r+s=0\}.
\]
A ordem importa: (r,s) e (s,r) são canais distintos quando r≠s, pois o kernel de lapse–shift não é simétrico em geral.

## 3. Regime genérico

Nas geometrias de 90° e 45° da Etapa 214, p e q são não nulos, não coincidentes e não opostos. A enumeração exata dá dois pares ordenados para cada saída g, totalizando quatro canais na soma sobre g=±(p+q).

Esta contagem depende também da ausência de relações ressonantes adicionais entre p e q. A condição de não colinearidade usada nos exemplos garante isso, mas não é uma condição necessária para todo par de vetores.

## 4. Ressonância colinear: q=-3p

A contagem quatro não é uma identidade para todo par distinto. Para q=-3p, com p não nulo, a saída p+q=-2p e o fechamento para g=-2p admite três pares ordenados:
\[
(p,p),\quad(-p,3p),\quad(3p,-p).
\]
A saída conjugada tem os três canais conjugados. Há seis canais na soma dos dois sinais de g.

Esse exemplo mostra que relações lineares especiais entre os vetores podem criar canais adicionais, inclusive com dois slots iguais. A hipótese “p e q distintos” não basta para garantir a contagem genérica.

## 5. Coincidências e modo zero

- **p=q:** o conjunto de modos tem apenas dois elementos físicos, {p,-p}; há um canal para cada saída não nula, não dois.
- **p=-q:** p+q=0; a saída tensorial é o modo zero e os dois ordenamentos do par (p,-p) aparecem na mesma saída. Esse setor deve ser tratado separadamente, não contado como tensor não homogêneo.
- **p=0 ou q=0:** a lista contém o modo homogêneo. Não se deve misturar esse modo com a contagem de perturbações não homogêneas sem fixar o tratamento do background e a normalização.

## 6. Restrição TT

Para vetores colineares, g e cada modo escalar da tríade são paralelos. A transversalidade da polarização,
\[
g_i e_{ij}(g)=0,
\]
implica
\[
e_{ij}(g)s_i s_j=0
\]
quando s é paralelo a g. Assim, a contagem combinatória pode ser não trivial mesmo quando a contração física TT do canal desaparece. A multiplicidade de canais não é, por si só, uma medida da amplitude do acoplamento tensorial.

## 7. Verificação e classificação

O verificador usa vetores inteiros e fechamento exato, remove modos coincidentes por semântica de conjunto e testa:
- as duas configurações genéricas de 90° e 45°;
- a ressonância colinear q=-3p;
- coincidência p=q;
- saída zero p=-q;
- entrada homogênea;
- anulação da contração TT no caso colinear.

**Demonstrado por enumeração exata:** os números de canais nos casos discretos listados e a anulação TT para o exemplo colinear.

**Em aberto:** classificação completa de todas as relações ressonantes entre p e q em uma rede arbitrária, condições de contorno/volume, normalização do modo zero e soma contínua completa. Não se conclui equivalência da ação ADM total nem compatibilidade FLRW global.

## 8. Reprodução

Executar `python verificadores/classificacao-degenerescencias-fourier-etapa235.py`.
