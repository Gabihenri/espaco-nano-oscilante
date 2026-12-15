# Critério de Hadamard e limite das preparações WKB de ordem finita

## Pergunta

O sucesso numérico das comparações WKB2/WKB4 e WKB4/WKB6 permite classificar os estados preparados como Hadamard? A resposta, à luz da literatura microlocal, é não: os testes UV de energia e as truncagens de ordem finita não estabelecem a regularidade completa do bidistribucional de dois pontos.

## Critério físico-matemático

Para um campo escalar livre em espaço-tempo globalmente hiperbólico, a condição de Hadamard é uma condição local sobre a estrutura singular da função de dois pontos. Na formulação microlocal de Radzikowski, seu wavefront set deve coincidir com o conjunto nulo orientado ao futuro apropriado. Não é uma condição sobre um único número, como a energia de excitação integrada.

Em espaço-tempo Robertson–Walker espacialmente plano, Pirk demonstrou que, para a classe de vácuos adiabáticos de campo escalar considerada no artigo, o estado é Hadamard se e somente se é de ordem infinita. Isso separa claramente qualquer truncagem finita (WKB4, WKB6, WKB8, ...) da condição completa. Junker e Schrohe generalizam a linguagem para variedades espaço-temporais gerais por meio de wavefront sets de Sobolev; identificam os estados Hadamard como estados adiabáticos de ordem infinita. Em sua comparação com os vácuos Robertson–Walker, o Teorema 6.3 relaciona a ordem \(n\) da construção RW usada por eles com ordem microlocal \(2n\). Portanto, não se deve identificar automaticamente o rótulo de truncagem WKB usado neste repositório com a normalização de ordem microlocal desses artigos.

## Consequência para os resultados já obtidos

1. WKB2/WKB4 e WKB4/WKB6 são comparações entre dados iniciais de ordem finita. Seus coeficientes de Bogoliubov medem a diferença UV entre essas preparações específicas.
2. O ajuste \(|\beta_{4,6}|\sim k^{-8.489158}\) em \(64\le k\le2048\) e a convergência de \(\int dk\,k^3|\beta|^2\) são evidência numérica de supressão energética UV mais forte nessa janela.
3. A convergência dessa integral exige apenas uma condição de decaimento muito mais fraca do que a regularidade microlocal completa. Não prova que a diferença das funções de dois pontos seja suave.
4. Logo, não classificamos o estado WKB6 como Hadamard. Também não afirmamos que WKB4 ou WKB2 sejam estados Hadamard.
5. A ordem quatro que aparece na subtração adiabática de \(\langle T_{\mu\nu}\rangle\) é uma exigência de remoção das divergências locais desse observável em quatro dimensões; ela não transforma uma preparação inicial WKB4 em estado Hadamard.

## Critério operacional para uma futura alegação de Hadamard

Uma etapa futura só poderá alegar Hadamard se cumprir uma das rotas rigorosas abaixo:

- **Rota microlocal:** construir ou identificar um estado quasifree cuja função de dois pontos satisfaça a condição de wavefront set de Hadamard, para o operador Klein–Gordon e o espaço-tempo especificados.
- **Rota por comparação:** partir de um estado de referência já demonstrado Hadamard e provar que a diferença entre as funções de dois pontos é \(C^\infty\). Em uma descrição modal, isso exige controle UV rápido em todas as ordens relevantes (e de derivadas), não apenas finitude de uma integral ponderada.
- **Rota adiabática de ordem infinita:** construir dados modais com expansão assintótica completa, resto controlado em todas as ordens e hipóteses de regularidade/positividade adequadas; então demonstrar a equivalência com a condição microlocal no cenário considerado.

Em qualquer rota, devem ser especificados: ação do campo, acoplamento à curvatura, equação de movimento, geometria global e folheação, normalização canônica, estado quasifree, domínio de validade UV/IR e hipóteses de suavidade.

## Escopo do modelo atual

O cálculo WKB4/WKB6 refere-se exclusivamente ao campo escalar livre, massivo e minimamente acoplado, em fundo FLRW plano prescrito \(a(\eta)=\eta^2\), \(m=1\), com dados preparados em \(\eta_0=1\). Não é o campo perturbativo \(Q\) do modelo cosmológico anterior, não é uma teoria microscópica das oscilações nano e não inclui retroação.

## Referências primárias

1. K.-T. Pirk, “Hadamard states and adiabatic vacua”, *Physical Review D* 48, 3779 (1993), DOI: 10.1103/PhysRevD.48.3779. O resumo do artigo enuncia o resultado “se e somente se de ordem infinita” para campo escalar em Robertson–Walker espacialmente plano.
2. W. Junker e E. Schrohe, “Adiabatic vacuum states on general spacetime manifolds: Definition, construction, and physical properties”, *Annales Henri Poincaré* 3, 1113–1181 (2002), DOI: 10.1007/s000230200001. Ver especialmente a introdução, Definição 3.2 e Teorema 6.3; o artigo identifica Hadamard com ordem adiabática infinita e usa wavefront sets de Sobolev.
3. M. Radzikowski, “Micro-local approach to the Hadamard condition in quantum field theory on curved space-time”, *Communications in Mathematical Physics* 179, 529–553 (1996), DOI: 10.1007/BF02100096.

## Decisão de pesquisa

Não avançar para uma afirmação de Hadamard por simplesmente aumentar WKB6 para WKB8. O próximo passo matematicamente mais forte é estabelecer uma rota de comparação com um estado Hadamard de referência ou uma construção microlocal de ordem infinita. A sequência finita WKB2/WKB4/WKB6 permanece útil como diagnóstico numérico de aproximação UV, não como certificado de regularidade completa.
