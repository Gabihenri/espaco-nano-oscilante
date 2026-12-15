# Integral renormalizada de um escalar massivo em FLRW: teste numérico

**Escopo:** exemplo numérico controlado para um campo escalar livre, massivo e minimamente acoplado.  
**Fundo prescrito:** \(a(\eta)=\eta^2\), \(m=1\), \(1\leq\eta\leq1.201\).  
**Estado:** dados iniciais WKB de quarta ordem em \(\eta_0=1\).  
**Unidades:** \(c=\hbar=m=1\); as densidades e pressões numéricas são expressas em unidades de \(m^4\).

Este estudo é o primeiro teste integrado de \(\langle T_{\mu\nu}\rangle_{\rm ren}\) no projeto. Não é uma solução autoconsistente das equações de Einstein e não representa ainda o mecanismo nano-oscilante.

## 1. Equação exata dos modos

Com \(v_k=a\varphi_k\):
\[
v_k''+\left(k^2+m^2a^2-\frac{a''}{a}\right)v_k=0.
\]
No fundo adotado:
\[
v_k''+\left(k^2+\eta^4-\frac{2}{\eta^2}\right)v_k=0.
\]

Os dados iniciais são definidos pela frequência truncada:
\[
W_k=\omega_k+W_k^{(2)}+W_k^{(4)},\qquad
\omega_k=\sqrt{k^2+\eta^4},
\]
\[
v_k(\eta_0)=\frac{1}{\sqrt{2W_k(\eta_0)}},\qquad
v_k'(\eta_0)=
\left[-iW_k-\frac{W_k'}{2W_k}\right]_{\eta_0}v_k(\eta_0).
\]
**Atenção:** a derivada canônica \(v_k'\) não contém um termo adicional \(-\mathcal H v_k\). Esse termo aparece somente na combinação física \(v_k'-\mathcal H v_k\) que entra no tensor energia-momento.

A extensão da prescrição WKB a todos os \(k\) define aqui o estado inicial numérico. A aproximação WKB não é presumida precisa no infravermelho; ali ela é apenas a escolha de uma extensão positiva e regular. O verificador confirma \(W_k>0\) na malha utilizada e preserva o Wronskiano canônico.

## 2. Integrandos exatos e subtração

Defina:
\[
C_k=\frac{k^2}{3}+m^2a^2,\qquad
\mathcal N_k=\frac{k^2}{4\pi^2a^4}.
\]
Os integrandos exatos são:
\[
\rho_k^{\rm ex}=\mathcal N_k
\left(|v_k'-\mathcal Hv_k|^2+\omega_k^2|v_k|^2\right),
\]
\[
p_k^{\rm ex}=\mathcal N_k
\left(|v_k'-\mathcal Hv_k|^2-C_k|v_k|^2\right).
\]
A subtração é feita com a soma explicitamente reexpandida:
\[
\rho_k^{\rm ren}=\rho_k^{\rm ex}
-\sum_{n=0,2,4}\rho_k^{(n)},\qquad
p_k^{\rm ren}=p_k^{\rm ex}
-\sum_{n=0,2,4}p_k^{(n)}.
\]
As expressões de \(\rho_k^{(n)}\) e \(p_k^{(n)}\) são exatamente as derivadas no documento [expansão adiabática explícita](expansao-adiabatica-rho-p-ordens-0-2-4.md). O fator radial \(k^2/(4\pi^2a^4)\) é aplicado uma única vez.

As integrais calculadas são:
\[
\rho_{\rm ren}(\eta)=\int_0^\infty dk\,\rho_k^{\rm ren}(\eta),\qquad
p_{\rm ren}(\eta)=\int_0^\infty dk\,p_k^{\rm ren}(\eta).
\]

## 3. Estratégia numérica

- Construção simbólica das derivadas de \(\omega_k,W_k^{(2)},W_k^{(4)}\) com SymPy.
- Integração simultânea dos modos complexos pela DOP853.
- Quadratura de Simpson em \(k\), incluindo \(k=0\).
- Cortes \(K_{\max}=20,40,60\), com \(\Delta k=0.05\).
- Refinamento da malha em \(K_{\max}=40\): \(\Delta k=0.1,0.05,0.025\).
- Verificação da positividade inicial de \(W_k\), finitude dos integrandos no IR e normalização canônica do Wronskiano.
- Teste da conservação integrada por diferença central em torno de \(\eta_*=1.2\).

Como \(m>0\), \(a(\eta_0)>0\) e a extensão escolhida é regular, não aparece divergência infravermelha na malha testada. Isso não elimina a dependência física da escolha de estado no IR.

## 4. Resultados

### 4.1 Convergência com o corte UV

| \(K_{\max}\) | \(\rho_{\rm ren}\) | \(p_{\rm ren}\) |
|---:|---:|---:|
| 20 | \(-8.3190622443\times10^{-3}\) | \(-9.1776923950\times10^{-3}\) |
| 40 | \(-8.3190619275\times10^{-3}\) | \(-9.1788800172\times10^{-3}\) |
| 60 | \(-8.3190510312\times10^{-3}\) | \(-9.1788840590\times10^{-3}\) |

A diferença relativa entre \(K_{\max}=40\) e 60 foi \(1.31\times10^{-6}\) para a densidade e \(4.40\times10^{-7}\) para a pressão.

### 4.2 Convergência da quadratura

Em \(K_{\max}=40\):

| \(\Delta k\) | \(\rho_{\rm ren}\) | \(p_{\rm ren}\) |
|---:|---:|---:|
| 0,100 | \(-8.3202175279\times10^{-3}\) | \(-9.1803767491\times10^{-3}\) |
| 0,050 | \(-8.3190619275\times10^{-3}\) | \(-9.1788800172\times10^{-3}\) |
| 0,025 | \(-8.3191789360\times10^{-3}\) | \(-9.1791137141\times10^{-3}\) |

A diferença relativa entre as duas malhas mais finas foi \(1.41\times10^{-5}\) para a densidade e \(2.55\times10^{-5}\) para a pressão.

### 4.3 Conservação integrada

A identidade testada é:
\[
\rho_{\rm ren}'+3\mathcal H
(\rho_{\rm ren}+p_{\rm ren})=0.
\]
Em \(\eta_*=1.2\), a avaliação central deu:
\[
\rho_{\rm ren}=-8.31906194\times10^{-3},\qquad
p_{\rm ren}=-9.17888002\times10^{-3}.
\]
Com \(\Delta\eta=5\times10^{-4}\), o resíduo relativo foi \(3.08\times10^{-6}\). O resíduo diminui ao refinar o passo temporal, como esperado para a derivada central. O Wronskiano canônico foi monitorado ao longo da integração, com erro máximo exigido inferior a \(10^{-8}\).

A CI final reproduz esses testes e seus limites.



## 4A. Auditoria da CI

A execução GitHub Actions **49632757826** foi concluída com sucesso. Reproduziu:
- diferença relativa entre cortes \(K=40\) e 60: \(1.310\times10^{-6}\) para \(\rho\), \(4.403\times10^{-7}\) para \(p\);
- diferença relativa entre malhas \(\Delta k=0.05\) e 0.025: \(1.406\times10^{-5}\) para \(\rho\), \(2.546\times10^{-5}\) para \(p\);
- resíduo relativo de continuidade \(3.080\times10^{-6}\) para \(\Delta\eta=5\times10^{-4}\);
- preservação do Wronskiano dentro da tolerância \(10^{-8}\), positividade da frequência inicial e finitude do integrando no ponto \(k=0\).

O resíduo de continuidade por diferença central caiu de \(2.210\times10^{-5}\) para \(3.080\times10^{-6}\) ao reduzir o passo temporal pela metade. O teste não substitui uma identidade simbólica do tensor integrado, mas é compatível com a conservação dentro do erro numérico observado.

Workflow: [execução 49632757826](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49632757826).

## 5. Interpretação

Neste exemplo, a subtração UV de ordens 0, 2 e 4, a quadratura e a conservação integrada são numericamente compatíveis. Os valores negativos encontrados são propriedades deste fundo, estado inicial, prescrição de subtração e instante. Não são uma previsão universal nem uma constante cosmológica.

A prescrição inicial é de quarta ordem adiabática em tempo finito; não afirmamos que seja um estado de Bunch–Davies. O resultado também não remove as ambiguidades finitas locais de renormalização do tensor energia-momento.



Para o ponto numérico reportado, \(p_{\rm ren}/\rho_{\rm ren}\simeq1.103\), não \(-1\). Portanto, mesmo sem atribuir significado cosmológico universal a essa razão, este resultado particular **não** se comporta como uma constante cosmológica naquele instante.

## 6. Limites e próximos testes

Ainda faltam:
- comparar estados iniciais distintos que compartilhem o mesmo comportamento UV;
- estudar dependência temporal e de parâmetros \(m\), fundo e amplitude;
- explicitar condições de renormalização para termos geométricos finitos;
- testar a retroação semiclassica em um sistema de equações autoconsistente;
- derivar uma ação covariante para o mecanismo nano-oscilante antes de associar-lhe este tensor.

Nenhum resultado desta etapa demonstra energia escura ou uma conexão microscópica com oscilações nanométricas.
