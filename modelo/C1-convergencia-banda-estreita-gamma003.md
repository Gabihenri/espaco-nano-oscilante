# C1 — convergência fina da banda estreita (γ = 0,03)

## Pergunta

A largura, as bordas e o máximo da banda local identificada na CI 49801579192 convergem quando a malha espectral é refinada de Δω = 10⁻⁶ para 2×10⁻⁷ e a integração temporal é elevada até 65536 subpassos?

## Protocolo

- γ = 0,03;
- centro espectral local ω = 0,6381246;
- janela [0,6380846; 0,6381646];
- Δω = 2×10⁻⁷ (401 pontos);
- amplitudes baixa, intermediária e alta: 0,7120757568125; 0,7120758056375; 0,7120758544625;
- 16384, 32768 e 65536 subpassos;
- extremos da banda por interpolação linear; máximo por ajuste parabólico de três pontos;
- controle do determinante da monodromia.

## Critérios

A banda deve permanecer inteiramente dentro da janela, e sua contagem deve permanecer igual a uma. A convergência será avaliada pela variação das bordas, largura, posição e altura do máximo entre resoluções. O ajuste parabólico e a interpolação linear são estimadores locais, não certificação intervalar.

## Estado

Verificador e workflow criados; CI pendente. Não há resultados homologados desta etapa.

## Limites

Três amplitudes e uma janela local não estabelecem uma lei universal nem a topologia global do espectro. O oscilador permanece um toy model de Hill/Floquet com modulação prescrita, sem derivação das equações geométricas do Espaço Nano-Oscilante.
