# Estados excitados Hadamard e diferenças do tensor energia-momento em FLRW

## Objetivo e escopo

Construir estados gaussianos excitados a partir da referência Hadamard obtida pela evolução do vácuo de Minkowski em um passado estático, usando o fundo suave que coincide com \(a(\eta)=\eta^2\) para \(\eta\ge1\). Calcular diferenças de densidade e pressão do campo escalar livre, massivo e minimamente acoplado, no instante \(\eta_*=1.2\).

O fundo permanece prescrito. O cálculo não resolve as equações semiclassicas de Einstein e não representa ainda o setor nano-oscilante.

## 1. Construção da família Hadamard

Sejam \(v_k\) os modos da referência Hadamard. Definimos
\[
\widetilde v_k=\alpha_kv_k+\beta_kv_k^*,\qquad
\widetilde v'_k=\alpha_kv'_k+\beta_kv_k^{*'},
\]
com
\[
\beta_k=b\exp[-(k/k_c)^2]e^{i\theta},\qquad
\alpha_k=\sqrt{1+|\beta_k|^2},\qquad k_c=2.
\]
Logo
\[
|\alpha_k|^2-|\beta_k|^2=1.
\]
O perfil é função suave de \(\mathbf k\in\mathbb R^3\), inclusive em \(k=0\), e decai rapidamente com todas as derivadas. Também \(\alpha_k-1\) tem decaimento rápido. A diferença entre as funções de dois pontos da família e da referência é, portanto, uma integral de termos modais multiplicados por coeficientes de decaimento rápido. As derivadas espaciais e temporais introduzem no máximo fatores de crescimento polinomial em \(k\), que continuam integráveis contra o perfil gaussiano. A diferença de funções de dois pontos é \(C^\infty\).

Como a referência é Hadamard e a diferença é suave, os estados gaussianos transformados também são Hadamard. Essa é uma conclusão analítica da construção; não depende da malha numérica.

Foram usados \(b=0.1,0.3\) e \(\theta\in\{0,\pi/2,\pi\}\).

## 2. Diferenças do tensor energia-momento

Para o campo escalar livre, \(m=1\), em FLRW plano:
\[
q_k=v'_k-\mathcal H v_k,\quad
\mathcal H=a'/a,\quad
\omega_k^2=k^2+m^2a^2,\quad
C_k=k^2/3+m^2a^2.
\]
Os integrandos da densidade e pressão são
\[
\rho_k=\frac{k^2}{4\pi^2a^4}
\left(|q_k|^2+\omega_k^2|v_k|^2\right),
\]
\[
p_k=\frac{k^2}{4\pi^2a^4}
\left(|q_k|^2-C_k|v_k|^2\right).
\]
Calculamos diretamente as diferenças:
\[
\Delta\rho=\int_0^\infty dk\,(\widetilde\rho_k-\rho_k),\qquad
\Delta p=\int_0^\infty dk\,(\widetilde p_k-p_k).
\]
Os termos locais de subtração/renormalização são idênticos na mesma geometria e cancelam exatamente na diferença. Assim, o resultado é independente das ambiguidades locais comuns, embora não seja o tensor absoluto do vácuo.

## 3. Resultados numéricos

**Fundo e instante:** \(a(\eta)=\eta^2\) para \(\eta\ge1\), \(\eta_*=1.2\), \(m=1\). Unidades naturais; \(\Delta\rho,\Delta p\) em unidades \(m^4\).

| \(b\) | \(\theta\) | \(\Delta\rho\) | \(\Delta p\) |
|---:|---:|---:|---:|
| 0.1 | \(0\) | \(-4.7205003879\times10^{-3}\) | \(+2.9148856905\times10^{-3}\) |
| 0.1 | \(\pi/2\) | \(-6.0054964416\times10^{-4}\) | \(-2.5291040529\times10^{-3}\) |
| 0.1 | \(\pi\) | \(+5.5865025411\times10^{-3}\) | \(-3.0369690548\times10^{-3}\) |
| 0.3 | \(0\) | \(-1.1604820852\times10^{-2}\) | \(+8.5041704623\times10^{-3}\) |
| 0.3 | \(\pi/2\) | \(+6.5293709148\times10^{-4}\) | \(-7.8968774596\times10^{-3}\) |
| 0.3 | \(\pi\) | \(+1.9398840231\times10^{-2}\) | \(-9.6029207411\times10^{-3}\) |

A resposta depende da amplitude e da fase. Os sinais podem mudar entre estados. Não há equação de estado universal \(p=-\rho\).

## 4. Conservação e controle numérico

A diferença satisfaz
\[
\Delta\rho'+3\mathcal H(\Delta\rho+\Delta p)=0.
\]
A derivada de \(\Delta\rho\) foi calculada analiticamente a partir das equações dos modos, sem usar diferenças finitas como validação.

CI final aprovada: [run 49642898434](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49642898434).

- Erro máximo Wronskiano da referência (malhas/cortes): \(2.887\times10^{-15}\).
- Erro máximo combinado da identidade de Bogoliubov e Wronskiano dos estados excitados: \(2.665\times10^{-15}\).
- Diferença relativa máxima ao refinar \(\Delta k=0.05\) para \(0.025\): \(7.865\times10^{-10}\).
- Diferença relativa máxima ao aumentar \(K=12\) para \(16\): \(1.304\times10^{-9}\).
- Maior resíduo relativo analítico de conservação entre os seis estados: \(1.817\times10^{-13}\).
- Limite \(\beta=0\): resposta nula recuperada.

## 5. Interpretação e limites

1. A família construída é Hadamard porque é uma perturbação suave da referência Hadamard, não porque a CI tenha verificado uma condição microlocal.
2. O tensor calculado é a diferença entre estados na mesma geometria. Contratermos locais comuns cancelam; não apresentamos \(\langle T_{\mu\nu}\rangle_{\rm ren}\) absoluto novo.
3. O fundo \(a=\eta^2\) é prescrito. A diferença de tensores não foi inserida de volta nas equações gravitacionais.
4. Não há demonstração de que o perfil gaussiano ou os parâmetros \(b,\theta,k_c\) sejam produzidos pelo mecanismo nano-oscilante.
5. Os resultados não constituem evidência de energia escura. A dependência de fase e amplitude, e a ausência de retroação, impedem essa interpretação.

## Reprodutibilidade

- Verificador: verificadores/estados_hadamard_excitados_flrw.py.
- Workflow: .github/workflows/estados-hadamard-excitados-flrw.yml.
- CI: [49642898434 — success](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49642898434).
