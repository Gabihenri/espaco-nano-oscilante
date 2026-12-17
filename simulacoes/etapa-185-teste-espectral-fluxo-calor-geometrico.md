# Etapa 185 — teste espectral do fluxo de calor geométrico

**Estado:** experimento numérico reproduzido localmente; quatro testes locais aprovados. Não há CI GitHub homologada nesta etapa.

## 1. Objetivo

Testar a previsão da Etapa 184: uma perturbação conforme espacial acopla um modo de Fourier inicial \(q\) aos modos laterais \(q\pm k\), e o erro da aproximação de primeira ordem deve ser \(O(\varepsilon^2)\).

## 2. Modelo e discretização

Usamos a métrica espacial tridimensional
\[
\gamma_{ij}=e^{2\phi(x)}\delta_{ij},\qquad
\phi(x)=\varepsilon\cos(kx),
\]
com campo escalar homogêneo nas direções transversais. O Laplace–Beltrami reduz-se a
\[
D_\gamma^2u=e^{-2\phi}(u_{xx}+\phi_xu_x)
=e^{-3\phi}\partial_x(e^\phi\partial_xu).
\]

A última forma foi discretizada em forma fraca conservativa:
\[
A_h=W^{-1}(-D_h^T K_hD_h),\quad
W_h=\operatorname{diag}(e^{3\phi}),\quad
K_h=\operatorname{diag}(e^\phi).
\]
Isso impõe a autoadjunção discreta na medida ponderada e evita introduzir artificialmente uma deriva na massa ponderada. O semigrupo numérico é calculado com scipy.sparse.linalg.expm_multiply.

Parâmetros principais: \(N=128\), \(q=3\), \(k=2\), \(s=0.03\), \(\varepsilon\in\{0.04,0.02,0.01\}\), domínio periódico \(0\le x<2\pi\).

## 3. Resultados

| \(\varepsilon\) | Erro relativo da aproximação de primeira ordem |
|---:|---:|
| 0,04 | \(5.02610\times10^{-4}\) |
| 0,02 | \(1.25625\times10^{-4}\) |
| 0,01 | \(3.14044\times10^{-5}\) |

Ao reduzir \(\varepsilon\) pela metade, as razões sucessivas dos erros foram 4,000886 e 4,000222. Isso é consistente com resto quadrático \(O(\varepsilon^2)\) na faixa testada; não é, por si só, uma prova assintótica.

Para \(\varepsilon=0.02\), os coeficientes de Fourier numéricos foram:
- modo \(q-k=1\): \(0.006212602780\);
- modo central \(q=3\): \(0.763318260222\);
- modo \(q+k=5\): \(0.002182617604\).

Os dois modos laterais aparecem com amplitudes não nulas, como previsto.

A deriva da massa ponderada \(\int e^{3\phi}u\,dx\) ficou entre \(2.7\times10^{-15}\) e \(6.9\times10^{-15}\) nos três casos. O defeito relativo de autoadjunção discreta ficou entre \(1.27\times10^{-16}\) e \(1.42\times10^{-16}\).

## 4. Testes automatizados locais

Foram executados quatro testes locais sobre a implementação equivalente:
1. autoadjunção ponderada e conservação da massa ponderada;
2. razão de erro entre amplitudes \(\varepsilon\) e \(\varepsilon/2\), exigindo intervalo [3,8; 4,2];
3. presença de ambos os modos laterais;
4. estabilidade do erro entre N=64 e N=128.

**Resultado:** 4/4 aprovados. A execução foi local; não deve ser descrita como CI GitHub. O script e os testes foram adicionados ao repositório, mas a execução automatizada do workflow remoto ainda precisa ser consultada.

## 5. Interpretação e limites

- **Compatível com a previsão:** os modos \(q\pm k\) surgem e a discrepância da aproximação linear escala quadraticamente com \(\varepsilon\) na faixa amostrada.
- **Controle estrutural:** a forma fraca preserva autoadjunção e massa ponderada na discretização.
- **Não demonstrado:** origem física do parâmetro \(s\), existência de uma excitação métrica nanométrica, dinâmica gravitacional, backreaction ou relevância cosmológica.
- **Limite numérico:** um único conjunto principal de \(q,k,s\) e uma resolução principal não estabelece convergência global em todos os parâmetros. A próxima auditoria deve variar \(N\), \(q\), \(k\), \(s\) e a amplitude, além de comparar com a solução perturbativa.

## 6. Correção dimensional incorporada

A Etapa 184 foi esclarecida para indicar que o operador \(A_1=-2f\partial_x^2+f'\partial_x\) corresponde a uma métrica **tridimensional** com fator conforme dependente de \(x\) e campo homogêneo transversal. Para uma métrica genuinamente unidimensional, o termo de primeira derivada teria sinal e coeficiente diferentes. Essa distinção evita misturar dois problemas geométricos.

## 7. Próxima etapa

Executar uma auditoria de convergência espectral: \(N=64,96,128,192\), múltiplos pares \((q,k)\), vários \(s\), e amplitudes progressivamente menores. Separar erro de discretização, erro de Krylov e resto perturbativo. Só então ampliar a interpretação física.

## 8. Extensão de convergência espectral

Foi feita uma varredura adicional com \(N=64,96,128,192\), mantendo \(\varepsilon=0.02\), para três combinações:
- \((q,k,s)=(3,2,0.03)\): erro relativo \(1.25624645\times10^{-4}\) em todas as quatro resoluções, com variação relativa inferior a \(2\times10^{-10}\);
- \((q,k,s)=(4,1,0.02)\): erro relativo \(1.15738461\times10^{-4}\), estável nas quatro resoluções;
- \((q,k,s)=(5,3,0.01)\): erro relativo \(1.14026647\times10^{-4}\), estável nas quatro resoluções.

Em todos os casos, a deriva da massa ponderada permaneceu abaixo de \(8.3\times10^{-15}\), e o defeito de autoadjunção abaixo de \(1.5\times10^{-16}\). Para esses perfis suaves e modos baixos, a discretização espectral já está essencialmente convergida em \(N=64\).

Essa comparação isola o erro espacial de discretização para os casos testados; não substitui uma análise do erro de Krylov em parâmetros extremos nem garante convergência para frequências próximas do corte de Nyquist.
