# Hessiano covariante do lapse e projeção TT — Etapa 206

**Escopo:** termo \(D_iD_jN\) da equação espacial ADM. A conclusão principal depende explicitamente do gauge espacialmente plano adotado nas etapas anteriores.

## 1. Expansão

Para o lapse \(N=1+\alpha_1+\alpha_2+\cdots\),
\[
D_iD_jN=\partial_i\partial_jN-\Gamma^k{}_{ij}\partial_kN.
\]
Como o lapse de fundo é homogêneo e constante (\(N_0=1\)), a ordem quadrática contém
\[
(D_iD_jN)^{(2)}
=\partial_i\partial_j\alpha_2
-\Gamma^{k(1)}{}_{ij}\partial_k\alpha_1.
\]
O primeiro termo é um Hessiano puro. Para modo de saída \(\mathbf k\ne0\), sua projeção TT é identicamente nula.

## 2. Resultado no gauge espacialmente plano

O gauge usado nas etapas 196–205 fixa a perturbação escalar espacial de primeira ordem em zero:
\[
h_{ij}^{(1,\mathrm{escalar})}=0,\qquad
h_{ij}=a^2(\delta_{ij}+\gamma_{ij}^{(2)}+\cdots).
\]
Consequentemente,
\[
\Gamma^{k(1)}{}_{ij}=0
\]
no setor escalar de primeira ordem. Logo,
\[
\boxed{
\Lambda_{ij}{}^{lm}(D_lD_mN)^{(2)}=0,
\qquad \mathbf k\ne0.
}
\]
Este é um resultado de gauge, não uma afirmação de que o hessiano covariante não possa conter produtos escalares em outras parametrizações. A contribuição da métrica espacial foi fixada por escolha de gauge e não deve ser reintroduzida parcialmente sem transformar todos os demais blocos da equação ADM.

## 3. Diagnóstico em gauge conformal genérico

Para auditar a dependência de gauge, considere apenas como comparação
\[
h_{ij}=a^2e^{2\zeta}\delta_{ij}.
\]
Em primeira ordem,
\[
\Gamma^{k(1)}{}_{ij}
=\delta^k_j\partial_i\zeta
+\delta^k_i\partial_j\zeta
-\delta_{ij}\partial^k\zeta.
\]
O termo bilinear é
\[
-\Gamma^{k(1)}{}_{ij}\partial_k\alpha_1
=-\partial_j\zeta\,\partial_i\alpha_1
-\partial_i\zeta\,\partial_j\alpha_1
+\delta_{ij}\partial^k\zeta\,\partial_k\alpha_1.
\]
O último termo é puramente isotrópico e desaparece sob TT. Para a convenção Fourier \(e^{i\mathbf p\cdot\mathbf x}\), o núcleo ordenado do par \((\mathbf p,\mathbf q)\), com \(\zeta_{\mathbf p}\alpha_{\mathbf q}\), é
\[
\mathscr H_{ij}(\mathbf p,\mathbf q)
=(p_iq_j+p_jq_i-\delta_{ij}\mathbf p\cdot\mathbf q)
\zeta_{\mathbf p}\alpha_{\mathbf q}.
\]
Sua projeção TT pode ser não nula para modos não colineares. Essa expressão é um diagnóstico em outra parametrização espacial; não pode ser somada diretamente aos resultados no gauge plano sem transformar também \(E_{ij}\), o shift, a curvatura espacial e a variável tensorial.

## 4. Verificação e limites

O verificador testa: (i) Hessiano puro anulado por TT; (ii) conexão linear nula no gauge plano; (iii) núcleo bilinear genérico simétrico e TT após projeção; (iv) comparação da convolução com produto espectral em caixa periódica; (v) modo homogêneo rejeitado.

**Derivado:** a contribuição \(D_iD_jN\) não fornece fonte TT quadrática no gauge espacialmente plano utilizado no projeto.

**Verificado:** identidades algébricas e espectrais do bloco isolado.

**Não demonstrado:** equivalência entre gauges, cancelamentos com os outros blocos, nem fonte ADM completa. O modo \(k=0\) continua fora da definição do projetor TT usual.
