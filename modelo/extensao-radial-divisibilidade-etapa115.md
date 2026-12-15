# Etapa 115 — extensão radial on-shell e divisibilidade local

## 1. Estado do repositório
HEAD inicial verificado: `9fc225eefd5b9a01c44ea881a8a6bbd4cc94b482`, branch `main`.

## 2. Construção de uma segunda coordenada cinemática
A Etapa 114 mostrou que variar (b) não fornece uma segunda coordenada cinemática: (b) é parâmetro do modelo. Há, porém, uma deformação cinemática independente que preserva as condições externas já impostas: a dilatação radial comum de todos os momentos e frequências.

Se ((k_i,\omega_i)) é a configuração da Etapa 113, definimos
[
(k_i,\omega_i)\longmapsto(\rho k_i,\rho\omega_i),\qquad \rho>0.
]
Como as dispersões são lineares e homogêneas, as condições on-shell permanecem satisfeitas. A conservação de energia e momento também permanece satisfeita, pois ambas as somas são multiplicadas por (\rho). A direção angular continua parametrizada por (\varepsilon). Assim, ((\rho,\varepsilon)) fornece uma família on-shell de duas variáveis cinemáticas independentes, localmente perto ((1,0)).

## 3. Denominador na família ampliada
Da identidade da Etapa 113:
[
D_L(1,\varepsilon)=2a^2r(\sqrt{1-\varepsilon^2}-1).
]
Sob dilatação radial, (Q\mapsto\rho Q), (\Omega\mapsto\rho\Omega), portanto
[
D_L(\rho,\varepsilon)=\rho^2D_L(1,\varepsilon)
=-a^2r\rho^2\varepsilon^2+O(\varepsilon^4).
]
Em ((\rho,\varepsilon)=(1,0)), o denominador continua tendo zero quadrático na direção angular. A coordenada radial é tangencial ao conjunto de zeros (\varepsilon=0); não transforma (D_L) em coordenada transversal regular.

## 4. Numerador e teste de divisibilidade
O vértice cúbico gerado na Etapa 54 é homogêneo de grau três em momentos e frequências: cada termo contém exatamente três fatores cinemáticos. Logo, o produto dos dois vértices, que é o numerador longitudinal (N_L), é homogêneo de grau seis:
[
N_L(\rho,\varepsilon)=\rho^6N_L(1,\varepsilon).
]
Na fatia (p=p_*), (b=4/5), a Etapa 113 demonstrou
[
N_L(1,\varepsilon)=n_1\varepsilon+O(\varepsilon^2),\qquad n_1\ne0.
]
Consequentemente,
[
N_L(\rho,\varepsilon)=\rho^6n_1\varepsilon+O(\varepsilon^2),
]
e
[
\mathcal M_L(\rho,\varepsilon)
=-\frac{n_1}{a^2r}\frac{\rho^4}{\varepsilon}+O(1)
]
(com a convenção de sinal de (n_1) herdada da definição de (N_L)).

Isso dá um teste local decisivo na família analítica de duas variáveis: (D_L) começa em ordem (\varepsilon^2), enquanto (N_L) começa em ordem (\varepsilon). Portanto (N_L) **não é divisível por (D_L)** no anel de funções analíticas locais em ((\rho,\varepsilon)). Se existisse função analítica (G) com (N_L=D_LG), o numerador teria ordem angular pelo menos dois, contradizendo (n_1\ne0).

## 5. O que esse resultado significa — e o que não significa
**Demonstrado nesta família on-shell de duas variáveis:** a divergência (1/\varepsilon) persiste; o numerador não é localmente múltiplo do denominador; a dilatação radial não remove a divergência e fornece uma direção tangencial independente.

Isso é mais forte que a análise de uma curva isolada, mas ainda não é a análise genérica de uma vizinhança do espaço de fase físico completo. A família radial-angular pode ser uma subvariedade especial; não prova que o conjunto (D_L=0) seja uma superfície regular no espaço de fase completo, nem que a singularidade sobreviva a todas as deformações cinemáticas admissíveis. Também não basta, isoladamente, para chamar o comportamento de polo físico padrão: a ordem quadrática em uma coordenada angular e a degenerescência do gradiente permanecem.

Não se conclui que a amplitude total seja singular, pois ainda falta somar os demais estados/canais e testar cancelamentos. A conclusão é para a contribuição longitudinal separada no canal ((0,2)|(1,3)).

## 6. Verificação computacional
O verificador `verificadores/verificar_extensao_radial_etapa115.py` testa as leis de escala, a expansão do denominador e a incompatibilidade entre as ordens de anulação. A álgebra foi executada independentemente nesta sessão. O script não foi executado no GitHub Actions; não se afirma que CI o tenha validado.

## 7. Literatura metodológica e limite da comparação
A linguagem de resíduo/fatorização deve ser aplicada ao limite de um invariante de propagador e não inferida apenas de uma curva coordenada. Como referências metodológicas já registradas:
- S. Badger et al., “On-Shell Techniques for Tree-Level Amplitudes”, *Scattering Amplitudes in Quantum Field Theory*, LNP 1021 (2024), DOI: https://doi.org/10.1007/978-3-031-46987-9_2.
- A. Brandhuber, J. Plefka e G. Travaglini, “The SAGEX review on scattering amplitudes Chapter 1: Modern fundamentals of amplitudes”, *J. Phys. A* 55 (2022) 443002, DOI: https://doi.org/10.1088/1751-8121/ac8254.

Essas referências são escudo metodológico, não validação da interpretação física específica nem reivindicação de originalidade.

## 8. Classificação e próxima questão
- **Demonstrado:** família on-shell radial-angular; (D_L\sim\varepsilon^2), (N_L\sim\varepsilon); não divisibilidade local nessa família; amplitude longitudinal (\sim1/\varepsilon).
- **Em aberto:** extensão a coordenadas genéricas do espaço de fase; análise de todos os canais e polarizações; eventual cancelamento na amplitude completa; natureza física da singularidade.
- **Não afirmado:** polo simples genérico, polo físico, polo espúrio ou originalidade.

Próximo passo: identificar se existe uma deformação on-shell adicional, não equivalente à dilatação e à rotação global, que varie a transferência longitudinal independentemente. Em seguida, calcular o numerador e o denominador sem restringir previamente à subfamília radial-angular.
