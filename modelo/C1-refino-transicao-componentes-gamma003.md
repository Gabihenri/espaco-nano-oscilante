# C1 — refinamento da transição entre componentes positivas (γ = 0,03)

## Pergunta

Em que amplitude a seção espectral amostrada passa a exibir uma segunda componente conexa de μ>0, próxima de ω ≈ 0,6381166? A auditoria anterior encontrou uma componente principal próxima de ω ≈ 0,9579416 e uma componente secundária extremamente estreita.

## Protocolo executado

- γ = 0,03;
- nove amplitudes uniformes em [0,7120757324; 0,7120759277];
- janela espectral global com meia-largura 0,40 e espaçamento 2,5×10⁻⁵;
- 4096, 8192 e 16384 subpassos por período;
- contagem das componentes amostradas de μ>0 e interpolação linear de seus extremos;
- determinante da matriz de monodromia como controle numérico.

## Resultado homologado — CI 49799255691

A CI concluiu com sucesso nas 27 combinações amplitude–resolução. A componente principal permaneceu presente em todas as amostras, com máximo em ω ≈ 0,9579415991 e μ ≈ 0,0335838.

A componente estreita próxima de ω ≈ 0,6381165991 teve o seguinte comportamento:

| ε | 4096 | 8192 | 16384 |
|---:|---:|---:|---:|
| 0,712075732400 | 1 componente total | 1 | 1 |
| 0,7120757568125 | 1 | 1 | 2 |
| 0,712075781225 | 1 | 2 | 2 |
| 0,7120758056375 | 1 | 2 | 2 |
| 0,712075830050 | 2 | 2 | 2 |
| 0,7120758544625 | 2 | 2 | 2 |
| 0,712075878875 | 2 | 2 | 2 |
| 0,7120759032875 | 2 | 2 | 2 |
| 0,712075927700 | 2 | 2 | 2 |

Nas amplitudes com duas componentes, o máximo secundário cresceu de aproximadamente 1,28×10⁻⁹ até 2,23×10⁻⁸ ao longo da faixa. A largura interpolada dessa componente é da ordem de 10⁻⁶ a 10⁻⁵, comparável ou inferior à escala de espaçamento da grade global. O determinante ficou abaixo de 8,2×10⁻¹⁴.

## Interpretação crítica

1. Há uma componente principal robusta na janela examinada.
2. A componente secundária é extremamente estreita e tem expoente máximo muito próximo de zero.
3. A classificação de sua presença depende da resolução temporal nas amplitudes intermediárias.
4. As três resoluções concordam em duas componentes a partir de ε = 0,71207583005, mas isso é apenas o primeiro ponto de concordância nesta amostragem.
5. A grade global de 2,5×10⁻⁵ não resolve adequadamente uma banda cuja largura estimada é da mesma ordem ou menor. Os extremos interpolados não devem ser tratados como zeros precisos.

Portanto, o teste não determina um onset contínuo. Ele revela que o diagnóstico anterior era limitado tanto pela resolução temporal quanto pela resolução espectral.

## Próximo teste recomendado

Fazer uma varredura local centrada em ω ≈ 0,6381166, com espaçamento espectral de 10⁻⁶ ou menor, amplitudes concentradas na faixa de transição e terceira/quarta resoluções temporais. Comparar diretamente larguras, máximos e sinais dos cruzamentos. O objetivo é separar uma banda estreita real do efeito de discretização e arredondamento.

## Limites físicos

O oscilador de Hill/Floquet continua sendo um toy model com modulação prescrita. Nada nesta CI demonstra que o mecanismo esteja presente nas equações físicas do Espaço Nano-Oscilante, nem estabelece uma ressonância física.
