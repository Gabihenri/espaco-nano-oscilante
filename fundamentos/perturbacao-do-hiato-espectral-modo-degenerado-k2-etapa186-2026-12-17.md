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
