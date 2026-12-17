# Etapa 185 — teste espectral do fluxo de calor geométrico

**Estado:** oito testes aprovados na CI GitHub Actions #8 (run `50152843372`, commit `0d9e7c19cf672aa5b805dff71c06c8533afd3e67`). A bateria inclui primeira e segunda ordem de Duhamel, resto cúbico direto do operador, múltiplos modos, conservação e convergência espectral.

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

A bateria inicial continha quatro testes; ela foi ampliada progressivamente. A execução remota mais recente executou oito testes:
1. autoadjunção ponderada e conservação da massa ponderada;
2. razão de erro entre amplitudes \(\varepsilon\) e \(\varepsilon/2\), exigindo intervalo [3,8; 4,2];
3. presença de ambos os modos laterais;
4. estabilidade do erro entre N=64 e N=128.

**Resultado atual:** 8/8 aprovados na CI GitHub Actions #8. A execução anterior 4/4 é apenas o histórico inicial, não o estado atual.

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


## 9. Auditoria direta do resto do operador até segunda ordem

Foi acrescentado o diagnóstico \`operator_expansion_remainder\`, que mede diretamente
\[
\frac{\|A_h(\varepsilon)-A_{0,h}-\varepsilon A_{1,h}-\varepsilon^2A_{2,h}\|_F}
{\|A_h(\varepsilon)\|_F}.
\]
Essa medição é anterior à evolução temporal: separa o truncamento de Taylor do operador dos erros introduzidos ao aplicar o semigrupo numérico.

Para \(N=64\), os valores locais foram:

| \(k\) | \(\varepsilon\) | Resto relativo de Frobenius |
|---:|---:|---:|
| 1 | 0,04 | \(6,11660\times10^{-5}\) |
| 1 | 0,02 | \(7,66198\times10^{-6}\) |
| 1 | 0,01 | \(9,58256\times10^{-7}\) |
| 3 | 0,04 | \(1,21321\times10^{-4}\) |
| 3 | 0,02 | \(1,52060\times10^{-5}\) |
| 3 | 0,01 | \(1,90203\times10^{-6}\) |

As razões ao reduzir \(\varepsilon\) pela metade foram, para \(k=1\), aproximadamente 7,9831 e 7,9958; para \(k=3\), 7,9785 e 7,9946. Isso é compatível com resto \(O(\varepsilon^3)\) do operador discreto nos parâmetros medidos.

O teste correspondente está incluído na CI #8. O log registra **8 testes executados, 8 aprovados**. Os oito incluem o resto cúbico do operador para \(k=1,3\), a escala cúbica da evolução de segunda ordem em três combinações de modos, e os testes estruturais já existentes.

**Limite:** a norma de Frobenius relativa é um diagnóstico finito-dimensional, não uma estimativa uniforme em \(N\), nem uma prova de convergência para o operador contínuo. A próxima análise deve estudar dependência em \(N\), \(k\) e normas induzidas/ponderadas, além do condicionamento do gerador em blocos.

## 10. Homologação ampliada e auditoria dimensional de s

A CI GitHub Actions **#9**, run `50153025343`, disparada pelo commit `8045394315dd41348ec4c21e025a3fe497ae3031`, foi concluída com sucesso. O job `tests` terminou com `success`, incluindo a etapa `Run Etapa 185 regression tests`. A bateria de oito testes cobre os controles estruturais, o resto cúbico do operador e a escala cúbica da evolução perturbativa em modos adicionais e múltiplas resoluções.

Foi acrescentada a auditoria `fundamentos/auditoria-dimensional-parametro-semigrupo-etapa185.md`. No experimento atual, a coordenada é adimensional e (s) é o parâmetro adimensional do semigrupo (e^{sA_h}). Se, condicionalmente, o operador representar difusão física num domínio de período (L), com difusividade (kappa), então
[
s=kappa t(2pi/L)^2,qquad t=sL^2/(4pi^2kappa).
]
Ainda não foram identificados (L) ou (kappa) físicos, nem demonstrado que o fluxo de calor matemático descreva a dinâmica da métrica. Portanto, não há conversão física legítima dos valores de (s) para segundos nesta etapa.


## 11. Dissipação da energia ponderada e conservação da massa — CI #13

Foi acrescentado o diagnóstico `run_energy_decay_case` ao código da Etapa 185, acompanhado de dois testes:
- a norma (L^2) ponderada é não crescente ao longo do semigrupo;
- a massa ponderada é conservada.

A identidade algébrica subjacente está demonstrada em `fundamentos/identidade-dissipacao-energia-ponderada-etapa185.md`. A implementação usa exatamente o operador
[
A_h=W^{-1}(-D_h^T K_hD_h).
]

**CI #13 aprovada:** run `50154097703`, job `154659233828`, commit testado `a1389374d460814d4a230efbcce1004fc0a7706f`. A etapa `Run Etapa 185 regression tests` terminou com sucesso: **10 testes executados, 10 aprovados**. O log confirma nominalmente `test_weighted_l2_energy_is_nonincreasing` e `test_weighted_mass_is_conserved_during_evolution`. A aprovação confirma que a bateria atual importa e executa, incluindo os dois novos testes.

**Interpretação:** há agora uma propriedade de estabilidade comprovada para o fluxo de calor discreto, além das verificações perturbativas. Isso não demonstra estabilidade de uma métrica cosmológica ou de perturbações físicas; essa extensão continua fora do alcance do modelo numérico atual.


## 12. Hiato espectral ponderado e decaimento exponencial — CI #16

Foi acrescentado o cálculo do primeiro autovalor positivo de
[
H=W^{-1/2}D^TKDW^{-1/2},
]
que é simétrica e semidefinida positiva. No subespaço de média ponderada nula, seu menor autovalor positivo (lambda_1) fornece a desigualdade discreta de Poincaré e o limite
[
|u(s)|_Wle e^{-lambda_1s}|u(0)|_W.
]

**CI #16 aprovada:** run `50154543406`, job `154660811549`, commit testado `2843ed2d3bc35e867ad1fa6078122c0255680355`. Foram executados **11 testes, todos aprovados**. O log confirma nominalmente `test_weighted_spectral_gap_and_poincare_bound`, além dos testes de dissipação e conservação.

A aprovação cobre o código e a regressão numérica do hiato em (N=32), (arepsilon=0.03), (k=2), incluindo quocientes de Rayleigh de vetores aleatórios com média ponderada removida. A prova analítica do limite exponencial está no documento de fundamentos citado no índice.

**Limite:** a taxa (lambda_1) é adimensional e dependente da discretização e dos parâmetros. Não representa uma taxa física até que a escala espacial e a difusividade sejam identificadas.


## 13. Correção de Nyquist e restrição a grades ímpares

A revisão do operador revelou que a derivada de Fourier real em (N) par anula também o modo de Nyquist. Isso cria um segundo modo nulo e impede aplicar a desigualdade de Poincaré apenas no subespaço de média ponderada zero.

A rotina do hiato agora aceita somente (N) ímpar e verifica que a nulidade numérica seja exatamente um. Os testes usam (N=33), rejeitam (N=32), e verificam convergência do hiato para (N=25,33,41).

A afirmação de hiato/Poincaré fica, portanto, restrita à implementação com grade ímpar. Os testes de dissipação e conservação em grades pares permanecem válidos, mas não provam decaimento exponencial no espaço de média nula.

CI #17 foi disparada pelos commits `f89578895d53fefbabe9dee487e316c82c89b89d` e `8adff2fe4f1c18962119803045d80bad0f314fe3`; estado a confirmar.


CI #18 aprovada: run `50154942771`, job `154662210492`, commit de teste `8adff2fe4f1c18962119803045d80bad0f314fe3`. **13 testes passaram**, incluindo rejeição explícita de grade par e convergência do hiato nas grades ímpares (N=25,33,41). O teste confirma numericamente a estabilidade do valor do hiato entre as duas maiores resoluções dentro da tolerância definida.


CI #19 aprovada: run `50155423564`, job `154663911433`, commit testado `a224760f4ae8787e0c8d8dcd3d0c05044cf9afa1`. **14 testes passaram**, incluindo `test_weighted_spectral_gap_decreases_with_amplitude`. A regressão automatizada confirma, para (N=41) e (k=1,2), a diminuição do hiato nas amplitudes avaliadas e a maior sensibilidade numérica para (k=2).

CI #21 aprovada: run `50155845345`, job `154665399372`, commit testado `146317f0050d228079cc4b45cbdc0f4efc5e2ab4`. **16 testes passaram**, incluindo `test_k2_gap_has_predicted_linear_splitting` e `test_other_modes_have_no_linear_gap_shift`. A aprovação cobre a regressão de quatro modos e a checagem da inclinação de primeira ordem. A derivação contínua e os valores numéricos de inclinação estão registrados em `fundamentos/perturbacao-do-hiato-espectral-modo-degenerado-k2-etapa186-2026-12-17.md`.

CI #22 aprovada: run `50156183811`, job `154666608625`, commit testado `b1878e9f6b622bb0bed1ec8a004f80e77ee15964`. **17 testes passaram**, incluindo `test_spectral_gap_is_even_under_amplitude_sign_flip`, que confirma numericamente a igualdade do hiato para amplitudes (+\varepsilon) e (-\varepsilon), nos modos (k=1,2,3,4), em (N=41).
