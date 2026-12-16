# Alcance numérico da expansão local da dobra C1 (γ = 0,03)

**Data:** 16/12/2026  
**Estado:** homologado pela CI 49831508957 (job 153540439206).

## Pergunta

Até que distância acima de \(\varepsilon_c\) a expansão
\[
\Omega_\pm-\Omega_c=\pm C\sqrt{\delta}+D\delta+O(\delta^{3/2}),
\qquad \delta=\varepsilon-\varepsilon_c,
\]
reproduz as raízes diretas da condição de neutralidade \(F(\varepsilon,\Omega)=0\)?
O objetivo é medir o domínio de validade numérico amostrado e quantificar o ganho da correção \(D\delta\), não provar um raio analítico de convergência.

## Dados de entrada homologados

\[
\varepsilon_c=0,712075729483388,\quad
\Omega_c=0,638124856774669,
\]
\[
C=0,05725133012512,\quad D=-0,08995695476375.
\]
Esses coeficientes foram obtidos por sensibilidades variacionais e homologados na CI 49828358967.

## Protocolo

Arquivo: `verificadores/C1_alcance_expansao_dobra_gamma003.py`.  
Workflow: `.github/workflows/C1-alcance-expansao-dobra-gamma003.yml`.

- Oito distâncias \(\delta\), de \(2,7329112\times10^{-8}\) até \(10^{-5}\).
- Dois ramos, esquerdo e direito.
- Raízes localizadas diretamente por mudança de sinal de \(F\) e bisseção de Brent.
- Três configurações DOP853 com tolerâncias distintas.
- Comparação da aproximação de um termo, \(\Omega_c\pm C\sqrt\delta\), com a aproximação de dois termos, incluindo \(D\delta\).
- Controle de Liouville para a monodromia amortecida e comparação entre as raízes obtidas nas três configurações.

O erro relativo corrigido é definido como
\[
E_2=\frac{|\Omega_{\rm raiz}-\Omega_{\rm dois\ termos}|}{C\sqrt\delta}.
\]
O protocolo exige \(E_2\leq10^{-4}\) em todas as amostras e ganho máximo global da correção superior a fator 50 em relação ao maior erro da aproximação de um termo.

## Resultados exploratórios preliminares — não homologados

Uma execução local indicou que a correção de dois termos continua próxima das raízes diretas até \(\delta=10^{-5}\). Na extremidade superior, o erro absoluto de dois termos foi da ordem de \(3,0\times10^{-9}\), enquanto o erro de um termo foi da ordem de \(9,0\times10^{-7}\). A validação definitiva depende dos logs da CI e das três configurações.

## Limites

Amostragem finita em oito amplitudes e duas raízes por amplitude não prova que não existam outras raízes ou componentes entre os pontos. O teste não determina raio de convergência da série, nem validade fora do intervalo ensaiado. A condição de traço pertence ao modelo C1 amortecido com modulação prescrita; não demonstra a derivação física da modulação nem resolve a compatibilidade FLRW ou a equivalência ADM completa versus ação cúbica.
