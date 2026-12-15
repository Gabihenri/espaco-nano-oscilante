# Estados excitados Hadamard em FLRW — diferenças de energia e pressão

**Data:** 15/12/2026

## Questão

Partindo de uma referência Hadamard construída por evolução suave desde um passado estático, podemos excitar o estado e calcular diferenças de tensor energia-momento sem reintroduzir a incerteza sobre a condição Hadamard de estados WKB finitos?

## Construção

Foi usada a transformação
\[
\widetilde v_k=\alpha_kv_k+\beta_kv_k^*,\qquad
\beta_k=b e^{-(k/2)^2}e^{i\theta},\qquad
\alpha_k=\sqrt{1+|\beta_k|^2}.
\]
O perfil gaussiano é suave em \(\mathbf k\), inclusive na origem, e Schwartz no UV. A diferença entre as funções de dois pontos é suave porque as derivadas dos modos introduzem no máximo crescimento polinomial, dominado pelo decaimento rápido de \(\beta_k\) e \(\alpha_k-1\). Portanto, a transformação produz estados Hadamard a partir da referência Hadamard.

## Experimento

Campo escalar livre, massivo, minimamente acoplado, \(m=1\), fundo prescrito que é \(a(\eta)=\eta^2\) para \(\eta\ge1\), avaliação em \(\eta=1.2\), \(k_c=2\), amplitudes \(b=0.1,0.3\), fases \(0,\pi/2,\pi\).

As diferenças de densidade e pressão foram integradas diretamente; contratermos locais comuns à mesma geometria cancelam.

| b | fase | Δρ | Δp |
|---:|---:|---:|---:|
| 0.1 | 0 | −4.7205003879e−3 | +2.9148856905e−3 |
| 0.1 | π/2 | −6.0054964416e−4 | −2.5291040529e−3 |
| 0.1 | π | +5.5865025411e−3 | −3.0369690548e−3 |
| 0.3 | 0 | −1.1604820852e−2 | +8.5041704623e−3 |
| 0.3 | π/2 | +6.5293709148e−4 | −7.8968774596e−3 |
| 0.3 | π | +1.9398840231e−2 | −9.6029207411e−3 |

Conservação diferencial analítica máxima relativa: \(1.817e-13\). Erro máximo Wronskiano/normalização: \(2.665e-15\). Refinamento de malha \(\Delta k=.05\to.025\): \(7.865e-10\); corte \(K=12\to16\): \(1.304e-9\). CI aprovada: run 49642898434.

## Conclusão

A família gaussiana preserva Hadamard e tem diferenças de densidade/pressão finitas e conservadas no fundo prescrito. A resposta depende da fase e amplitude, não é universalmente \(p=-\rho\). Não foi calculada retroação; nenhum parâmetro foi derivado da hipótese nano-oscilante. Não há evidência de energia escura.

## Próximo passo

Estudar a dependência temporal das diferenças para essa família Hadamard exata, e depois avaliar se existe uma configuração de fundo compatível com a equação semiclassica. Antes de qualquer retroação, especificar a ação do setor nano-oscilante e os parâmetros gravitacionais renormalizados.
