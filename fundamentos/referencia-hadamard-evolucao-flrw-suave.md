# Referência Hadamard construída por evolução FLRW suave

## Objetivo

Construir um estado de referência Hadamard de forma independente das truncagens WKB4/WKB6, no mesmo fundo local \(a(\eta)=\eta^2\) a partir de \(\eta=1\). A construção usa um passado estático e uma transição infinitamente diferenciável.

## Fundo global suave

Defina \(t=\eta-\tfrac12\) e
\[
s(t)=
\begin{cases}
0,&t\le0,\\[2mm]
\dfrac{e^{-1/t}}{e^{-1/t}+e^{-1/(1-t)}},&0<t<1,\\[3mm]
1,&t\ge1.
\end{cases}
\]
A função \(s\) é \(C^\infty\), plana nos extremos. Tome
\[
a(\eta)=1+s(\eta-\tfrac12)(\eta^2-1).
\]
Então \(a=1\) para \(\eta\le\tfrac12\), \(a>0\) em toda a linha temporal, \(a=\eta^2\) para \(\eta\ge1\), e a junção é \(C^\infty\).

A métrica espacialmente plana \(ds^2=a(\eta)^2(-d\eta^2+d\mathbf x^2)\) é suave e globalmente hiperbólica, com \(\eta\in\mathbb R\). O campo considerado é livre, escalar, massivo \(m=1\) e minimamente acoplado.

## Estado de referência

Na região passada estática \(a=1\), o modo canônico \(v_k=a\varphi_k\) satisfaz
\[
v_k''+(k^2+1)v_k=0.
\]
Escolhemos o vácuo de Minkowski:
\[
v_k(\tfrac12)=\frac{1}{\sqrt{2\sqrt{k^2+1}}},
\qquad
v_k'(\tfrac12)=-i\sqrt{k^2+1}\,v_k(\tfrac12).
\]
O vácuo de Minkowski é Hadamard na região estática. Pela propagação da condição Hadamard sob a evolução da equação de Klein–Gordon em espaço-tempo suave e globalmente hiperbólico, o estado evoluído continua Hadamard. Assim, o estado em \(\eta=1\) é uma referência Hadamard matematicamente justificada. Essa conclusão decorre do teorema de propagação, não da integração numérica.

## Comparação modal com WKB4 e WKB6

No instante \(\eta=1\), a geometria coincide com \(a=\eta^2\). Comparamos os dados WKB4 e WKB6 com os modos da referência evoluída. Se \(f_k\) é o modo WKB e \(g_k\) a referência,
\[
g_k=\alpha_k f_k+\beta_k f_k^*,\qquad
\beta_k=\frac{W[f_k,g_k]}{i},
\]
onde \(W[f,g]=fg'-f'g\).

Integramos o sistema modal da região estática até \(\eta=1\) para \(2\le k\le32\), usando DOP853. Duas resoluções independentes, com passo máximo \(h\) e \(h/2\), foram comparadas. O corte superior foi deliberadamente reduzido: a primeira exploração até \(k=2048\) produziu um ajuste dominado por erro numérico de integração e foi descartada como diagnóstico UV.

## Resultados numéricos

CI aprovada: [run 49642106201](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49642106201).

| \(k\) | \(|\beta_{\mathrm{WKB4}}|\) | \(|\beta_{\mathrm{WKB6}}|\) | \(|\beta_4-\beta_6|\) |
|---:|---:|---:|---:|
| 8 | \(6.872534625528\times10^{-2}\) | \(6.872355288053\times10^{-2}\) | \(2.090301239451\times10^{-6}\) |
| 16 | \(9.246873300200\times10^{-3}\) | \(9.246847021854\times10^{-3}\) | \(3.042289873920\times10^{-8}\) |
| 32 | \(1.810179213297\times10^{-3}\) | \(1.810178751747\times10^{-3}\) | \(4.680399714531\times10^{-10}\) |

- Erro Wronskiano da referência: \(2.887\times10^{-15}\).
- Erro das identidades de Bogoliubov WKB4/WKB6: \(2.998\times10^{-15}\) e \(3.109\times10^{-15}\).
- Variação relativa máxima de \(\beta\) ao reduzir \(h\) pela metade: \(1.190\times10^{-11}\) em ambos os casos.
- Avaliações RHS: 4826 (passo \(h\)) e 8654 (passo \(h/2\)).

A comparação mostra que os dados WKB4 e WKB6 diferem da referência nos modos finitos amostrados, e que a diferença entre as duas preparações diminui fortemente de \(k=8\) a \(k=32\). **Não** ajustamos uma lei assintótica a essa faixa e não inferimos regularidade microlocal a partir desses três pontos.

## Interpretação e limites

1. A existência da referência Hadamard é analítica: vácuo de Minkowski no passado estático mais propagação em geometria suave.
2. A integração numérica verifica a implementação modal, a normalização e a estabilidade da comparação sob refinamento; não prova o teorema Hadamard.
3. A faixa \(2\le k\le32\) é finita. Os valores de \(\beta\) não certificam nem refutam, por si, a suavidade da diferença dos bidistribucionais.
4. A classificação das preparações adiabáticas finitas permanece regida pelo resultado de Pirk para Robertson–Walker espacialmente plano: Hadamard exige ordem adiabática infinita, não WKB4 ou WKB6.
5. Não há retroação, espectro cosmológico observado, nem derivação do fundo a partir do mecanismo nano-oscilante.

## Reprodutibilidade

Verificador: verificadores/referencia_hadamard_evolucao_flrw.py. Workflow: .github/workflows/referencia-hadamard-evolucao-flrw.yml. CI: [49642106201 — success](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49642106201).


## Referências matemáticas

- K.-T. Pirk, “Hadamard states and adiabatic vacua”, *Physical Review D* 48, 3779–3783 (1993), DOI [10.1103/PhysRevD.48.3779](https://doi.org/10.1103/PhysRevD.48.3779). Para Robertson–Walker espacialmente plano, a classe de vácuos adiabáticos de campo escalar é Hadamard se e somente se de ordem infinita.
- W. Junker e E. Schrohe, “Adiabatic vacuum states on general spacetime manifolds: Definition, construction, and physical properties”, *Annales Henri Poincaré* 3, 1113–1181 (2002), DOI [10.1007/s000230200001](https://doi.org/10.1007/s000230200001). Formulação por wavefront sets de Sobolev e construção de estados adiabáticos.
- M. J. Radzikowski, “Micro-local approach to the Hadamard condition in quantum field theory on curved space-time”, *Communications in Mathematical Physics* 179, 529–553 (1996), DOI [10.1007/BF02100096](https://doi.org/10.1007/BF02100096). Caracterização microlocal da condição Hadamard e propagação de singularidades.
