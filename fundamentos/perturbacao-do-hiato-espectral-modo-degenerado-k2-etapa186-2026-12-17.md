# Perturbação do hiato espectral: degenerescência do primeiro modo e (k=2)

**Estado:** derivação perturbativa formal para o problema contínuo periódico; comparação numérica discreta em andamento.  
**Não é:** demonstração de instabilidade cosmológica, backreaction ou resultado universal para perfis arbitrários.

## 1. Problema contínuo

Considere o quociente de Rayleigh periódico em (0\le x<2\pi):

[
\lambda_1(\varepsilon)=
\inf_{u\not\equiv\mathrm{const}}
\frac{\int_0^{2\pi}e^{\varepsilon f(x)}|u'(x)|^2\,dx}
{\int_0^{2\pi}e^{3\varepsilon f(x)}|u(x)-\bar u_\varepsilon|^2\,dx},
\qquad f(x)=\cos(kx),
]
onde (\bar u_\varepsilon) é a média ponderada. Em (\varepsilon=0), o primeiro autovalor positivo é (1), com autoespaço degenerado gerado por (e^{ix}) e (e^{-ix}).

Escreva (N_\varepsilon(u,v)=\int e^{\varepsilon f}u'\overline{v'}\) e (M_\varepsilon(u,v)=\int e^{3\varepsilon f}u\overline v\). Para uma base de Fourier normalizada, a matriz da perturbação de primeira ordem no autoespaço (n=\pm1), após subtrair (\lambda_0 M'_0), tem elementos

[
C_{mn}=(mn-3)\widehat f(m-n),\qquad m,n\in\{1,-1\}.
]

Como (\widehat f(0)=0) e (\widehat f(\pm k)=1/2), seguem dois casos.

## 2. Modo (k=2): divisão linear da degenerescência

Para (k=2), os modos (+1) e (-1) são acoplados diretamente:

[
C=
\begin{pmatrix}
0&-2\\
-2&0
\end{pmatrix}.
]

Seus autovalores são (+2) e (-2). A ramificação inferior do primeiro autovalor, para (\varepsilon>0) pequeno, portanto satisfaz

[
\boxed{\lambda_1(\varepsilon)=1-2\varepsilon+O(\varepsilon^2).}
]

O coeficiente linear previsto é (-2). Para (\varepsilon<0), a ramificação inferior troca de autovetor; o hiato mínimo é esperado comportar-se como (1-2|\varepsilon|+O(\varepsilon^2)).

## 3. Modos (k=1,3,4): ausência de acoplamento direto em primeira ordem

Para esses valores, (\widehat f(2)=0), portanto o elemento fora da diagonal que liga (+1) a (-1) é nulo. Os elementos diagonais também são nulos porque (\widehat f(0)=0). Assim, a matriz de primeira ordem restrita ao autoespaço degenerado é zero:

[
\lambda_1(\varepsilon)=1+O(\varepsilon^2),
\qquad k\in\{1,3,4\}.
]

Isso explica por que a amostra (k=2) apresenta queda linear muito maior do que os outros modos. Não determina, por si só, o sinal nem o coeficiente da correção quadrática para (k=1,3,4).

## 4. Comparação com o experimento discreto

A matriz usada na etapa 185 é

[
H_N=W^{-1/2}D^TKDW^{-1/2},\qquad
W=\operatorname{diag}(e^{3\phi}),\quad
K=\operatorname{diag}(e^{\phi}),
]
com (\phi_j=\varepsilon\cos(kx_j)) e grade Fourier ímpar. A restrição a (N) ímpar remove o modo espúrio de Nyquist da derivada real.

A regressão numérica atual testa monotonicidade em (\varepsilon\in\{0,0.01,0.03,0.05,0.10\}), para (k=1,2,3,4), em (N=41). A previsão perturbativa mais forte e específica é testar a inclinação unilateral

[
\frac{1-\lambda_{1,N}(\varepsilon)}{\varepsilon}\longrightarrow 2
\quad (\varepsilon\downarrow0),\qquad k=2,
]
e verificar que a mesma razão tende a zero para (k=1,3,4).

A CI #19 homologou a regressão anterior (k=1,2). A ampliação para quatro modos e qualquer teste novo de inclinação precisam de execução de CI própria.

## 5. Limites e próximos controles

1. Fazer a extrapolação (\varepsilon\to0^+) para vários (N) ímpares e distinguir erro espectral de erro de truncamento.
2. Verificar o mesmo coeficiente com uma formulação independente do quociente de Rayleigh, não apenas pela rotina que monta (H_N).
3. Tratar explicitamente a mudança de ramo para (\varepsilon<0).
4. Calcular os coeficientes de segunda ordem para (k=1,3,4) antes de afirmar uma ordenação geral.
5. Não converter o hiato adimensional do operador de difusão em taxa física sem introduzir escala dimensional e justificar o modelo físico.

**Conclusão delimitada:** a queda excepcional em (k=2) tem uma explicação analítica de primeira ordem: o perfil (\cos(2x)) acopla diretamente os dois modos fundamentais degenerados (e^{\pm ix}). Para (k=1,3,4), esse acoplamento direto inexiste e a primeira correção é de ordem pelo menos (\varepsilon^2).

## 6. Situação da validação automatizada

Os testes de inclinação foram adicionados em `simulacoes/test_etapa185_fluxo_calor_geometrico.py` no commit `146317f0050d228079cc4b45cbdc0f4efc5e2ab4`. A CI correspondente ainda não foi localizada/confirmada; portanto, a previsão analítica está derivada, mas o novo teste automatizado não deve ser marcado como homologado.

### Inclinações numéricas preliminares em N=41

Uma reprodução independente local da matriz simétrica fornece, em ε=0,0025, os quocientes (1−λ₁,N)/ε:

| k | (1−λ₁,N)/ε |
|---:|---:|
| 1 | 0,0020833 |
| 2 | 1,9974922 |
| 3 | 0,0102497 |
| 4 | 0,0079165 |

Os valores são compatíveis com a previsão de inclinação unilateral 2 para k=2 e zero em primeira ordem para k=1,3,4. São números de uma discretização N=41 e um único ε pequeno, não uma extrapolação rigorosa ε→0 nem substituto da CI.


## 7. Simetria exata em ε e estrutura da cúspide

A igualdade entre amplitudes opostas não é apenas uma coincidência dos valores testados. No problema contínuo periódico, a translação
[
(Tu)(x)=u\left(x+\frac{\pi}{k}\right)
]
leva
[
\cos\left(k\left(x+\frac{\pi}{k}\right)\right)=-\cos(kx).
]
Como a translação é unitária em (L^2(S^1)), preserva as condições periódicas e transporta simultaneamente as formas ponderadas de numerador e denominador, os operadores generalizados para (+ε) e (-ε) são unitariamente equivalentes. Portanto,
[
\boxed{\lambda_1(\varepsilon,k)=\lambda_1(-\varepsilon,k)}
]
para o problema contínuo definido neste documento.

Combinando a paridade exata com a matriz de primeira ordem do caso (k=2), a menor ramificação tem uma cúspide:
[
\lambda_1(\varepsilon,2)=1-2|\varepsilon|+O(\varepsilon^2).
]
Para (k=1,3,4), a paridade e o anulamento da matriz de primeira ordem são compatíveis com uma expansão iniciando em ordem ε²; os coeficientes quadráticos ainda não foram calculados.

A CI #22 verifica a simetria numericamente na discretização (N=41) para (k=1,2,3,4). A prova por translação acima é contínua; a CI é um teste de regressão da implementação discreta, não a prova dessa equivalência analítica.


## 8. Coeficientes de segunda ordem para k=1,3,4

É possível avançar além do termo (O(\varepsilon^2)) por perturbação de formas generalizadas. Escreva
[
N_\varepsilon=N_0+\varepsilon N_1+\varepsilon^2N_2+O(\varepsilon^3),qquad
M_\varepsilon=M_0+\varepsilon M_1+\varepsilon^2M_2+O(\varepsilon^3),
]
com (N_\varepsilon(u,v)=\int e^{\varepsilon f}u'\bar v'\) e
(M_\varepsilon(u,v)=\int e^{3\varepsilon f}u\bar v\). Na base de Fourier,
[
(N_1-M_1)_{mn}=(mn-3)\widehat f(m-n),
quad
(N_2-M_2)_{mn}=\frac{mn-9}{2}\widehat{f^2}(m-n).
]
Para (f=\cos(kx)), (widehat f(\pm k)=1/2), (widehat{f^2}(0)=1/2) e (widehat{f^2}(\pm2k)=1/4).

Como a matriz de primeira ordem no subespaço (P=\operatorname{span}\{e^{ix},e^{-ix}\}) é nula para k=1,3,4, a matriz efetiva de segunda ordem é
[
K=P(N_2-M_2)P-
P(N_1-M_1)Q\,[Q(N_0-M_0)Q]^{-1}Q(N_1-M_1)P,
]
onde (Q=I-P) e o inverso é tomado no complemento do autoespaço degenerado. O segundo termo inclui o acoplamento virtual aos modos de Fourier fora de (n=\pm1); omiti-lo daria coeficientes incorretos.

A avaliação dos poucos modos acoplados fornece:
[
K_{k=1}=\begin{pmatrix}1/6&1\\1&1/6\end{pmatrix},
qquad
K_{k=3}= -\frac{41}{10}I,
qquad
K_{k=4}= -\frac{19}{6}I.
]
Assim, o menor ramo (hiato) tem:
[
\boxed{
\lambda_1(\varepsilon,1)=1-\frac56\varepsilon^2+O(\varepsilon^4),
}
]
[
\boxed{
\lambda_1(\varepsilon,3)=1-\frac{41}{10}\varepsilon^2+O(\varepsilon^4),
\qquad
\lambda_1(\varepsilon,4)=1-\frac{19}{6}\varepsilon^2+O(\varepsilon^4).
}
]
A escrita (O(\varepsilon^4)), em vez de (O(\varepsilon^3)), usa a simetria exata (lambda_1(\varepsilon,k)=lambda_1(-\varepsilon,k)) já demonstrada por translação de meia-período. Para k=1, a matriz efetiva já separa os dois ramos em segunda ordem; escolhe-se o autovalor inferior (-5/6). Para k=3,4, a matriz de segunda ordem permanece escalar no subespaço fundamental; uma eventual separação entre os dois ramos pode ocorrer em ordens superiores.

### Checagem numérica independente

A discretização espectral em grade ímpar N=81 foi avaliada em três amplitudes. A tabela mostra ((\lambda_{1,N}(\varepsilon,k)-1)/\varepsilon^2):

| k | ε=0,01 | ε=0,005 | ε=0,0025 | previsão |
|---:|---:|---:|---:|---:|
| 1 | −0,833274 | −0,833318 | −0,833330 | −5/6 |
| 3 | −4,098308 | −4,099577 | −4,099894 | −41/10 |
| 4 | −3,165842 | −3,166460 | −3,166615 | −19/6 |

A aproximação converge para os coeficientes previstos quando ε diminui. Foi acrescentado teste de regressão que exige erro inferior a 0,002 na menor amplitude e melhoria em relação à maior amplitude. Trata-se de validação numérica finita da implementação, não de substituto para a derivação perturbativa.

**Escopo:** os coeficientes pertencem ao problema contínuo periódico unidimensional de autovalor generalizado definido neste documento e à sua discretização espectral. Não são, sem identificação de escala e equações dinâmicas adicionais, taxas físicas ou previsões cosmológicas.


### Homologação do teste de segunda ordem

A CI da Etapa 185 acionada pelo commit do novo teste foi concluída:
- run `50159119982`;
- job `tests`, conclusão `success`;
- etapa `Run Etapa 185 regression tests`, conclusão `success`.

A suíte passou com o teste adicional dos coeficientes (c_1=-5/6), (c_3=-41/10), (c_4=-19/6). A CI confirma a execução dos testes numéricos da implementação; a derivação dos coeficientes permanece uma demonstração analítica separada.


## 9. Controle de convergência em grades ímpares para os coeficientes de segunda ordem

A checagem anterior comparava os coeficientes em uma única resolução N=81. Foi acrescentado um teste que calcula, para k=1,3,4 e ε=0,0025, a estimativa discreta (λ₁,N−1)/ε² em N=41,61,81 e exige dispersão máxima inferior a 10⁻⁷ entre as três grades. O teste verifica que a estimativa do coeficiente não depende de modo relevante da resolução espectral nessa faixa; não substitui o limite ε→0 nem a derivação analítica.

O teste foi incorporado a `simulacoes/test_etapa185_fluxo_calor_geometrico.py` no commit `c7f99bae4ba2fb756b1ba21e085ee67373af3ab2`. A suíte passa a conter 19 testes. A CI correspondente ainda não foi localizada para esse commit; portanto, o novo controle está publicado, mas não homologado.


### CI do controle de convergência em grades ímpares

A CI Etapa 185 foi concluída com sucesso: run `50161828862` (#24), job `tests`, commit testado `c7f99bae4ba2fb756b1ba21e085ee67373af3ab2`. O log confirma **19 testes executados, 19 aprovados**, incluindo `test_second_order_gap_coefficients_converge_on_odd_grids`. A nova checagem compara N=41,61,81 para k=1,3,4 e ε=0,0025. Isso valida a estabilidade da estimativa discreta entre essas resoluções; não demonstra uniformidade para N arbitrário nem substitui a expansão analítica contínua.


## 10. Exploração numérica do termo quadrático no ramo inferior para k=2

Para k=2, a perturbação de primeira ordem atua no autoespaço fundamental degenerado e separa os ramos. Para ε>0, a previsão já estabelecida é λ₁(ε,2)=1−2ε+O(ε²); pela simetria de amplitude, a forma bilateral é 1−2|ε|+O(ε²). A questão seguinte é o coeficiente do termo quadrático no ramo inferior.

Defini a estimativa unilateral

\[
 c_2(\varepsilon)=\frac{\lambda_1(\varepsilon,2)-1+2\varepsilon}{\varepsilon^2},\qquad \varepsilon>0.
\]

Uma varredura independente em grades ímpares N=41,61,81,101 produziu, para cada resolução, praticamente os mesmos valores:

| ε | c₂(ε) aproximado |
|---:|---:|
| 0,02000 | 1,0240931 |
| 0,01000 | 1,0122720 |
| 0,00500 | 1,0061929 |
| 0,00250 | 1,0031107 |
| 0,00125 | 1,0015589 |

Os dados são compatíveis com c₂(ε)→1, sugerindo a expansão unilateral

\[
\lambda_1(\varepsilon,2)=1-2\varepsilon+\varepsilon^2+o(\varepsilon^2),\quad \varepsilon\downarrow0,
\]

e, usando a simetria exata ε↦−ε, com 1−2|ε|+ε²+o(ε²) bilateralmente. **Status registrado na seção 10, antes da derivação da seção 11:** naquela etapa, a expressão era apenas uma conjectura apoiada por evidência numérica. A seção 11 fornece posteriormente a derivação analítica do coeficiente +1. A tabela continua sendo uma checagem numérica independente, não a prova.

Foi adicionado `test_k2_one_sided_quadratic_coefficient_approaches_one` à suíte `simulacoes/test_etapa185_fluxo_calor_geometrico.py`. O teste verifica que a estimativa em ε=0,00125 fica a menos de 0,002 de 1 e melhora em relação a ε=0,01. Commit do teste: `55392f8aad77a18e78cf8cd675ccb68c39cbe306`. A CI desse commit ainda não foi localizada no momento deste registro.


### CI do teste quadrático unilateral para k=2

A CI Etapa 185 foi concluída com sucesso: run `50162565301` (#25), job `tests`, commit testado `55392f8aad77a18e78cf8cd675ccb68c39cbe306`. O passo `Run Etapa 185 regression tests` terminou com `success`; a suíte completa foi executada sem falhas. Isso homologa o teste numérico de aproximação de c₂(ε) a 1, não a conjectura analítica do coeficiente quadrático.


## 11. Derivação analítica do coeficiente quadrático para k=2

A conjectura numérica da seção 10 pode ser resolvida por perturbação do problema generalizado, desde que se mantenha a dependência do parâmetro espectral λ na segunda ordem.

Na base de Fourier (e_n(x)=e^{inx}), o lápis generalizado é (L(\varepsilon,\lambda)=A_\varepsilon-\lambda B_\varepsilon), com
[
(A_\varepsilon)_{mn}=mn\,\widehat{e^{\varepsilon f}}(m-n),\qquad
(B_\varepsilon)_{mn}=\widehat{e^{3\varepsilon f}}(m-n),\qquad f=\cos(2x).
]
Escreva
[
\lambda=1+\varepsilon\lambda^{(1)}+\varepsilon^2\lambda^{(2)}+o(\varepsilon^2).
]
O autoespaço fundamental é (P=\operatorname{span}\{e_1,e_{-1}\}), e (Q=I-P). No primeiro nível,
[
P(A_1-B_1)P=
\begin{pmatrix}0&-2\\-2&0\end{pmatrix}.
]
Para o ramo inferior, (\lambda^{(1)}=-2), com vetor próprio (v_+=(1,1)/\sqrt2).

Na segunda ordem, a matriz efetiva sobre P é
[
K_{\lambda^{(1)}}=
P(A_2-B_2-\lambda^{(1)}B_1)P
-
P(A_1-B_1)Q\,[Q(A_0-B_0)Q]^{-1}Q(A_1-B_1)P.
]
O termo com (\lambda^{(1)}B_1) é indispensável: ele surge da expansão de (\lambda B_\varepsilon) e não pode ser omitido em uma perturbação generalizada.

Para (f=\cos(2x)), temos (\widehat f(\pm2)=1/2), (\widehat{f^2}(0)=1/2), e (\widehat{f^2}(\pm2)=0). Logo,
[
P(A_2-B_2)P=-2I,\qquad
PB_1P=\begin{pmatrix}0&3/2\\3/2&0\end{pmatrix}.
]
Além disso, o único modo Q diretamente acoplado a (e_1) é (e_3), mas
[
(A_1-B_1)_{3,1}=(3\cdot1-3)\widehat f(2)=0;
]
analogamente, o acoplamento de (e_{-1}) a (e_{-3}) é nulo. Portanto, o termo de Schur com Q desaparece nesta ordem. Como (\lambda^{(1)}=-2),
[
K_{-2}=-2I+2PB_1P
=\begin{pmatrix}-2&3\\3&-2\end{pmatrix}.
]
O vetor (v_+) tem autovalor (+1), enquanto o vetor ortogonal ((1,-1)/\sqrt2) tem autovalor (-5). O ramo inferior de primeira ordem seleciona (v_+), portanto
[
\boxed{\lambda_1(\varepsilon,2)
=1-2\varepsilon+\varepsilon^2+o(\varepsilon^2),
\quad \varepsilon\downarrow0.}
]
A equivalência unitária por translação de meia-período dá (\lambda_1(\varepsilon,2)=\lambda_1(-\varepsilon,2)). Assim, para o hiato mínimo bilateral,
[
\boxed{\lambda_1(\varepsilon,2)
=1-2|\varepsilon|+\varepsilon^2+o(\varepsilon^2).}
]

**Status atualizado:** o coeficiente quadrático (+1) está agora derivado analiticamente para o problema contínuo periódico especificado, não apenas conjecturado numericamente. A CI #25 valida a rotina numérica e seu teste de aproximação; ela não é a prova da expansão, que é a derivação de formas acima. A conclusão não se estende automaticamente a perfis (f) diferentes de (\cos(2x)), nem constitui previsão cosmológica ou taxa física dimensional.


## 12. Exploração de quarta ordem para k=1,3,4 — evidência numérica

Após estabelecer analiticamente os coeficientes de segunda ordem, investiguei o resíduo
\[
R_k(\varepsilon)=\frac{\lambda_1(\varepsilon,k)-1-c_{2,k}\varepsilon^2}{\varepsilon^4},
\]
com c₂,₁=−5/6, c₂,₃=−41/10 e c₂,₄=−19/6. A simetria exata em ε elimina potências ímpares da expansão do hiato mínimo. Para cada modo, ajustei R_k linearmente em ε²; o intercepto estima o coeficiente de quarta ordem.

Varredura: ε=0,015,…,0,05, grades ímpares N=81,121,161.

| modo k | intercepto N=81 | N=121 | N=161 |
|---:|---:|---:|---:|
| 1 | 0,596064 | 0,596065 | 0,596064 |
| 3 | 16,927147 | 16,927146 | 16,927145 |
| 4 | 8,252466 | 8,252463 | 8,252466 |

Os números são compatíveis com
\[
\lambda_1(\varepsilon,1)=1-\frac56\varepsilon^2
+0,59606\,\varepsilon^4+O(\varepsilon^6),
\]
\[
\lambda_1(\varepsilon,3)=1-\frac{41}{10}\varepsilon^2
+16,92715\,\varepsilon^4+O(\varepsilon^6),
\]
\[
\lambda_1(\varepsilon,4)=1-\frac{19}{6}\varepsilon^2
+8,25246\,\varepsilon^4+O(\varepsilon^6).
\]

**Classificação histórica da seção 12:** nesta etapa inicial, os coeficientes de quarta ordem eram apenas estimativas numéricas. A derivação analítica posterior para k=3,4 está registrada na seção 14 e substitui essa classificação nesses dois casos. Para k=1, o coeficiente continua apenas estimado numericamente.

Foi acrescentado o teste test_fourth_order_gap_coefficients_are_grid_stable à suíte Etapa 185. O teste refaz o ajuste em três grades e verifica estabilidade inter-grade e proximidade dos valores de referência. O commit do teste é 198c514854e4ec6165d4c81e04b8841932c01d4a.

### Observação sobre degenerescência

Os modos fundamentais +1 e −1 permanecem relacionados pela simetria de reflexão do perfil par cos(kx). A presente análise acompanha o menor autovalor positivo; não afirma uma separação de ramos em quarta ordem. Uma eventual decomposição dos autoespaços deve ser tratada com as simetrias do operador, e não inferida apenas de um ajuste escalar do hiato.


### CI do teste de estabilidade de quarta ordem

O teste foi executado com sucesso na CI Etapa 185: run `50163513106` (#26), job `tests`, commit `198c514854e4ec6165d4c81e04b8841932c01d4a`. O passo `Run Etapa 185 regression tests` terminou com `success`. A CI confirma a execução do teste de estabilidade inter-grade, não transforma os coeficientes estimados em valores analíticos exatos.



## 13. Justificativa branchwise da ordem O(ε⁴) para k=3,4

**Correção de precisão lógica:** a igualdade escalar λ₁(ε)=λ₁(−ε), isoladamente, não exclui um termo −c|ε|³ no menor autovalor. Portanto, ela não basta, por si só, para concluir O(ε⁴) após o termo quadrático em um problema ainda degenerado.

Para k=3 ou k=4, há uma estrutura adicional. Como f(x)=cos(kx), o operador generalizado preserva os subespaços de Fourier
[
mathcal H_r=overline{operatorname{span}}{e^{i(r+jk)x}:jinmathbb Z},
]
isto é, as classes de índices módulo k. Os modos e^{ix} e e^{-ix} pertencem a classes distintas para k≥3. Em cada uma dessas classes, o autovalor que parte de 1 é simples e permanece isolado para ε suficientemente pequeno. A translação T:u(x)↦u(x+π/k) preserva cada classe e leva o problema de ε a −ε. Logo, cada ramo isolado individualmente é par em ε; não apenas o mínimo dos dois ramos.

Consequentemente, para k=3,4, cada ramo admite expansão par local, e o resto após o termo quadrático é O(ε⁴), desde que se mantenha a hipótese de isolamento local do autovalor dentro de sua classe de Fourier. A degenerescência entre as duas classes não gera mistura, pois os blocos são invariantes e desacoplados.

Para k=1, os modos +1 e −1 pertencem à mesma classe módulo 1 e podem acoplar; de fato, a matriz efetiva de segunda ordem separa os ramos. O argumento por classes não se aplica a esse caso, cuja seleção do ramo inferior deve continuar baseada na redução perturbativa já apresentada.

**Escopo:** esta justificativa é para o operador periódico com perfil exatamente cos(kx), k=3,4. Não deve ser generalizada para perfis que acoplem classes de Fourier diferentes.


## 14. Coeficientes analíticos de quarta ordem para k=3,4

A estimativa numérica da seção 12 pode ser substituída por uma derivação formal exata para os ramos de Fourier que partem de (e^{ix}) (e, por simetria, de (e^{-ix})) quando (k=3,4).

Escreva os modos de uma classe como (n_j=1+jk), (j\in\mathbb Z), e expanda
[
e^{a\varepsilon\cos(kx)}
=\sum_{q\in\mathbb Z}c_q(a,\varepsilon)e^{iqkx},
\qquad
c_q(a,\varepsilon)=
\sum_{r\geq0}
\frac{(a\varepsilon/2)^{2r+|q|}}{r!(r+|q|)!}.
]
Na base de Fourier, o problema generalizado tem matrizes
[
N_{j\ell}=n_jn_\ell c_{j-\ell}(1,\varepsilon),
\qquad
M_{j\ell}=c_{j-\ell}(3,\varepsilon),
\qquad
N(\varepsilon)v=\lambda(\varepsilon)M(\varepsilon)v.
]
Fixamos a normalização (v_0=1) e escrevemos
[
v_j(\varepsilon)=\sum_{p=1}^4v_{j,p}\varepsilon^p
\quad(j\ne0),\qquad
\lambda(\varepsilon)=1+\sum_{p=1}^4\lambda_p\varepsilon^p.
]
Igualando a zero, ordem a ordem, os coeficientes de \((N-\lambda M)v\) para (p=1,2,3,4), obtém-se:
[
\begin{aligned}
k=3:\quad
&\lambda_1=0,\quad \lambda_2=-\frac{41}{10},
\quad\lambda_3=0,\quad\lambda_4=\frac{67711}{4000};\\
k=4:\quad
&\lambda_1=0,\quad \lambda_2=-\frac{19}{6},
\quad\lambda_3=0,\quad\lambda_4=\frac{35651}{4320}.
\end{aligned}
]
O cálculo pode ser truncado em (j=-4,\ldots,4) sem alterar os coeficientes até quarta ordem: cada acoplamento entre índices separados por (q) começa em ordem \(|q|\) em \(\varepsilon\), de modo que um caminho que sai do modo central e retorna após visitar um índice com \(|j|>4\) só contribui a partir de ordem superior a quatro. A álgebra foi repetida com janelas \(j=-J,\ldots,J\), para (J=4,5,6), e os quatro coeficientes permaneceram idênticos.

Como estabelecido na seção 13, para (k=3,4) cada ramo dentro de sua classe de Fourier é isolado e par em \(\varepsilon\). Portanto, o resultado local é
[
\boxed{
\begin{aligned}
\lambda_1(\varepsilon,3)
&=1-\frac{41}{10}\varepsilon^2
+\frac{67711}{4000}\varepsilon^4+O(\varepsilon^6),\\
\lambda_1(\varepsilon,4)
&=1-\frac{19}{6}\varepsilon^2
+\frac{35651}{4320}\varepsilon^4+O(\varepsilon^6).
\end{aligned}}
]
A reflexão (x\mapsto-x) relaciona os ramos das classes (+1) e (-1), que têm os mesmos coeficientes. Assim, a expressão também descreve o menor dos dois ramos próximos de 1.

**Classificação após reprodução exata:** os coeficientes de quarta ordem para k=3,4 foram reproduzidos por uma recorrência implementada com `fractions.Fraction`, sem aritmética de ponto flutuante nem dependências externas. O código está em `simulacoes/recorrencia_fourier_racional_ordem4.py`; os testes estão em `simulacoes/test_recorrencia_fourier_racional_ordem4.py`. A CI `50167513598` concluiu com sucesso: 6 testes aprovados, incluindo igualdade exata dos coeficientes e invariância dos resultados para truncamentos J=4,5,6. A execução imprimiu:
```
k=3: 1, 0, -41/10, 0, 67711/4000
k=4: 1, 0, -19/6, 0, 35651/4320
```
Logo, dentro do problema espectral periódico definido nesta seção e da recorrência de Fourier não degenerada, os coeficientes racionais de quarta ordem estão **reproduzidos e homologados computacionalmente em aritmética exata**. A prova da suficiência do corte usa que um acoplamento entre índices separados por q começa na ordem |q|: modos |j|>4 não podem contribuir a um retorno ao modo central até ordem quatro. A CI verifica a implementação e a estabilidade do corte; não transforma o modelo espectral em uma conclusão cosmológica nem fornece uma taxa física dimensional. O caso k=1,2 permanece fora deste algoritmo por degenerescência e requer tratamento separado.
