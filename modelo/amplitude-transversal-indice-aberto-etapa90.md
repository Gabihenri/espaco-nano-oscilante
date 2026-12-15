# Etapa 90 — amplitude transversal com índice aberto

## Questão

A etapa 89 deixou em aberto se a divergência de (LL\to TL_t) é criada apenas pela contração com a polarização móvel (t=(-s,c,0)), ou se já existe na resposta espacial antes dessa contração.

Mantemos o benchmark das etapas 81–89 e a cinemática
\[
n=(c,s,0),\qquad s=\sqrt{1-c^2},\qquad
t=(-s,c,0),\qquad
r=\frac{2c_L}{c_T+c_L}.
\]

## Construção com índice aberto

Substituímos a polarização transversal da perna final por um vetor arbitrário (e=(e_x,e_y,e_z)), mantendo fixos os quatro momentos e as outras polarizações. Como cada vértice é linear nessa polarização externa, a amplitude de árvore é uma forma linear:
\[
\mathcal M(e)=e_i\mathcal M_i.
\]
Os coeficientes (mathcal M_i) foram calculados separadamente usando o gerador da etapa 54. A soma inclui o contato quártico e os três canais de troca (s,t,u), com os modos internos longitudinal e os dois modos transversais. Os momentos e frequências são conservados em cada vértice.

O resultado fora da projeção física tem
\[
\mathcal M_z=0.
\]
As componentes cartesianas (x,y) são coeficientes de uma resposta com índice aberto; (e_x) e (e_y), isoladamente, não representam estados transversais físicos para todo (c).

## Projeção física

Para a perna final com momento paralelo a (n), o projetor transversal é
\[
P_{ij}=\delta_{ij}-n_i n_j.
\]
Como (n\cdot t=0), (n\cdot n=1), e a componente (z) é nula, a resposta física satisfaz a identidade exata
\[
\boxed{P_{ij}\mathcal M_j=t_i\mathcal M_t,\qquad
\mathcal M_t=t_i\mathcal M_i.}
\]
Portanto, a norma da resposta transversal é (|\mathcal M_t|).

A avaliação exata dos limites fornece, com (R=\sqrt{1677}):
\[
\boxed{
\lim_{c\to1^-}(1-c)\mathcal M_x
=-\frac{399272}{675}
+\frac{380248R}{26325}
}
\]
\[
\boxed{
\lim_{c\to1^-}s\mathcal M_y
=-\frac{516464}{675}
+\frac{163952R}{8775}
}
\]
e, crucialmente,
\[
\boxed{
\lim_{c\to1^-}s\mathcal M_t
=\frac{56416}{135}-\frac{53728R}{5265}
=:C.
}
\]
Numericamente, os três coeficientes são, respectivamente,
\[
1.0241621619\times10^{-5},\quad
-2.7599824889\times10^{-4},\quad
-2.9648149212\times10^{-4}.
\]
O último coincide exatamente com o coeficiente da etapa 88, agora reconstruído a partir da amplitude completa com todos os diagramas.

Logo,
\[
\boxed{\|P\mathcal M\|=|\mathcal M_t|
\sim\frac{|C|}{s}.}
\]
A projeção remove a componente cartesiana mais singular: (mathcal M_x\sim(1-c)^{-1}) não sobrevive como componente (x) física, pois
\[
(P\mathcal M)_x=-s\mathcal M_t\longrightarrow-C.
\]
Mas a componente física ao longo de (y) satisfaz
\[
(P\mathcal M)_y=c\mathcal M_t\sim C/s.
\]
Como (t\to(0,1,0)), a resposta transversal física continua divergente no limite colinear.

## Conclusão

**Demonstrado no benchmark:** a divergência (1/s) não é criada apenas pela escolha da polarização transversal móvel. A resposta espacial aberta possui componentes singulares, e a projeção transversal física ainda diverge como (1/s). O componente cartesiano (x), que apresenta a divergência mais forte (1/(1-c)), é removido pela projeção; a singularidade física remanescente é (1/s\sim\Delta_L^{-1/2}).

Essa conclusão é mais forte que a etapa 88, pois usa a amplitude completa, incluindo contato e os três canais de troca, e aplica o projetor físico antes de tomar o limite.

## Limites da conclusão

O resultado é uma amplitude de árvore no benchmark especificado. Não demonstra divergência de observável integrado, nem exclui regularização por efeitos de loop, largura, estados de onda ou cancelamentos em uma teoria mais completa. Também não prova unitariedade ou sua violação. A projeção resolve a dúvida sobre a origem puramente geométrica da contração, mas não a interpretação física final da singularidade.

## Verificação reproduzível

O script `verificadores/verificar_tensor_aberto_etapa90.py` monta os vértices com o gerador da etapa 54, soma contato e trocas (s,t,u), calcula as três componentes abertas, aplica (P_{ij}) e testa os limites exatos.

## Classificação

- **Demonstrado:** identidade (P\mathcal M=t(t\cdot\mathcal M)) e (\mathcal M_z=0).
- **Demonstrado:** a resposta transversal física diverge como (1/s), com coeficiente idêntico ao das etapas 87–88.
- **Demonstrado:** a divergência cartesiana mais forte de (mathcal M_x) é removida pela projeção física.
- **Em aberto:** correções quânticas, regularização, observáveis integrados e unitariedade.
