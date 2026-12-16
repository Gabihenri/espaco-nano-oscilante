# C1 — dependência da janela espectral e máximos concorrentes (γ = 0,03)

## Resultado anterior

A interpolação parabólica subgrade passou na CI [49781490373](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49781490373). Para três resoluções, a curvatura ficou em torno de 0,363489, com diferença máxima 1,66×10⁻⁶.

## Protocolo

- γ=0,03, ordem 3, 13 amplitudes centradas em ε=0,7120788574;
- meias-larguras espectrais 0,06; 0,08; 0,12; 0,16; 0,24;
- espaçamento-alvo 2,5×10⁻⁵; 2048 subpassos temporais;
- interpolação parabólica local do máximo amostrado;
- contagem de máximos locais com expoente positivo, distância às bordas, curvatura e segundas diferenças;
- determinante da matriz de monodromia com tolerância 5×10⁻¹⁰.

## Resultado homologado — CI 49782676168

Workflow: [C1 — spectral window and competing maxima gamma 0.03](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49782676168), job `window-audit`, concluído com sucesso.

| Meia-largura | Pontos | Interpolações aceitas | Inclinação | Curvatura | Margem mínima à borda |
|---:|---:|---:|---:|---:|---:|
| 0,06 | 4.801 | 13/13 | 0,128666849951 | 0,363488186374 | 0,0317445 |
| 0,08 | 6.401 | 13/13 | 0,128666849951 | 0,363488186374 | 0,0517445 |
| 0,12 | 9.601 | 13/13 | 0,128666849951 | 0,363488190296 | 0,0917445 |
| 0,16 | 12.801 | 13/13 | 0,128666849951 | 0,363488188888 | 0,1317445 |
| 0,24 | 19.201 | 0/13 | 0,487037951302 | -5,656111443870 | 0 |

Nas quatro primeiras janelas, as curvaturas diferem em no máximo aproximadamente 2,51×10⁻⁹; as 13 interpolações foram aceitas, com 0–1 máximos locais positivos detectados por amostra. A frequência interpolada do pico ficou no intervalo [0,638111125830; 0,638138072251]. O erro máximo do determinante foi 2,542×10⁻¹⁴.

Na janela de meia-largura 0,24, nenhuma interpolação foi aceita: o máximo amostrado encostou na borda superior (frequência 0,906366599136), a margem à borda foi zero e a curvatura do ajuste mudou para -5,6561. O ajuste nessa janela não representa uma curvatura local confiável; o pico pode estar fora do domínio.

## Interpretação e limites

**Homologado:** a curvatura positiva local, aproximadamente 0,36348819, é robusta às quatro janelas testadas até meia-largura 0,16, no grid e protocolo especificados.

**Não homologado:** extrapolação para a janela 0,24, máximo global no espectro, unicidade de extremo contínuo ou existência de máximos concorrentes. A rotina encontrou no máximo um pico positivo interior por amostra; isso não prova que não existam outros extremos contínuos.

O sistema continua sendo um oscilador de Mathieu amortecido com coeficientes prescritos. O teste não deriva a modulação das equações físicas do Espaço Nano-Oscilante e não demonstra ressonância física, backreaction ou compatibilidade FLRW.

## Próxima investigação

Ampliar o domínio espectral com resolução explicitamente controlada para localizar se o pico que atingiu a borda em meia-largura 0,24 é continuação de uma banda, um máximo distinto ou apenas uma região crescente dentro do domínio observado. A análise deve separar localização de picos, estabilidade numérica e interpretação física.
