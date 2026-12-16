# Diário — vale entre máximos locais em C1 (γ = 0,03)

**Data:** 17/12/2026  
**Trilha:** C1 — benchmark amortecido de Hill/Floquet.

## Pergunta

O segundo máximo positivo está separado do máximo de menor frequência por um vale negativo, ou ambos pertencem à mesma componente de expoente positivo?

## Protocolo executado

Foram examinadas três amplitudes no intervalo operacional anterior: ε = 0,7120757324, 0,71207583005 e 0,7120759277. A janela espectral tem meia-largura 0,40 e espaçamento 2,5×10⁻⁵. Cada caso foi integrado com 4096 e 8192 subpassos por período. O verificador mediu os máximos positivos, o mínimo entre eles, o número de componentes de μ>0 e o erro do determinante da monodromia.

## Resultado — CI 49796896261 aprovada

- Na amplitude inferior, ε = 0,7120757324, foram detectados 1 pico positivo e 1 componente positiva nas duas resoluções.
- No ponto médio, ε = 0,71207583005, foram detectados 2 picos positivos e 2 componentes positivas nas duas resoluções.
- Na amplitude superior, ε = 0,7120759277, também foram detectados 2 picos positivos e 2 componentes positivas nas duas resoluções.
- Nos dois últimos casos, as frequências dos máximos foram 0,6381165991 e 0,9579415991; o vale ocorreu em 0,6576665991 e teve μ = −0,03.
- A separação entre os máximos foi 0,319825. O segundo máximo ficou próximo de 0,0335838; o primeiro é extremamente pequeno, entre aproximadamente 1,28×10⁻⁹ e 2,06×10⁻⁸ nos casos amostrados.
- O erro do determinante da monodromia ficou entre 3,15×10⁻¹⁴ e 4,80×10⁻¹⁴.

A classificação de uma ou duas componentes foi invariável entre 4096 e 8192 subpassos. O vale negativo também foi idêntico nas duas resoluções reportadas.

## Interpretação e cautelas

O resultado sustenta uma separação espectral operacional em duas componentes positivas para as duas amplitudes superiores amostradas. O primeiro pico, porém, está muito próximo de zero; sua classificação é sensível à distinção entre positividade matemática e detectabilidade numérica. A CI certifica a execução do verificador e a consistência interna do cálculo, não uma fronteira contínua no espaço de parâmetros.

Não se conclui que exista uma bifurcação contínua, duas bandas globais desconexas em todo o espaço de parâmetros, nem ressonância no sistema físico do Espaço Nano-Oscilante. A modulação permanece prescrita no toy model de Hill/Floquet e ainda não foi derivada das equações geométricas do projeto.

## Próximo passo

Refinar amplitude e frequência simultaneamente em torno da mudança de contagem de componentes, elevar a densidade espectral e acrescentar uma terceira resolução temporal. Localizar explicitamente os zeros de μ que delimitam cada componente e avaliar o nascimento do pequeno pico sem adotar um limiar arbitrário como se fosse uma fronteira exata.

- [Modelo e resultados](../modelo/C1-vale-entre-picos-gamma003.md)
- [Verificador](../verificadores/C1_vale_entre_picos_gamma003.py)
- [Workflow](../.github/workflows/C1-vale-entre-picos-gamma003.yml)
