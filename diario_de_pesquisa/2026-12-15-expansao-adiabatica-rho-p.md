# Expansão adiabática explícita de densidade e pressão

**Data:** 15/12/2026

Derivamos os kernels WKB até ordens adiabáticas 0, 2 e 4, separadamente para densidade e pressão. A derivação parte dos módulos
\[
|v_k|^2=(2W_k)^{-1},\qquad
|v_k'-\mathcal Hv_k|^2=
\frac{W_k^2+(\mathcal H+W_k'/2W_k)^2}{2W_k}.
\]
As fórmulas completas estão no arquivo fundamentos/expansao-adiabatica-rho-p-ordens-0-2-4.md.

Um detalhe algébrico foi explicitamente conferido: o termo quadrático de quarta ordem na densidade é \((W_k^{(2)})^2/(2\omega_k)\). O denominador correto é \(\omega_k\), não \(\omega_k^2\).

O verificador testa a conservação separadamente nas ordens 0, 2 e 4 para \(a(\eta)=\eta^2\), \(m=1\), nove combinações de tempo e número de onda. Também usa uma família local de escala de derivadas para verificar que o kernel WKB bruto difere da soma reexpandida 0+2+4 por um resto de sexta ordem.

**Limite:** os testes são locais e por modo. Ainda não há integração regulada sobre \(k\), prescrição IR, renormalização completa, retroação ou conexão demonstrada com o setor nano-oscilante.
