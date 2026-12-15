# Subtração adiabática do tensor energia-momento: estrutura

**Data:** 15/12/2026

Nesta etapa foi fixado um campo de referência inequívoco: escalar livre, massivo e minimamente acoplado em FLRW plano. Com \(v=a\varphi\), os modos satisfazem
\[
v_k''+(k^2+m^2a^2-a''/a)v_k=0.
\]

A frequência WKB obedece a equação de Riccati e sua expansão foi organizada como \(W=\omega+W^{(2)}+W^{(4)}+\cdots\), com expressões explícitas para as ordens 2 e 4. A regularização do tensor exige tratar conjuntamente densidade e pressão, pois a identidade de conservação FLRW deve ser preservada pela subtração consistente ordem a ordem.

O escopo foi deliberadamente limitado: a etapa não apresenta um valor numérico de \(\langle T_{\mu\nu}\rangle_{\rm ren}\). Também não transfere automaticamente o tensor do escalar livre para a variável \(Q\) do estudo de perturbações cosmológicas, cuja origem envolve vínculos gravitacionais.

Foi criado um verificador simbólico-numérico no fundo de teste \(a(\eta)=\eta^2\), para construir \(W^{(2)}\), \(W^{(4)}\), testar o resíduo de Riccati no UV e verificar o Wronskiano dos dados WKB.

Referências principais: Sasaki (2020), Apêndice C; estudo de regularização adiabática em Robertson–Walker (2020); Pla–Winstanley (2023).

**Resultado:** a CI `49629064543` aprovou a recorrência WKB4 corrigida, a positividade de (W_k) na amostra e o Wronskiano. O resíduo observado decai como (k^{-4}) no fundo de teste. A primeira execução identificou fatores incorretos na implementação de (W^{(2)}) e no sinal de (W^{(4)}); ambos foram corrigidos antes da aprovação. O cálculo completo dos integrandos espectrais, sua subtração e a conservação do tensor renormalizado permanecem como tarefa seguinte.
