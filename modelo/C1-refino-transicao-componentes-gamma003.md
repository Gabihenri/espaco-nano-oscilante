# C1 — refinamento da transição entre uma e duas componentes positivas (γ = 0,03)

## Pergunta

Em que subintervalo de amplitude a seção espectral amostrada muda de uma para duas componentes conexas de μ>0? A auditoria anterior observou a mudança entre ε = 0,7120757324 e ε = 0,71207583005, mas usou apenas três amplitudes.

## Protocolo

- Mesmo oscilador amortecido de Hill/Floquet prescrito, com γ = 0,03;
- nove amplitudes uniformemente espaçadas no intervalo [0,7120757324; 0,7120759277];
- mesma janela espectral de meia-largura 0,40 e espaçamento 2,5×10⁻⁵;
- 4096, 8192 e 16384 subpassos por período;
- identificação de todas as componentes conexas amostradas de μ>0;
- interpolação linear dos cruzamentos de μ=0 nas bordas de cada componente;
- frequência e altura do máximo de cada componente e erro do determinante da monodromia.

## Critérios

A contagem de componentes deve concordar nas três resoluções temporais para ser classificada como estável neste teste. Bandas que toquem a borda da janela serão explicitamente marcadas como truncadas. A interpolação linear apenas estima os cruzamentos na grade; não é certificação intervalar nem localização rigorosa de raízes.

## Estado

Verificador e workflow criados. CI ainda pendente; nenhum resultado numérico desta etapa está homologado.

## Limites

Nove amplitudes, grade espectral finita e três resoluções temporais não provam continuidade da transição nem a topologia global das bandas. O toy model continua sem derivação a partir das equações geométricas do Espaço Nano-Oscilante. Não interpretar a transição amostrada como ressonância física.
