# Auditoria bibliográfica — normalização FLRW e número de onda comóvel

**Etapa:** 180  
**Escopo:** convenções geométricas e dimensionais; não é revisão completa de limites nanométricos.

## Fontes consultadas

1. **Astropy Collaboration — documentação FLRW.** Explicita `scale_factor0`, define $a=a_0/(1+z)$ e informa que $a_0=1$ é a convenção comum, embora outras normalizações apareçam em trabalhos específicos. https://docs.astropy.org/en/stable/api/astropy.cosmology.FLRW.html
2. **Planck Collaboration (2020), Planck 2018 results VI: Cosmological parameters.** Usa grandezas comóveis e apresenta números de onda característicos em $\mathrm{Mpc}^{-1}$ nas tabelas de parâmetros. DOI: https://doi.org/10.1051/0004-6361/201833910
3. **Hogg (1999), Distance measures in cosmology.** Referência de convenções de distância e coordenadas cosmológicas. https://arxiv.org/abs/astro-ph/9905116
4. **Baumann, Cosmology lecture notes.** Material de referência para expansão, perturbações e coordenadas comóveis. https://arxiv.org/abs/1807.03098

## Síntese crítica

As fontes sustentam a prática de normalizar o fator de escala em uma época de referência, usualmente hoje, e de distinguir escalas comóveis das escalas físicas. A conversão de número de onda comóvel para físico contém o fator $1/a(t)$. A normalização $a_0=1$ é convencional; por si só, não determina uma escala microscópica do modelo.

As tabelas do Planck ilustram que números de onda cosmológicos são reportados em unidades inversas de distância comóvel. Elas não fornecem uma identificação para o $k_c$ do filtro Hadamard deste repositório.

## Limites da auditoria

- Nenhuma das fontes identifica o $k_c$ deste projeto com uma escala nanométrica.
- Nenhuma fonte substitui a necessidade de declarar a unidade de massa associada a $m=1$ no código.
- Não foram derivados limites de energia, de laboratório ou cosmológicos para o ansatz nano-oscilante.
- A seleção de uma convenção $a_0=1$ é uma decisão operacional futura, não evidência de que o modelo já esteja normalizado fisicamente.

## Classificação

- **Demonstrado:** as convenções padrão distinguem comprimento comóvel e comprimento físico; $k_{\rm phys}=k/a$.
- **Em aberto:** mapear as variáveis internas do código para unidades SI.
- **Não demonstrado:** viabilidade física da escala nanométrica.

Sem alegação de originalidade.