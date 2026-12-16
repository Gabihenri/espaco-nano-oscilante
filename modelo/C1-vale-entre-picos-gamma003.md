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

## Resultados homologados — CI 49796896261

A execução foi concluída com sucesso nas duas resoluções temporais. Os registros relevantes foram:

| Amplitude ε | Subpassos | Picos positivos | Componentes de μ>0 | Vale entre picos |
|---:|---:|---:|---:|---:|
| 0,7120757324 | 4096 | 1 | 1 | não aplicável |
| 0,7120757324 | 8192 | 1 | 1 | não aplicável |
| 0,71207583005 | 4096 | 2 | 2 | −0,030000000 |
| 0,71207583005 | 8192 | 2 | 2 | −0,030000000 |
| 0,7120759277 | 4096 | 2 | 2 | −0,030000000 |
| 0,7120759277 | 8192 | 2 | 2 | −0,030000000 |

Para os casos com dois máximos:
- frequências dos picos: 0,6381165991 e 0,9579415991;
- frequência do vale: 0,6576665991;
- separação entre picos: 0,319825;
- altura do segundo máximo: aproximadamente 0,0335838;
- primeiro máximo: muito próximo de zero, variando de 1,28×10⁻⁹ a 2,06×10⁻⁸ conforme amplitude e resolução;
- erro do determinante da monodromia: entre 3,15×10⁻¹⁴ e 4,80×10⁻¹⁴.

A mudança de uma para duas componentes positivas aparece entre a amplitude inferior e o ponto médio amostrado. O vale negativo, de −0,03, e a contagem de componentes coincidem nas duas resoluções temporais. A pequena altura do primeiro pico torna especialmente importante não confundir detecção numérica próxima de zero com uma fronteira matemática exata.

## Critério de interpretação

- Vale estritamente negativo: os picos selecionados estão separados por uma região estável na grade, compatível com duas componentes positivas distintas.
- Vale estritamente positivo: há dois máximos locais dentro da mesma região positiva; não são duas bandas desconexas nessa seção.
- Vale próximo de zero: classificação inconclusiva sem refinamento e estimativa de erro.
- A contagem de componentes positivas é complementar, pois a grade finita pode não resolver cruzamentos estreitos.

## Conclusão limitada

A CI confirma, para as três amplitudes e a janela examinadas, uma configuração com uma componente positiva no extremo inferior e duas componentes positivas nas duas amplitudes superiores. Nos dois últimos casos, os máximos são separados por um vale negativo robusto à duplicação da resolução temporal.

Isso é evidência operacional de duas regiões desconexas de expoente positivo na seção espectral amostrada do modelo amortecido prescrito. Não estabelece uma bifurcação contínua, a topologia global das bandas no espaço de parâmetros, nem uma ressonância física do Espaço Nano-Oscilante. A modulação ainda não foi derivada das equações geométricas do projeto.

## Próximo teste recomendado

Refinar simultaneamente a amplitude e a frequência em torno da mudança de contagem de componentes, com maior densidade espectral e ao menos uma terceira resolução temporal. A prioridade é localizar os zeros de μ que delimitam as componentes e testar se o primeiro máximo emerge de modo contínuo ou apenas cruza o limiar numérico adotado. Manter explícita a distinção entre positividade matemática, detectabilidade e relevância dinâmica.
