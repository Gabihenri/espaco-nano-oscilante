# Origem dinâmica possível do perfil gaussiano de Bogoliubov — Etapa 182

**Data:** 15/12/2026  
**Escopo:** teste de existência em teoria de modos lineares; não é ainda uma ação microscópica do Espaço Nano-Oscilante.

## 1. O que foi escolhido no cálculo anterior

A família de estados foi definida por

\[
\beta_k=b\exp[-(k/k_c)^2]e^{i\theta},\qquad
\alpha_k=\sqrt{1+|\beta_k|^2}.
\]

O perfil foi escolhido por sua suavidade e decaimento ultravioleta rápido. A condição de Hadamard restringe a estrutura singular UV do estado, mas não seleciona uma função única para a parte suave. Há infinitos estados Hadamard em um espaço-tempo globalmente hiperbólico. Logo, a condição de Hadamard não explica dinamicamente o gaussiano, nem determina (b), (k_c) ou (	heta).

## 2. Um problema inverso controlado

Considere, como modelo de espalhamento temporal, a equação

\[
v_k''+[k^2+U(\eta)]v_k=0,
\]

com (U(\eta)) real, suave e localizado no tempo. No regime de Born de primeira ordem, usando ondas planas de entrada e saída e a convenção (v_k^{\rm in}\sim e^{-ik\eta}/\sqrt{2k}), o coeficiente de mistura negativa é

\[
\beta_k\simeq \frac{i}{2k}
\int_{-\infty}^{\infty}U(\eta)e^{-2ik\eta}\,d\eta.
\]

O sinal global depende da convenção de fases dos modos; o módulo e a dependência espectral são o foco aqui.

Escolha a família de pulsos reais

\[
U(\eta)=A\eta\exp\left[-\frac{\eta^2}{2\sigma^2}\right].
\]

Sua transformada de Fourier é

\[
\int_{-\infty}^{\infty}\eta
e^{-\eta^2/(2\sigma^2)}e^{-2ik\eta}\,d\eta
=-i,2k\sigma^2\sqrt{2\pi}\sigma
e^{-2k^2\sigma^2}.
\]

Assim,

\[
\beta_k^{\rm Born}\simeq
A\sqrt{2\pi}\sigma^3e^{-2k^2\sigma^2}.
\]

Identificando

\[
\sigma=\frac{1}{\sqrt2 k_c},\qquad
A=\frac{b}{\sqrt{2\pi}\sigma^3},
\]

obtém-se

\[
\boxed{\beta_k^{\rm Born}\simeq b e^{-(k/k_c)^2}.}
\]

Portanto, um potencial temporal gaussiano derivativo — pulso ímpar, de sinal alternado — reproduz o perfil desejado na aproximação de Born. É uma construção inversa explícita, não uma previsão do modelo nano-oscilante.

## 3. O que isso significa fisicamente

- (U(\eta)) é um potencial efetivo na equação do modo. Pode surgir, em princípio, de uma massa efetiva variável, de um acoplamento a um campo de fundo ou de termos geométricos. A origem concreta depende da ação.
- O pulso acima é suave e localizado, e sua transformada decai gaussianamente. Isso fornece um mecanismo de produção de partículas com supressão UV rápida, dentro da aproximação adotada.
- A correspondência é perturbativa. Não demonstra que a solução exata da equação com esse (U) tenha exatamente (eta_k=b e^{-(k/k_c)^2}) para todos os (k).
- O regime de Born exige mistura suficientemente fraca. A aproximação pode falhar em modos muito baixos ou para amplitudes grandes; esses regimes requerem integração exata da equação.
- O potencial é escrito em tempo conforme e não foi derivado da métrica FLRW (a(\eta)) existente no cálculo Hadamard. Inserir (U) ali como fonte externa mudaria o problema e precisaria de justificação variacional.

## 4. Fase

Uma translação temporal do pulso (U(\eta-\eta_0)) multiplica sua transformada por (e^{-2ik\eta_0}). Portanto, ela gera uma fase dependente de (k), não uma fase constante universal. A fase constante (	heta) usada na família anterior é um parâmetro de estado livre; não foi explicada por esse pulso centrado. A convenção de fases dos modos também altera a representação de (alpha_k,eta_k), e deve ser fixada antes de atribuir significado observável a (	heta).

## 5. Relação com o setor nano-oscilante

Ainda não existe derivação que identifique (U(\eta)) com a oscilação espacial postulada no projeto. Para realizar essa conexão seria necessário:

1. propor uma ação covariante para os graus de liberdade microscópicos;
2. obter a equação linearizada e identificar o potencial efetivo (U_k(\eta));
3. demonstrar que o histórico de fundo produz um pulso regular e controlado;
4. resolver os modos sem aproximação de Born e extrair (eta_k);
5. verificar Wronskiano, conservação, regularidade UV/Hadamard e energia produzida;
6. estabelecer a escala física do pulso e confrontá-la com limites experimentais e cosmológicos.

O perfil gaussiano pode ser uma aproximação efetiva de uma dinâmica suave, mas essa interpretação permanece conjectural até que a ação determine (U).

## 6. Classificação epistemológica

**Demonstrado analiticamente:** a transformada de Fourier do pulso gaussiano ímpar escolhido produz, na aproximação de Born de primeira ordem, uma amplitude de mistura proporcional a (e^{-(k/k_c)^2}), com a identificação indicada entre (sigma) e (k_c).

**Demonstrado numericamente pelo verificador:** a identidade de Fourier, a escala temporal (sigma\propto k_c^{-1}) e as dimensões do pulso.

**Conjectura:** um mecanismo microscópico suave poderia gerar um potencial efetivo aproximadamente desse tipo.

**Em aberto:** derivação de (U) a partir de ação covariante, validade fora do regime perturbativo, fase dinâmica, massa de referência e escala SI.

**Não demonstrado:** que o Espaço Nano-Oscilante produza esse pulso, que (k_c) seja nanométrico, ou que os resultados expliquem energia escura.

## 7. Referências bibliográficas auditadas

1. “Quantum Linear Scalar Fields with Time Dependent Potentials: Overview and Applications to Cosmology”, *Mathematics* 8 (2020), 115. Revisão sobre campos lineares com potenciais dependentes do tempo e transformações de Bogoliubov: https://www.mdpi.com/2227-7390/8/1/115
2. “Partial Differential Equations and Quantum States in Curved Spacetimes”, *Mathematics* 9 (2021), 1936. Discute a não unicidade dos estados Hadamard e o papel da parte suave da função de dois pontos: https://www.mdpi.com/2227-7390/9/16/1936
3. “Old and new scaling laws in quantum quench”, *Progress of Theoretical and Experimental Physics* (2016). Trata produção de partículas e coeficientes de Bogoliubov em protocolos temporais suaves: https://academic.oup.com/ptep/article/2016/12/12C107/2624115
4. “Production of vacuum particles from relativistic scalar particles in a deformed spacetime”, *Journal of Physics A* (2026). Exemplo contemporâneo de extração de produção a partir de modos in/out e coeficientes de Bogoliubov: https://iopscience.iop.org/article/10.1088/1361-6471/aeb8a3

As referências sustentam o método geral de produção por potenciais temporais e a não unicidade Hadamard; nenhuma delas é evidência de um mecanismo nano-oscilante.
