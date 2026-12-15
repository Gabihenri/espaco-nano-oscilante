# Estudo de fundamentos — média da métrica, curvatura e backreaction

**Data:** 15/12/2026  
**Vínculo:** estudo paralelo de fundamentos; não constitui a Etapa 179 e não altera a validação pendente da Etapa 178.

## 1. Pergunta de investigação

Se uma perturbação métrica microscópica tem média nula, isso implica que sua contribuição gravitacional efetiva também seja nula?

**Resposta preliminar:** não. A não linearidade do tensor de Einstein impede essa inferência em geral.

## 2. Expansão perturbativa

Considere, formalmente,

\[
g_{\mu\nu}(\epsilon)=\bar g_{\mu\nu}+\epsilon h_{\mu\nu}
+\epsilon^2 j_{\mu\nu}+O(\epsilon^3),
\]

onde \(\bar g\) é a métrica de fundo, \(h\) a perturbação de primeira ordem e \(j\) uma correção de segunda ordem. A expansão do tensor de Einstein tem a estrutura

\[
G_{\mu\nu}[g]=G_{\mu\nu}[\bar g]
+\epsilon G^{(1)}_{\mu\nu}[h]
+\epsilon^2\big(G^{(1)}_{\mu\nu}[j]
+G^{(2)}_{\mu\nu}[h,h]\big)+O(\epsilon^3).
\]

Para um operador de média linear, se a média de \(h\) for nula e as hipóteses permitirem comutar a média com o operador diferencial linear, então a contribuição média de primeira ordem pode desaparecer. Isso não elimina, porém,

\[
\left\langle G^{(2)}_{\mu\nu}[h,h]\right\rangle,
\]

que é quadrática em \(h\) e suas derivadas. Em geral,

\[
\left\langle G_{\mu\nu}[g]\right\rangle
\ne G_{\mu\nu}[\langle g\rangle].
\]

A expressão é esquemática: uma média geométrica/covariante precisa ser definida com cuidado, pois tensores em pontos distintos não podem ser simplesmente somados sem uma regra de transporte ou estrutura adicional.

## 3. O que a literatura já estabelece

### 3.1 Isaacson (1968): limite de alta frequência

Isaacson desenvolveu uma expansão de ondas gravitacionais de pequeno comprimento de onda em relação à escala de curvatura do fundo. Ao tratar os termos não lineares e aplicar uma média sobre muitas oscilações, obteve um tensor efetivo de energia-momento para ondas gravitacionais. O ponto decisivo para este projeto é que termos quadráticos nas derivadas da perturbação podem sobreviver à média, mesmo quando a oscilação linear média é nula.

Referências:
- R. A. Isaacson, *Gravitational Radiation in the Limit of High Frequency. I*, Phys. Rev. 166, 1263 (1968), [DOI 10.1103/PhysRev.166.1263](https://doi.org/10.1103/PhysRev.166.1263).
- R. A. Isaacson, *Gravitational Radiation in the Limit of High Frequency. II*, Phys. Rev. 166, 1272 (1968), [DOI 10.1103/PhysRev.166.1272](https://doi.org/10.1103/PhysRev.166.1272).

**Limite de aplicação:** o formalismo de Isaacson não pode ser transferido automaticamente para qualquer oscilação métrica nanométrica. É necessário demonstrar amplitude pequena, separação de escalas, regime de alta frequência pertinente, condições de gauge e controle dos termos de ordem superior.

### 3.2 Green–Wald (2011, 2013): limite matemático para inomogeneidades pequenas

Green e Wald formularam condições precisas para famílias de métricas próximas de um fundo, admitindo flutuações de matéria em pequenas escalas. Sob as hipóteses do teorema — incluindo a condição de energia fraca para a matéria — o tensor efetivo de backreaction resultante é sem traço e satisfaz condição de energia. Nesse enquadramento, a backreaction não reproduz uma fonte do tipo energia escura.

Referências:
- S. R. Green e R. M. Wald, *A new framework for analyzing the effects of small scale inhomogeneities in cosmology*, Phys. Rev. D 83, 084020 (2011), [DOI 10.1103/PhysRevD.83.084020](https://doi.org/10.1103/PhysRevD.83.084020), [arXiv:1011.4920](https://arxiv.org/abs/1011.4920).
- S. R. Green e R. M. Wald, *Examples of backreaction of small scale inhomogeneities in cosmology*, Phys. Rev. D 87, 124037 (2013), [DOI 10.1103/PhysRevD.87.124037](https://doi.org/10.1103/PhysRevD.87.124037).

**Limite de aplicação:** a conclusão depende das hipóteses técnicas e da classe de famílias métricas considerada; não é um teorema universal sobre toda proposta de microestrutura do espaço-tempo.

### 3.3 Buchert e o debate sobre médias cosmológicas

A média espacial de escalares em uma foliação e a abordagem covariante de médias são programas distintos. As equações efetivas dependem da definição da média, da foliação e das variáveis consideradas. A literatura inclui críticas recíprocas sobre a generalidade e a interpretação física dos resultados de backreaction.

Referências:
- T. Buchert, *Toward physical cosmology: focus on inhomogeneous geometry and its non-perturbative effects*, Class. Quantum Grav. 28, 164007 (2011), [DOI 10.1088/0264-9381/28/16/164007](https://doi.org/10.1088/0264-9381/28/16/164007).
- T. Buchert et al., *Is there proof that backreaction of inhomogeneities is irrelevant in cosmology?*, Class. Quantum Grav. 32, 215021 (2015), [arXiv:1505.07800](https://arxiv.org/abs/1505.07800).
- C. Clarkson, G. Ellis, J. Larena e O. Umeh, *Does the growth of structure affect our dynamical models of the Universe?*, Rep. Prog. Phys. 74, 112901 (2011), [DOI 10.1088/0034-4885/74/11/112901](https://doi.org/10.1088/0034-4885/74/11/112901).

## 4. Consequência para o Espaço Nano-Oscilante

A hipótese de oscilação com média nula não basta para concluir que a geometria macroscópica permaneça inalterada. Precisamos calcular, pelo menos, os termos quadráticos de derivadas e verificar se:

1. permanecem finitos no limite de escala curta;
2. dependem da amplitude e do comprimento de onda de modo controlável;
3. obedecem às identidades de Bianchi e à conservação efetiva apropriada;
4. podem ser escritos como tensor efetivo covariante no regime definido;
5. são compatíveis com as condições de energia e com o limite FLRW;
6. produzem contribuição observável sem violar restrições locais e cosmológicas.

Para uma escala característica \(\ell\sim10^{-9}\,\mathrm m\), a frequência espacial característica é da ordem de \(1/\ell\), mas isso, isoladamente, não determina a frequência temporal, a amplitude, a energia efetiva nem a validade da aproximação de alta frequência. Essas grandezas devem ser especificadas separadamente.

## 5. Próximo cálculo controlado

Antes de atribuir qualquer interpretação cosmológica, escolher um ansatz explícito e calcular:

\[
\Delta G_{\mu\nu}^{(2)}
=G_{\mu\nu}^{(2)}[h,h]
+G_{\mu\nu}^{(1)}[j],
\]

mantendo separados:
- média da perturbação;
- média dos produtos de derivadas;
- termos de segunda ordem da métrica;
- dependência da escolha de coordenadas/gauge;
- regra de média e escala do domínio.

O primeiro teste deve ser local e analítico, em fundo de Minkowski, com uma perturbação periódica simples e amplitude controlada. Só depois se generaliza para fundo FLRW. Não se deve interpretar uma perturbação periódica arbitrária como solução das equações de Einstein sem verificar as equações e as restrições.

## 6. Classificação atual

- **Demonstrado na literatura:** termos não lineares/quadráticos podem produzir contribuição efetiva após média; Isaacson fornece um exemplo controlado no limite de ondas gravitacionais de alta frequência.
- **Demonstrado sob hipóteses específicas:** o resultado de Green–Wald sobre o tensor efetivo sem traço e condições de energia.
- **Não demonstrado para este projeto:** que uma oscilação métrica nanométrica específica gere backreaction não nula, finita ou cosmologicamente relevante.
- **Em aberto:** ansatz físico, amplitude, frequência temporal, regra de média covariante, conservação e limites experimentais.
- **Sem alegação de originalidade:** os mecanismos de média não linear e backreaction têm literatura extensa; a possível especificidade do modelo ainda precisa ser definida e comparada.

## 7. Decisão metodológica

Este registro é um estudo de fundamentos independente da validação computacional da Etapa 178. Não abre a Etapa 179, não altera o modelo canônico e não autoriza qualquer conclusão sobre energia escura.
