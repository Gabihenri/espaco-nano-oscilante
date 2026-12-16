# C1 — refinamento espectral local da banda estreita (γ = 0,03)

## Motivação

A CI 49799255691 mostrou que a componente secundária em torno de ω ≈ 0,6381166 pode ter largura menor que a resolução da grade global (Δω = 2,5×10⁻⁵). Sua detecção também variou entre 4096, 8192 e 16384 subpassos. Antes de interpretar sua topologia, é necessário resolver localmente essa faixa.

## Protocolo

- γ = 0,03;
- centro espectral fixado em ω = 0,6381166;
- janela local [0,6380366; 0,6381966];
- espaçamento Δω = 10⁻⁶ (161 pontos);
- cinco amplitudes: 0,7120757568125; 0,7120757812250; 0,7120758056375; 0,7120758300500; 0,7120758544625;
- 8192, 16384 e 32768 subpassos por período;
- contagem das componentes amostradas de μ>0, extremos interpolados, máximos e determinante da monodromia.

## Critérios de leitura

A presença de componente será considerada numericamente robusta neste protocolo quando a contagem e a localização forem consistentes nas três resoluções temporais. A janela local será marcada como truncada se a componente tocar uma borda. A interpolação linear dos extremos é apenas estimativa na grade; não certifica raízes de μ=0.

## Estado inicial

Verificador e workflow adicionados. CI pendente. Não há resultados homologados desta etapa.

## Limites

A grade local melhora a resolução espectral, mas permanece finita. A faixa de amplitudes é pequena e não estabelece uma bifurcação contínua. O modelo é o oscilador amortecido de Hill/Floquet com modulação prescrita, ainda sem derivação a partir das equações geométricas do Espaço Nano-Oscilante.
