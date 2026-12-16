# Diário — busca de bandas secundárias de Floquet

**Data:** 17/12/2026  
**Trilha:** C1 — estrutura de ressonâncias.

## Questão

Além da primeira língua próxima de \(\Omega=2\omega_0\), quais línguas secundárias aparecem no oscilador com modulação harmônica?

## Protocolo

Varredura de \(\Omega\) em torno de \(2\omega_0/n\), para \(n=1,2,3,4\), com amplitudes \(\epsilon=0.20,0.30\). Para cada janela: 1601 frequências, 512 subpassos por período e limiar operacional \(\mu>10^{-6}\). Registrar expoente máximo, amostras instáveis e erro do determinante da monodromia.

## Cautela

As bandas de ordem superior podem ser muito estreitas. Ausência de amostras acima do limiar não prova ausência da banda: pode refletir resolução insuficiente ou limiar escolhido. As bordas discretas não são bordas analíticas.

**Estado:** aguardando CI e auditoria dos logs.


## Auditoria da CI — execução 49774702688

Job `153342129875`: **completed / success**. Todos os passos, inclusive o verificador Python, terminaram com sucesso.

### Resultados extraídos dos logs

| \(\epsilon\) | Ordem \(n\) | Frequência de pico | \(\mu_{max}\) | Intervalo amostrado instável |
|---:|---:|---:|---:|---:|
| 0.20 | 1 | 1.998800 | 0.049945049 | [1.898900, 2.098550] |
| 0.20 | 2 | 0.996700 | 0.005005022 | [0.991700, 1.001600] |
| 0.20 | 3 | 0.664742 | 0.000634877 | [0.664348, 0.665179] |
| 0.20 | 4 | 0.498650 | 0.000089535 | [0.498625, 0.498675] |
| 0.30 | 1 | 1.997300 | 0.074815363 | [1.880000, 2.120000] |
| 0.30 | 2 | 0.992500 | 0.011274003 | [0.981300, 1.003700] |
| 0.30 | 3 | 0.662292 | 0.002157402 | [0.660892, 0.663735] |
| 0.30 | 4 | 0.496925 | 0.000457019 | [0.496700, 0.497125] |

Os intervalos são sequências de pontos da grade acima do limiar \(10^{-6}\), não bordas contínuas. Para \(n=4,\epsilon=0.20\), a banda é particularmente estreita: apenas duas amostras adjacentes foram classificadas como instáveis, de modo que sua largura não está adequadamente resolvida.

O erro máximo do determinante da monodromia ficou abaixo de \(1.03\times10^{-14}\) em todos os casos.

### Interpretação

As quatro janelas examinadas exibiram crescimento de Floquet positivo nas duas amplitudes. Os expoentes máximos diminuem fortemente com a ordem da banda, enquanto crescem com \(\epsilon\) nos pares testados. A ordem 4 requer uma malha mais fina e uma análise de convergência dedicada antes de qualquer estimativa quantitativa de largura.

**Conclusão restrita:** as bandas secundárias de ordens 2, 3 e 4 foram detectadas numericamente no oscilador de Mathieu escolhido. Isso não prova a presença dessas ressonâncias no Espaço Nano-Oscilante.
