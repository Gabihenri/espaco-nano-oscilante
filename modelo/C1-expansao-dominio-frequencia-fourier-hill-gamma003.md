# C1 — expansão do domínio de frequência por monodromia direta (γ = 0,03)

## Objetivo
Ampliar o domínio em frequência sem forçar a continuação do ramo antiperiódico real de Fourier–Hill. A primeira tentativa espectral fora da janela estreita falhou porque o autovalor selecionado tornou-se complexo; portanto, a parametrização real nu=1-i sigma não pode ser presumida válida em todo o domínio ampliado.

## Método revisado
O crescimento líquido é calculado pela matriz de monodromia do sistema amortecido:
\[
\dot X=A(t)X,\qquad \mu_q=\frac{1}{T}\log\rho(M(T)),\quad T=\frac{2\pi}{\Omega}.
\]
O determinante é verificado pela identidade de Liouville:
\[
\det M(T)=e^{-2\gamma T}.
\]

## Protocolo
- cinco amplitudes na faixa previamente auditada;
- 101 frequências em [0,6375; 0,6395];
- integração DOP853 com tolerâncias fixas;
- contagem de componentes com mu_q>0;
- refinamento das raízes neutras por Brent;
- verificação do determinante e do resíduo nas raízes.

## Estado
CI pendente. A tentativa anterior 49804757735 falhou antes de produzir mapa: a seleção do autovalor Fourier–Hill tornou-se complexa fora do setor real. A falha está registrada e motivou o uso da monodromia direta.

## Limites
A malha é finita, mantém a faixa estreita de amplitudes e não classifica todos os ramos de Floquet. A ausência de outras componentes será válida apenas no retângulo amostrado.
