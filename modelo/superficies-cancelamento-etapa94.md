# Etapa 94 — superfícies excepcionais e cancelamento do termo singular

## 1. Coeficiente e superfícies

Da etapa 91,
\[
C_{\rm gen}=K(c_L,c_T,q,\Lambda_{\rm EFT},Z)
(c_1+c_2)\,\mathcal B,
\]
onde
\[
\mathcal B=2c_1(c_L^2+1)+c_2(3-c_L^2),
\]
e
\[
K=-\frac{384c_Tq^2(c_L^2-1)(c_L-c_T)}
{\Lambda_{\rm EFT}^{8}Z^3c_L(c_L+c_T)^3}.
\]
Para (0<c_L<c_T), (c_L\ne1), (q\ne0), (Z>0) e escala EFT finita positiva, (K\ne0). Portanto as superfícies excepcionais são exatamente
\[
\boxed{c_1+c_2=0}\qquad\text{e}\qquad
\boxed{2c_1(c_L^2+1)+c_2(3-c_L^2)=0.}
\]
Elas são distintas em geral. O coeficiente dominante se anula também na união dessas superfícies.

## 2. Expansão dos vértices na superfície \(\mathcal B=0\)

Escrevemos
\[
V_L=s H(c),\qquad s=\sqrt{1-c^2}.
\]
O gerador da etapa 54 fornece (H(c)) como função racional algébrica, regular no limite frontal porque (|Q_t|\to(c_T-c_L)/(c_T+c_L)>0). Ao impor
\[
c_2=-\frac{2c_1(c_L^2+1)}{3-c_L^2},
\]
o numerador de (H(c)) contém o fator exato (c-1). Assim
\[
H(c)=O(1-c)=O(s^2),\qquad
V_L=O(s^3).
\]
O vértice direito (V_R) permanece limitado em geral. Como (D_{t,L}=O(s^2)),
\[
\boxed{\mathcal M_{t,L}=O(s)}
\]
nessa superfície. Logo, o termo (1/s) desaparece e a contribuição longitudinal ressonante tende a zero, em vez de divergir.

## 3. Expansão na superfície \(c_1+c_2=0\)

Impondo (c_2=-c_1), o numerador de (V_R) contém os fatores exatos
\[
(c-1)(c+1).
\]
Como seu denominador é regular no limite frontal,
\[
V_R=O(1-c)=O(s^2).
\]
O vértice esquerdo continua sendo (V_L=O(s)). Portanto
\[
\boxed{\mathcal M_{t,L}=O(s)}.
\]
Novamente, a troca longitudinal não deixa divergência; sua contribuição tende a zero.

## 4. Interseção das superfícies

Na superfície (c_2=-c_1),
\[
\mathcal B=c_1(3c_L^2-1).
\]
Para (c_1\ne0), a interseção não trivial ocorre em
\[
\boxed{c_L^2=1/3.}
\]
Nessa interseção, ambos os vértices adquirem os fatores adicionais: (V_L=O(s^3)) e (V_R=O(s^2)). Logo
\[
\boxed{\mathcal M_{t,L}=O(s^3).}
\]
Se (c_1=c_2=0), os vértices cúbicos da interação considerada desaparecem; é um caso ainda mais degenerado e não deve ser confundido com uma teoria genericamente interagente.

## 5. Consequência para a amplitude completa

Os demais canais são (O(1)) no limite frontal pela análise das etapas 92–93. Nas duas superfícies excepcionais, o canal (t,L) passa a (O(s)), portanto não gera divergência. A amplitude completa fica **limitada**:
\[
\mathcal M_{\rm total}=O(1).
\]
Não afirmamos que o limite total seja zero: os diagramas regulares podem deixar uma constante finita. Esta etapa não calcula essa constante.

A ordem (O(s)) refere-se especificamente à contribuição (t,L), não à amplitude completa.

## 6. Relação com a janela local

Na janela local da etapa 91, (c_1+c_2>0) e (mathcal B>0), logo nenhuma das superfícies excepcionais intersecta o interior admissível. A singularidade dominante permanece presente em toda essa janela, sob as hipóteses já explicitadas. As superfícies desta etapa pertencem ao espaço paramétrico mais amplo, fora daquela janela.

## 7. Verificação

O script `verificadores/verificar_cancelamentos_excepcionais_etapa94.py` importa o gerador de vértices da etapa 54, constrói os dois vértices e certifica os fatores (c-1) e ((c-1)(c+1)) nas superfícies excepcionais.

## Classificação

- **Demonstrado algebricamente:** as duas superfícies que anulam (C_{\rm gen}).
- **Demonstrado:** (V_L=O(s^3)) na superfície (mathcal B=0).
- **Demonstrado:** (V_R=O(s^2)) na superfície (c_1+c_2=0).
- **Demonstrado:** a contribuição (t,L) é (O(s)) em cada superfície e (O(s^3)) na interseção não trivial.
- **Consequência:** a amplitude completa é limitada nessas superfícies, mas seu limite finito não foi calculado.
- **Em aberto:** valor da amplitude total no limite, possíveis zeros adicionais desse valor, loops e validade perturbativa.
