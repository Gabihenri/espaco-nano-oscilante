# Padrões, escalas e conjecturas físicas derivadas — investigação de 16/12/2026

**Natureza:** síntese interpretativa e programa de testes; não é uma nova etapa de certificação matemática.  
**Base auditada:** resultados homologados até a Etapa 307, mais fundamentos físicos já registrados no repositório.  
**Estado geral do Espaço Nano-Oscilante:** hipótese conceitual em desenvolvimento.  
**Separação de trilhas:** Etapa 308 continua pendente; Etapa 178 continua pendente sem aprovação integral; Etapa 179 permanece bloqueada.

## 1. Pergunta e regra de inferência

Esta investigação procura padrões que possam orientar um estudo físico novo. A regra essencial é não confundir:
1. parâmetros numéricos de um verificador intervalar;
2. parâmetros de um modelo físico com unidades e interpretação operacional;
3. resultados matemáticos demonstrados;
4. hipóteses físicas que ainda precisam de equações de campo, observáveis e testes.

Em particular, o parâmetro (s) das Etapas 286–307 é um fator adimensional que multiplica a caixa inicial de amplitudes do certificador. Não é, por si, comprimento, frequência, energia, massa, cutoff ou escala nanométrica. As cinco “fases” usadas na rotina de seleção são fases cíclicas do algoritmo de subdivisão; não são fases físicas de uma onda.

## 2. Padrões e relações extraídos dos resultados homologados

### 2.1 Regime de certificação versus escala operacional

Resultados representativos:
- (s=8), profundidade 5: cinco fases cobriram 16/16 macrocélulas, sem inconclusivas.
- (s=16), profundidade 5: cobertura de 8/16 a 9/16; 120–132 folhas inconclusivas por fase.
- (s=17), fase 3: profundidade 7 deixou 32 inconclusivas; profundidade 8 certificou 16/16.
- (s=18), profundidade 8, fase 3: 15/16 e oito inconclusivas; profundidade 9 certificou 16/16.
- (s=18), profundidade 9: todas as cinco fases cobriram 16/16.
- (s=19), profundidade 9: todas as cinco fases cobriram 16/16.
- (s=20), profundidade 9: todas as cinco fases cobriram 16/16.
- (s=21), profundidade 10: 80/80 macrocélulas, 9.270 folhas, zero inconclusivas e 55.220 chamadas.

**Padrão demonstrado, restrito ao algoritmo:** aumentar (s) tende a exigir maior refinamento para obter cobertura integral nas configurações comparadas; a profundidade e a fase alteram o custo e a cobertura. Os dados não isolam uma lei de escala porque profundidade, fase e, em alguns pontos, número de fases comparadas também variam. Não se ajusta uma lei (N(s)) a esses pontos heterogêneos.

**Relação útil para novo teste:** medir, para cada (s), a profundidade mínima (d_*(s)) que certifica todas as 16 raízes, mantendo fixos domínio, rotina, precisão e política. Uma possível lei (d_*(s)sim alphalog s+eta), ou outra relação, é apenas uma hipótese computacional a testar; não é lei física.

### 2.2 Geometria da caixa de amplitudes em (s=21)

Na Etapa 306, as larguras das folhas certificadas ficaram:
- tempo: (1/64) a (1/8);
- amplitude 1: (21/8) a (42);
- amplitude 2: (21) a (42);
- amplitude 3: (21/8) a (42);
- amplitude 4: (42) em todas as folhas observadas, sem subdivisão.

A amplitude 4 permanecer sem subdivisão é uma propriedade da trajetória de busca e do critério de seleção nessa execução. Não prova que o quarto parâmetro seja fisicamente irrelevante ou que possa ser removido. A assimetria entre amplitudes 1–3 e 4 é um alvo de auditoria do algoritmo, não uma anisotropia física estabelecida.

### 2.3 Assimetria da seleção adaptativa

Em 9.190 decisões da Etapa 307:
- coordenada 0 venceu 3.071 vezes;
- coordenada 1 venceu 2.564;
- coordenada 2 venceu 208;
- coordenada 3 venceu 3.347;
- coordenada 4 venceu zero.

As cinco coordenadas apareceram como candidatas entre 5.301 e 5.595 vezes. A coordenada 4 apareceu 5.576 vezes sem vencer. Não houve empates exatos; o menor gap global observado foi aproximadamente (4,79648\times10^{-5}).

**Leitura:** a regra maximin seleciona de modo fortemente não uniforme, apesar de disponibilizar as coordenadas com frequências semelhantes. O resultado é compatível com uma assimetria geométrica do problema de certificação ou com uma assimetria introduzida pela geração cíclica de candidatos. A árvore é endógena à política; não se pode separar esses mecanismos com os dados atuais.

**Consequência metodológica:** a Etapa 308 (políticas alternativas) é necessária para distinguir propriedades da região certificada de propriedades da heurística. Nenhuma inferência física de quebra de simetria pode ser extraída diretamente dessas contagens.

### 2.4 Relação entre escala espectral e resposta de estado quântico

O estudo Hadamard anterior varia (k_c=0,5,1,2,4,8), em unidades naturais com (m=1), mantendo fundo e amplitude de excitação fixos. A diferença de densidade cresce fortemente com (k_c), mas não segue uma lei de potência universal. A razão (w_\Delta=\Delta p/\Delta\rho) depende simultaneamente de (k_c) e do instante:
- em (eta=1,2), (w_\Delta) vai de (-0,3797) a (+0,3141);
- em (eta=1,5), vai de (-0,5357) a (+0,2997);
- em (eta=2,0), os cinco valores são positivos, entre (+0,2481) e (+0,7824).

Isso demonstra, naquele cálculo de campo escalar de teste em FLRW prescrito, que a diferença entre estados não tem equação de estado constante. Não é a equação de estado do universo, não inclui backreaction semiclassica e não identifica (k_c) com nanômetros. O repositório já registra erros pequenos de Wronskiano, conservação e convergência numérica; tais controles validam a integração numérica no protocolo, não a interpretação cosmológica do modelo.

### 2.5 Escalas físicas que devem ser distinguidas

Para um modo com número de onda comóvel (k):
[
k_{\rm phys}(t)=\frac{k}{a(t)},\qquad
\lambda_{\rm phys}(t)=\frac{2\pi a(t)}{k}.
]
Para um campo escalar canônico de massa (m), no regime local/WKB:
[
\omega_k^2=k_{\rm phys}^2+m^2.
]
As escalas relevantes são, portanto, pelo menos: comprimento físico, comprimento comóvel, comprimento de Compton, escala de Hubble (H^{-1}), escala de coerência e cutoff da EFT. Não são intercambiáveis.

O cálculo de referência já registrado para (lambda=1\,\mathrm{nm}) associa (p=hc/\lambda\simeq1,240\,\mathrm{keV}/c). A escolha adicional de comprimento de Compton reduzido igual a 1 nm implica (mc^2\simeq197,3\,\mathrm{eV}), levando a (w\simeq0,325) para o modo isotropizado. São duas escolhas independentes e ilustrativas, não uma calibração derivada da hipótese geométrica.

### 2.6 Simetrias, fluxo e tensão anisotrópica

Os cálculos existentes para três campos estacionários ortogonais de amplitudes iguais dão fluxo médio nulo após média espacial e temporal, mas tensão anisotrópica local não nula:
[
\frac{\Pi_{\rm RMS}}{\langle\rho\rangle}
=\frac{\sqrt5}{3\sqrt2}\frac{k_{\rm phys}^2}{\omega^2}.
]
No limite relativístico, a razão tende a aproximadamente 0,527. Portanto, cancelamento do fluxo médio e isotropia do tensor médio não significam ausência de anisotropia local. Essa conclusão vale para o ansatz específico e suas médias, não para qualquer conjunto de modos.

## 3. Conjecturas físicas e critérios de refutação

As conjecturas abaixo são hipóteses de trabalho. Nenhuma é apresentada como descoberta, resultado demonstrado ou alegação de prioridade.

### C1 — Isotropização estatística com resíduo anisotrópico finito

**Estado: CONJECTURA.**

**Enunciado preciso:** para (N) modos de energia comparável, direções independentes e distribuição isotrópica, a média do tensor de tensões tende a ser isotrópica quando (N\to\infty), enquanto o RMS da parte sem traço, normalizado pela densidade média, decai como (N^{-1/2}) se as correlações direcionais forem de curto alcance:
[
\frac{\Pi_{\rm RMS}}{\langle\rho\rangle}
\sim C\,N^{-1/2}\,F(k_{\rm phys}/m).
]
(C) e (F) dependem da distribuição de amplitudes, dispersão e convenção para a norma.

**Evidência que motiva:** o ansatz de três direções ortogonais mostra fluxo médio nulo, tensor médio isotrópico e tensão anisotrópica RMS finita. O caso de três modos não determina a lei em (N).

**Consequência mensurável:** em simulações com (N) direções aleatórias, medir (\Pi_{\rm RMS}/\rho), o espectro do quadrupolo de tensão e a dependência com a coerência angular. A inclinação log–log prevista sob independência é (-1/2).

**O que refutaria:** ausência de decaimento (N^{-1/2}) em regime de independência verificado; um limite não nulo persistente quando (N\) cresce; ou dependência incompatível que sobreviva após controlar correlações e distribuição angular.

### C2 — Bandas de ressonância paramétrica em fundo temporal periódico

**Estado: CONJECTURA.**

**Enunciado preciso:** se a métrica efetiva ou os coeficientes do sistema perturbativo contiverem modulação temporal periódica de frequência (Omega), os modos físicos poderão apresentar bandas de instabilidade próximas às condições paramétricas (2\omega_k\simeq n\Omega), (n\in\mathbb N), com deslocamentos determinados pelo acoplamento, expansão e vínculos gravitacionais. A existência e largura das bandas devem ser obtidas dos expoentes de Floquet do sistema físico reduzido, não inferidas apenas da periodicidade do ansatz.

**Evidência que motiva:** o repositório já contém uma estratégia Bloch–Floquet para fundos periódicos e cálculos de modulação; também registra que a equação de Klein–Gordon no fundo fixo não basta, pois a perturbação gera fonte gravitacional de primeira ordem.

**Consequência mensurável:** calcular os multiplicadores de Floquet e mapear (\Re\mu(k,\Omega)); procurar picos espectrais e crescimento seletivo de modos, com convergência em truncagem harmônica e expansão lenta.

**O que refutaria:** espectro físico completo sem expoentes positivos nem bandas persistentes em toda a região de parâmetros em que a conjectura afirma ressonância; ou desaparecimento das bandas após impor vínculos, remover modos de gauge e aumentar a truncagem.

### C3 — Resposta efetiva quadrática na amplitude após média de fase

**Estado: CONJECTURA específica do modelo; a ordem quadrática é EXPECTATIVA PADRÃO da teoria perturbativa.**

**Enunciado preciso:** para uma perturbação métrica/campo (\epsilon X) com média linear nula, a primeira correção homogênea não nula ao observável médio de curvatura ou à fonte efetiva deve começar em (O(\epsilon^2)), salvo simetria adicional que cancele também a ordem quadrática:
[
\mathcal B(\epsilon,k)
=\epsilon^2\,\mathcal F(k_{\rm phys}/H,k_{\rm phys}/m,k_{\rm phys}/\Lambda_{\rm EFT})+O(\epsilon^3).
]
(mathcal B) deve ser definido a partir da equação de Einstein média completa, incluindo a perturbação da métrica e os termos de segunda ordem; não basta usar apenas (\langle T^{(2)}_{\mu\nu}\rangle).

**Evidência que motiva:** o cálculo de modulação já mostra termo de fonte linear oscilatório e energia média quadrática positiva; a literatura de Isaacson também associa a energia efetiva de ondas de alta frequência a termos quadráticos médios.

**Consequência mensurável:** variar (\epsilon) em uma solução acoplada e medir a inclinação (d\log|\mathcal B|/d\log\epsilon\), que deve tender a 2 em regime perturbativo; medir também a dependência com (k_{\rm phys}/H).

**O que refutaria:** termo linear médio não removido após definição correta da média; inclinação assintótica diferente de 2 em regime comprovadamente perturbativo; ou cancelamento quadrático exato demonstrado por simetria.

### C4 — Cruzamento espectral dependente da época, não uma equação de estado universal

**Estado: CONJECTURA de benchmark; NÃO é ainda previsão do setor métrico nano-oscilante.**

**Enunciado preciso:** para a família de estados Hadamard excitados usada no benchmark, existe uma curva (k_c^*(\eta)) que satisfaz (Delta p(k_c^*,\eta)=0). A curva depende do tempo e não pode ser substituída por um único (w_\Delta) constante.

**Evidência que motiva:** em (eta=1,2) e (1,5), os valores tabulados mudam de sinal entre (k_c=2) e (4); em (eta=2), todos os pontos tabulados são positivos. A malha atual é grosseira e não localiza a raiz.

**Consequência mensurável:** executar varredura mais densa em (k_c), localizar (k_c^*(\eta)) por bracket e comparar sua evolução com (a(\eta)), (H(\eta)) e (m).

**O que refutaria:** inexistência de raiz na região expandida, múltiplas raízes sem a estrutura conjecturada ou ausência de tendência temporal reprodutível. Mesmo confirmada, a curva pertence ao benchmark de estados quânticos, não à métrica nano-oscilante, até que o acoplamento seja derivado.

### C5 — Separação entre escala física fixa e escala comóvel

**Estado: CONJECTURA discriminável / questão em aberto do modelo.**

**Enunciado preciso:** uma hipótese de microestrutura com comprimento físico preferencial constante (\lambda_*\) exige que o pico espectral comóvel acompanhe (k_*(t)=2\pi a(t)/\lambda_*). Uma estrutura congelada em coordenadas comóveis, ao contrário, tem (k_*) constante e comprimento físico proporcional a (a(t)). As duas hipóteses produzem evoluções diferentes.

**Evidência que motiva:** a normalização FLRW do próprio projeto e a dependência (k_{\rm phys}=k/a); a escala (k_c) dos cálculos Hadamard não foi ainda calibrada em SI.

**Consequência mensurável:** obter o espectro de dois pontos da perturbação geométrica em épocas diferentes e testar se o pico comóvel escala como (a(t)) ou permanece fixo.

**O que refutaria:** ausência de pico físico estável para a hipótese de escala fixa, ou evolução observada do pico incompatível com a lei correspondente. O teste exige primeiro uma dinâmica que produza o espectro.

## 4. Relações físicas de referência e ressonâncias

A relação de dispersão local do escalar canônico é (\omega_k^2=k_{\rm phys}^2+m^2). Para modos relativísticos, (k_{\rm phys}\gg m), a pressão média isotropizada aproxima (\rho/3); para modos não relativísticos, aproxima zero. Isso é comportamento conhecido de campos escalares oscilantes e não indica energia escura.

A condição (2\omega_k\simeq n\Omega) é uma condição de ressonância paramétrica a investigar quando houver coeficientes periódicos temporais. Ela não é consequência das cinco fases do algoritmo nem dos gaps de seleção da Etapa 307.

O principal diagrama de escalas a construir deve conter:
- (H): taxa de expansão;
- (k/a): número de onda físico;
- (m): massa do campo;
- (\Lambda_{\rm EFT}): cutoff físico derivado, não escolhido por conveniência;
- (\Omega): frequência da modulação temporal;
- (\epsilon): amplitude adimensional da perturbação;
- (\ell_{\rm coh}): comprimento de coerência;
- (\lambda_*): eventual escala física preferencial.

A janela de validade precisa satisfazer, quando aplicável, (H\ll k/a\ll\Lambda_{\rm EFT}). A existência de uma janela não é garantida; deve ser demonstrada após normalização canônica e cálculo da escala de unitariedade.

## 5. Literatura-escudo: o que já é conhecido e o que permanece específico

### 5.1 Isaacson e ondas gravitacionais de alta frequência

**Conhecido:** Isaacson (1968), Parts I e II, desenvolve óptica geométrica e tensor energia-momento efetivo médio para ondas gravitacionais de alta frequência sobre fundo cuja curvatura varia em escala maior. A separação entre comprimento de onda, janela de média e escala de curvatura é central. A energia efetiva aparece quadraticamente na perturbação e em suas derivadas.

**Implicação para este projeto:** “métrica oscilatória”, “média de alta frequência” e “backreaction quadrática” não são, isoladamente, novidade. O projeto deve mostrar uma solução concreta, sua escala, estado, espectro, regime de validade e diferenças quantitativas em relação ao limite de Isaacson. Uma escala de 1 nm não decorre do formalismo.

Referências: R. A. Isaacson, *Phys. Rev.* 166 (1968), 1263–1271, DOI 10.1103/PhysRev.166.1263; 1272–1280, DOI 10.1103/PhysRev.166.1272.

### 5.2 Backreaction cosmológico e médias relativísticas

**Conhecido:** a média das equações de Einstein não coincide, em geral, com as equações de Einstein aplicadas à métrica média. A magnitude e a interpretação da backreaction dependem da prescrição de média, domínio, gauge, matéria e observável. Buchert e a gravidade macroscópica de Zalaletdinov são abordagens distintas; a revisão de Schander e Thiemann (2021) discute abordagens clássicas, semiclássicas e quânticas.

**Implicação:** média nula de uma oscilação linear não significa backreaction nula. É preciso construir a métrica perturbada em primeira ordem, impor os vínculos e projetar a equação completa de segunda ordem no setor homogêneo.

Referência: S. Schander e T. Thiemann, “Backreaction in Cosmology”, *Frontiers in Astronomy and Space Sciences* 8 (2021), 692198, DOI 10.3389/fspas.2021.692198; T. Buchert, “Backreaction Issues in Relativistic Cosmology and the Dark Energy Debate”, arXiv:gr-qc/0612166.

### 5.3 Gravidade emergente e gravidade induzida

**Conhecido:** Sakharov propôs que termos gravitacionais efetivos, incluindo Einstein–Hilbert e termos de curvatura superior, podem surgir na ação efetiva após integrar flutuações quânticas da matéria. Modelos análogos em fluidos e condensados mostram como descrições geométricas efetivas podem emergir em certos regimes, sem demonstrar que o espaço-tempo real seja um meio material.

**Implicação:** chamar o espaço de “meio oscilante” não estabelece gravidade emergente. Seria necessário identificar graus de liberdade microscópicos, ação, simetrias, acoplamento universal, limite de baixa energia e controle do termo cosmológico induzido. O problema da constante cosmológica permanece, não é resolvido por uma analogia.

Referências: A. D. Sakharov (1967), “Vacuum quantum fluctuations in curved space and the theory of gravitation”; S. L. Adler, *Rev. Mod. Phys.* 54 (1982), 729, DOI 10.1103/RevModPhys.54.729; C. Barceló, S. Liberati e M. Visser, “Analogue Gravity”, *Living Reviews in Relativity*, revisão atualizada em 2026, DOI 10.1007/s41114-026-00064-9.

### 5.4 Espuma de Wheeler

**Conhecido:** a espuma do espaço-tempo de Wheeler é uma ideia de gravidade quântica associada a flutuações geométricas/topológicas fortes na escala de Planck. Carlip (2023) revisa implementações teóricas e possibilidades de teste, destacando que não há uma descrição universalmente aceita.

**Implicação:** 1 nm está cerca de 26 ordens de grandeza acima do comprimento de Planck. Uma oscilação nanométrica clássica ou efetiva não é automaticamente espuma quântica. O elo entre essas escalas precisaria de uma dinâmica multiescala derivada.

Referência: S. Carlip, “Spacetime foam: a review”, *Reports on Progress in Physics* 86 (2023), 066001, DOI 10.1088/1361-6633/acceb4.

### 5.5 Efeito Casimir

**Conhecido:** a força Casimir resulta da resposta de campos quânticos às condições de contorno e à resposta eletromagnética dos materiais; geometria, dispersão, temperatura e propriedades dos corpos importam. O efeito dinâmico envolve condições de contorno dependentes do tempo e pode produzir excitações.

**Implicação:** uma anomalia Casimir não demonstraria, isoladamente, oscilação métrica do espaço-tempo. Uma previsão do projeto teria de calcular a correção geométrica ao propagador/modos, separar-na das propriedades materiais, temperatura, rugosidade e geometria de fronteira, e apresentar uma dependência em distância ou frequência que não seja absorvida por incertezas convencionais.

Referências: G. Bimonte, T. Emig, N. Graham e M. Kardar, “Something Can Come of Nothing: Surface Approaches to Quantum Fluctuations and the Casimir Force”, *Annual Review of Nuclear and Particle Science* 72 (2022), 93–118, DOI 10.1146/annurev-nucl-111119-012402; V. Dodonov, “Fifty Years of the Dynamical Casimir Effect”, *Physics* 2 (2020), 67–104, DOI 10.3390/physics2010007.

## 6. Síntese de status

| Afirmação | Classificação | Justificativa |
|---|---|---|
| A rotina homologada cobre 80/80 macrocélulas em (s=21), profundidade 10 | **DEMONSTRADO no escopo computacional** | CI 49748211489 e 49754532623; 9.270 folhas, zero inconclusivas |
| A seleção adaptativa é não uniforme na árvore observada | **DEMONSTRADO no escopo computacional** | 9.190 decisões, contagens e gaps da Etapa 307 |
| (s) representa uma escala física nanométrica | **FALSO como leitura dos dados atuais** | (s) apenas escala a caixa de amplitudes do verificador |
| O modelo físico tem uma ressonância paramétrica | **EM ABERTO** | Não há espectro Floquet físico completo e auditado |
| A isotropização reduz anisotropia RMS como (N^{-1/2}) | **CONJECTURA** | Requer ensemble com correlações controladas |
| A backreaction homogênea começa em (O(\epsilon^2)) após média linear nula | **EXPECTATIVA PADRÃO; aplicação completa EM ABERTO** | Exige equação de Einstein média completa |
| Existe uma escala física preferencial de 1 nm no modelo | **EM ABERTO** | Falta derivação e normalização em SI |
| O Espaço Nano-Oscilante explica energia escura | **NÃO DEMONSTRADO** | Sem solução acoplada, média completa e confronto observacional |
| Equivalência entre ADM completa e ação cúbica | **EM ABERTO** | Não é objeto desta investigação; pendência preservada |

## 7. Programa de testes recomendado

1. **Convergência da escala computacional:** obter (d_*(s)) para uma sequência de (s), com a mesma rotina, fase, precisão e domínio. Separar custo do verificador de qualquer escala física.
2. **Ensemble de direções:** gerar campos com (N) direções e fases controladas; medir densidade, fluxo médio, tensor de tensão, quadrupolo e RMS anisotrópico.
3. **Sistema acoplado:** resolver Einstein–matéria em primeira ordem, impor vínculos e propagar as restrições; calcular a fonte média de segunda ordem.
4. **Floquet físico:** construir matriz reduzida após eliminar gauge e vínculos; aumentar o número de harmônicos até convergência; mapear bandas em ((k,\Omega)).
5. **Calibração de escala:** definir se 1 nm é comprimento físico, comóvel, de Compton ou de coerência; converter para SI e confrontar com (H), massa e cutoff.
6. **Benchmark quântico:** refinar (k_c^*(\eta)) no cálculo Hadamard sem retroação; tratá-lo como benchmark separado até derivar o acoplamento ao setor geométrico.
7. **Observável local:** calcular a correção geométrica a um observável Casimir/óptico com materiais reais e parâmetros de laboratório; estimar se o sinal supera incertezas conhecidas.

## 8. Conclusão

Os resultados homologados fornecem uma base computacional robusta para estudar a geometria da região de parâmetros codificada e revelam assimetrias da heurística, dependência de escala e sensibilidade da resposta espectral em benchmarks físicos. Eles não demonstram uma estrutura métrica nanométrica nem uma nova lei física. O caminho mais promissor é transformar as conjecturas C1–C5 em problemas quantitativos com soluções acopladas, espectros, médias definidas e observáveis refutáveis.

**Não se reivindica originalidade ou prioridade.** As conjecturas são hipóteses de trabalho a confrontar com literatura adicional antes de qualquer alegação de novidade.
