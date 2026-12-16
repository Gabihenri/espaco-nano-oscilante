# C1 — auditoria do vale entre máximos locais (γ = 0,03)

## Pergunta

Dois máximos locais positivos correspondem a duas componentes desconexas de instabilidade, ou existe um vale positivo que os conecta? A distinção é feita pelo sinal do mínimo entre os dois máximos, não apenas pela contagem de máximos.

## Protocolo

- Oscilador amortecido de Hill/Floquet com modulação prescrita;
- γ = 0,03;
- três amplitudes: extremos e ponto médio do intervalo operacional anterior (0,7120757324; 0,7120759277];
- janela espectral de meia-largura 0,40, espaçamento 2,5×10⁻⁵;
- 4096 e 8192 subpassos por período;
- localização dos dois maiores máximos locais positivos, mínimo entre eles, número de componentes de {μ>0} e erro do determinante da monodromia.

O verificador usa o mesmo propagador matricial e a mesma convenção de expoente dos ensaios C1 anteriores. O conjunto de amplitudes é deliberadamente pequeno: é uma auditoria diagnóstica direcionada, não uma varredura completa.

## Critério de interpretação

- Vale estritamente negativo: os picos selecionados estão separados por uma região estável na grade, compatível com duas componentes positivas distintas.
- Vale estritamente positivo: há dois máximos locais dentro da mesma região positiva; não são duas bandas desconexas nessa seção.
- Vale próximo de zero: classificação inconclusiva sem refinamento e estimativa de erro.
- A contagem de componentes positivas é complementar, pois a grade finita pode não resolver cruzamentos estreitos.

A comparação entre resoluções temporais mede estabilidade do cálculo, mas não substitui refinamento espectral nem certificação contínua.

## Limites

Mesmo um vale negativo robusto provaria apenas separação no espectro amostrado do modelo de Hill/Floquet prescrito. Não demonstra bifurcação contínua, banda independente em todo o espaço de parâmetros, nem ressonância física do Espaço Nano-Oscilante. A modulação ainda não foi derivada das equações geométricas do projeto.

## Estado

Aguardando execução da CI. Nenhum resultado numérico é homologado nesta versão.
