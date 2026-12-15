# Auditoria geométrica independente do setor tensorial — Etapa 202

**Data:** 15/12/2026  
**Modelo:** relatividade geral plana + campo escalar canônico minimamente acoplado.  
**Gauge de referência:** espacialmente plana no setor escalar de primeira ordem, com tensor TT separado.  
**Objetivo:** definir a rota independente pela equação geométrica ADM e estabelecer os controles do projetor TT antes de comparar numericamente com a ação cúbica da Etapa 200.

## 1. Auditoria bibliográfica

Nakamura desenvolveu as equações cosmológicas de segunda ordem em variáveis gauge-invariantes, incluindo o caso dominado por um único campo escalar, e demonstrou a geração de modos tensoriais e vetoriais por acoplamentos escalares. A revisão de perturbações de segunda ordem discute a extração tensorial da parte espacial das equações de Einstein. A revisão de relatividade numérica cosmológica ressalta que a escolha de lapse, shift e folheação é parte da descrição não linear ADM.

Referências:
- Nakamura, K. (2007), *Second-Order Gauge Invariant Cosmological Perturbation Theory: Einstein Equations in Terms of Gauge Invariant Variables*, Prog. Theor. Phys. 117, 17–74, DOI: 10.1143/PTP.117.17.
- Nakamura, K. (2010), *Second-Order Gauge-Invariant Cosmological Perturbation Theory: Current Status*, Adv. Astron. 2010, 576273, DOI: 10.1155/2010/576273.
- *Cosmology using numerical relativity*, Living Reviews in Relativity (2025), DOI: 10.1007/s41114-025-00058-z.

Essas fontes sustentam o método geométrico e a necessidade de controlar a gauge; não demonstram que a ação específica deste projeto esteja correta.

## 2. Convenções ADM

Usamos
\[
ds^2=-N^2dt^2+h_{ij}(dx^i+\beta^i dt)(dx^j+\beta^jdt)
\]
e definimos
\[
E_{ij}=\frac{1}{2N}
(\dot h_{ij}-D_i\beta_j-D_j\beta_i),
\qquad E=h^{ij}E_{ij}.
\]
Essa convenção tem sinal oposto à convenção frequentemente adotada para a curvatura extrínseca \(K_{ij}\): \(E_{ij}=-K_{ij}\).

A equação de evolução geométrica correspondente é
\[
\boxed{
(\partial_t-\mathcal L_\beta)E_{ij}
=D_iD_jN-N\,{}^{(3)}R_{ij}
-NEE_{ij}+2NE_{ik}E^k{}_j
+\kappa N\left[S_{ij}-\frac12h_{ij}(S-\rho)\right].
}
\]
Aqui \(D_i\) e \({}^{(3)}R_{ij}\) são a derivada covariante e o tensor de Ricci da hipersuperfície; \(\rho\) e \(S_{ij}\) são a densidade e a tensão espacial medidas pelo observador normal, e \(S=h^{ij}S_{ij}\).

A equação é a evolução espacial de Einstein escrita em variáveis ADM. A restrição hamiltoniana e a restrição de momento devem ser satisfeitas simultaneamente; não basta impor a equação de evolução isoladamente.

## 3. Separação de ordens

Escrevemos esquematicamente
\[
h_{ij}=a^2(\delta_{ij}+\gamma_{ij}^{(2)}),\quad
N=1+\alpha^{(1)}+\alpha^{(2)},\quad
\beta_i=\partial_i\chi^{(1)}+\beta_i^{(2)}.
\]
Os campos escalares de primeira ordem são \(Q,\alpha^{(1)},\chi^{(1)}\). A fonte tensorial de segunda ordem é formada por todos os termos quadráticos nesses campos na equação geométrica, incluindo:
- termos quadráticos em \(E_{ij}^{(1)}\);
- expansão de \(D_iD_jN\) e de \({}^{(3)}R_{ij}\);
- termos de Lie do shift;
- tensão espacial \(S_{ij}\) do campo escalar;
- correções de índices, determinante e conexão da métrica espacial.

A projeção TT elimina os termos puramente escalares lineares em um modo Fourier, mas não autoriza descartar produtos escalares antes de projetar: convoluções de modos distintos podem ter componente TT não nula.

Definimos a fonte geométrica \(\mathcal J_{ij}^{(2)}\) operacionalmente como o conjunto de todos os termos de ordem \((1,1)\), depois de mover para o lado direito os termos lineares em \(\gamma_{ij}^{(2)}\). A equação tensorial toma então a forma
\[
\ddot\gamma_{ij}^{(2)}+3H\dot\gamma_{ij}^{(2)}
-\frac{\nabla^2}{a^2}\gamma_{ij}^{(2)}
=\mathcal C\,\Lambda_{ij}{}^{lm}(\hat{\mathbf k})
\mathcal J_{lm}^{(2)}.
\]
O fator \(\mathcal C\) e a normalização exata de \(\mathcal J\) serão fixados pela extração explícita do operador linear tensorial, sem assumir convenções de outras referências.

## 4. Projetor TT em três dimensões

Para \(\mathbf k\ne0\):
\[
P_{ij}=\delta_{ij}-\hat k_i\hat k_j,
\]
\[
\boxed{
\Lambda_{ij,lm}=
\frac12(P_{il}P_{jm}+P_{im}P_{jl}-P_{ij}P_{lm}).
}
\]
O operador deve satisfazer:
\[
k_i\Lambda_{ij,lm}=0,\qquad
\delta_{ij}\Lambda_{ij,lm}=0,
\]
\[
\Lambda_{ij,ab}\Lambda_{ab,lm}=\Lambda_{ij,lm}.
\]
Para uma fonte simétrica \(A_{lm}\), a projeção \(\Lambda_{ij,lm}A_{lm}\) é simétrica, transversal e sem traço. O modo homogêneo \(k=0\) não recebe este projetor e deve ser tratado separadamente.

## 5. Ponte com a ação cúbica

A Etapa 201 obteve a fonte variando a ação reduzida
\[
L_3=A(t)\gamma_s+B(t)\dot\gamma_s,
\]
resultando em \(A-\dot B\). A rota desta etapa não reutiliza essa expressão: ela parte da equação geométrica acima, expande os objetos \(D_i\), \({}^{(3)}R_{ij}\), \(E_{ij}\), \(\rho\) e \(S_{ij}\), e só então aplica \(\Lambda\).

A comparação válida exigirá:
1. as mesmas variáveis e gauge de primeira ordem;
2. as mesmas convenções de \(E_{ij}\), \(\kappa\), Fourier e normalização de polarização;
3. satisfação das restrições hamiltoniana e de momento;
4. inclusão de todos os termos quadráticos, inclusive shift e conexão;
5. igualdade das fontes projetadas modo a modo, antes da integração temporal.

Se houver discrepância, ela será classificada como possível erro algébrico, convenção de sinal/normalização, termo de fronteira, uso incompleto das restrições ou diferença de variável tensorial/gauge. Não será corrigida por ajuste numérico ad hoc.

## 6. Validação executada nesta etapa

O verificador testa seis propriedades algébricas do projetor TT:
- transversalidade do projetor espacial \(P_{ij}\);
- simetria, transversalidade e traço nulo da saída;
- idempotência de \(\Lambda\);
- anulação de fontes de traço puro e longitudinais;
- preservação de tensores já TT;
- exclusão explícita do modo homogêneo.

Esses testes validam a infraestrutura matemática de projeção, não a expansão completa da fonte geométrica. A comparação numérica com a Etapa 201 permanece aberta até que todos os termos de \(\mathcal J_{ij}^{(2)}\) sejam implementados independentemente.

## 7. Conclusão e limites

**Estabelecido:** equação geométrica ADM com convenção de sinal explícita e definição operacional da fonte tensorial quadrática; propriedades do projetor TT.

**Verificado:** seis testes algébricos do projetor.

**Ainda não verificado:** equivalência da fonte geométrica completa com a derivada funcional da ação hQQ; consistência simultânea com as restrições; independência de gauge de qualquer observável.

**Não calculado:** espectro observável, energia de ondas gravitacionais, backreaction ou conversão para escala nanométrica.

A próxima etapa deve expandir explicitamente a equação ADM para os campos \(Q,\alpha_1,\chi_1\) e construir \(\mathcal J_{ij}^{(2)}\) termo a termo, mantendo um registro de cada contribuição.
