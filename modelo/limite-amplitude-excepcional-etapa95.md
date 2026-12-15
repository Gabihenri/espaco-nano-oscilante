# Etapa 95 — limite físico da amplitude completa em um ponto excepcional

## 1. Ponto paramétrico

Escolhemos
\[
c_L=\frac12,\quad c_T=\frac34,\quad
c_1=1,\quad c_2=-\frac{10}{11},\quad
q=1,\quad \Lambda_{\rm EFT}^4=10,\quad Z=1.
\]
A condição de cancelamento do segundo vértice é satisfeita:
\[
2c_1(c_L^2+1)+c_2(3-c_L^2)
=\frac52-\frac{10}{11}\frac{11}{4}=0.
\]
A razão cinemática é (r=2c_L/(c_T+c_L)=4/5). A escolha está fora da janela local da etapa 91; é um ponto algébrico excepcional, não uma alegação de viabilidade cosmológica.

## 2. Soma completa

Usando o gerador da etapa 54, a soma contém:
- vértice quártico de contato;
- troca no canal (s);
- troca no canal (t);
- troca no canal (u);
- modo interno longitudinal e os dois estados transversais em cada canal.

Mantemos aberta a polarização espacial da perna transversal de saída:
\[
\mathcal M(e)=e_i\mathcal M_i.
\]
Com (s=\sqrt{1-c^2}), o resultado é
\[
\mathcal M_x=
-\frac{2cP_6(c^2)}
{378125(c-1)(c+1)(72c-73)(72c+73)},
\]
\[
\mathcal M_y=
-\frac{2sQ_6(c^2)}
{378125(c-1)(c+1)(72c-73)(72c+73)},
\qquad \mathcal M_z=0,
\]
onde
\[
P_6(u)=352014336u^3-2219515904u^2
+3410443479u-1543077631,
\]
\[
Q_6(u)=1324118016u^3-5964183808u^2
+7950822077u-3310892005.
\]

## 3. Projeção física e limite

Para (n=(c,s,0)) e (t=(-s,c,0)), a projeção transversal física dá
\[
P_{ij}\mathcal M_j=t_i\mathcal M_t,
\qquad \mathcal M_t=-s\mathcal M_x+c\mathcal M_y.
\]
A expressão simplificada é
\[
\boxed{
\mathcal M_t=
-\frac{4cs(486051840c^4-1386282112c^2+883907187)}
{378125(72c-73)(72c+73)}.
}
\]
Os fatores do denominador não se anulam em (c=1), portanto
\[
\boxed{\lim_{c\to1^-}\mathcal M_t=0.}
\]
Mais precisamente, a expressão é (s) vezes uma função regular em (c=1), logo (\mathcal M_t=O(s)).

A resposta cartesiana aberta contém uma componente (\mathcal M_x=O((1-c)^{-1})), mas ela não é um estado físico transversal. Após projeção, a resposta física tende a zero. Isto reforça a necessidade de projetar antes de interpretar a singularidade.

## 4. Interpretação e limites

**Demonstrado neste ponto paramétrico:** a soma completa de árvore, incluindo contato e os três canais, tem amplitude transversal física que tende a zero no limite frontal.

**Não demonstrado:** que o limite seja zero em toda a superfície (\mathcal B=0), ou em toda a superfície (c_1+c_2=0). Também não se afirma estabilidade gravitacional, unitariedade, finitude de observáveis integrados ou comportamento a loops.

## 5. Verificação reproduzível

O script `verificadores/verificar_limite_finito_excepcional_etapa95.py` importa o gerador da etapa 54, monta a soma completa e compara as componentes abertas com as expressões fechadas acima, além de testar o limite projetado.

## Classificação

- **Demonstrado no ponto escolhido:** expressões exatas das três componentes abertas.
- **Demonstrado no ponto escolhido:** projeção transversal e limite nulo.
- **Em aberto:** dependência do limite finito ao longo das superfícies excepcionais completas e possíveis zeros adicionais.
