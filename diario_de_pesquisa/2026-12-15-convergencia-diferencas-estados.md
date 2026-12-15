# Convergência das diferenças entre estados quânticos

**Data:** 15/12/2026

Após a análise das ambiguidades locais, o próximo controle foi testar se as diferenças de densidade e pressão entre estados permanecem estáveis ao variar a malha de momentos e o corte UV.

A construção usa a mesma subtração adiabática nos dois estados. Por isso, os contratermos comuns cancelam ponto a ponto na diferença dos integrandos renormalizados. O observável numérico auditado é a diferença estado–referência, não o valor absoluto do tensor do vácuo.

Foram preservados os seis estados já utilizados, com \(b=0.1,0.3\), fases \(0,\pi/2,\pi\), perfil gaussiano \(\beta_k=b e^{-(k/2)^2}e^{i\theta}\), no fundo \(a(\eta)=\eta^2\), \(m=1\), \(\eta=1.2\).

Plano de controle:
- malhas \(\Delta k=0.1,0.05,0.025\), em \(K_{\max}=20\);
- cortes \(K=12,16,20,24,32,40\), em uma malha comum \(\Delta k=0.05\);
- preservação do Wronskiano;
- tolerâncias relativas máximas de \(2\times10^{-3}\) para a malha nominal e \(2\times10^{-6}\) para o corte UV.

A interpretação deve permanecer restrita: aprovação significa estabilidade numérica das diferenças para este perfil e fundo, não prova de Hadamard exato, universalidade, energia escura ou retroação.



A CI final **49634486670** passou. O erro relativo máximo da malha nominal \(0.05\) contra \(0.025\) foi \(1.385\times10^{-5}\); o maior erro da malha \(0.1\) foi \(1.131\times10^{-4}\). Ao comparar os cortes \(K=12,16,20,24,32\) com \(K=40\), a maior diferença relativa foi \(1.786\times10^{-15}\), e \(|\beta_{12}|_{\max}\simeq6.98\times10^{-17}\). O erro máximo do Wronskiano foi da ordem de \(2.44\times10^{-15}\).

Na malha fina \(K=20,\Delta k=0.025\), as seis diferenças estado–referência ficaram:
- \(b=0.1\): para fases \(0,\pi/2,\pi\), \(\Delta\rho=(8.648686,1.468253,-7.729165)\times10^{-3}\) e \(\Delta p=(4.146104,8.880219,-3.766597)\times10^{-3}\).
- \(b=0.3\): \(\Delta\rho=(28.82000,7.192793,-20.54431)\times10^{-3}\) e \(\Delta p=(13.60112,27.93306,-10.18555)\times10^{-3}\).

A primeira execução da CI foi encerrada por erro de sintaxe na formatação da saída, antes dos cálculos. Corrigida a instrumentação, a execução final foi aprovada; não houve falha matemática reportada pelo verificador.
