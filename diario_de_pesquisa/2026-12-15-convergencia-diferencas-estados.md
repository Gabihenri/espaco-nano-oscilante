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

