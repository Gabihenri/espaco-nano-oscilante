# C1 — dependência da janela espectral e máximos concorrentes (γ = 0,03)

## Resultado anterior

A interpolação parabólica subgrade passou na CI [49781490373](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49781490373). Para três resoluções, a curvatura ficou em torno de 0,363489, com diferença máxima 1,66×10⁻⁶; todas as 13 interpolações foram aceitas. Isso estabiliza o estimador local dentro da janela usada, mas não garante que a janela contenha o máximo global relevante.

## Pergunta nova

O valor ajustado depende da largura da janela? Há máximos locais positivos concorrentes, ou o pico selecionado pode estar sendo condicionado por truncamento espectral?

## Protocolo

- γ=0,03, ordem 3, 13 amplitudes centradas em ε=0,7120788574;
- meia-largura espectral 0,06; 0,08; 0,12; 0,16; 0,24;
- espaçamento-alvo constante 2,5×10⁻⁵;
- 2048 subpassos temporais;
- interpolação parabólica local do máximo global amostrado;
- contagem de máximos locais com expoente positivo, diferença entre os dois maiores, distância do pico às bordas, curvatura e segundas diferenças;
- determinante da matriz de monodromia com tolerância 5×10⁻¹⁰.

## Critérios de leitura

A curvatura será considerada robusta à janela apenas se permanecer estável ao ampliar e reduzir a janela, sem pico encostado à borda nem troca relevante entre máximos concorrentes. A contagem em grade é diagnóstica, não certifica todos os extremos contínuos. Se a curvatura variar com a janela, a conclusão deve permanecer condicionada ao domínio espectral escolhido.

## Limites

O modelo é o oscilador de Mathieu amortecido com coeficientes prescritos. Este ensaio não deriva a modulação da hipótese física do Espaço Nano-Oscilante e não demonstra ressonância física, backreaction ou compatibilidade FLRW.
