# Etapa 154 — montagem dos vértices físicos em jatos

## Objetivo

Substituir os vetores artificiais usados nos testes da Etapa 153 pela cinemática do problema, mantendo a extensão assinada \(z^2=u\) e a derivada angular dual.

## Construção cinemática

Usamos
\[
t=-1-u,\quad x(u)=\frac{1-u}{1+7u},\quad
y(z)=z\bar y(u),
\]
com \(S_0(u),R_0(u),\bar y(u)\) e \(\overline{\dot S}(u)\) fornecidos pelo verificador da Etapa 152.

Os vetores no ponto \(\theta=0\) e suas derivadas angulares são montados por
\[
p=(-1,0,0),\quad q=(Qx,Qy,0),\quad s=S_0(x,y,0),
\]
\[
\partial_\theta s=(\dot Sx-S_0y,\dot Sy+S_0x,0),
\]
\[
r=p+q-s,\qquad q_i=q-s.
\]
Aqui \(\dot S=z\overline{\dot S}(u)\), de modo que os termos ímpares em \(z\) são preservados.

## Normas e polarizações

As normas são calculadas a partir dos produtos internos dos vetores duais. O código exige que os radicandos sejam pares em \(z\), condição necessária para usar a raiz formal local em \(u\). As polarizações implementadas reproduzem as convenções do avaliador matricial anterior:
\[
e_p=(-1,0,0),\quad e_q=(x,y,0),
\]
\[
e_{m_r}=(r_y/|r|,-r_x/|r|,0),\quad
e_{m_s}=(s_x/|s|,s_y/|s|,0),\quad
e_i=(q-s)/|q-s|.
\]

## Vértices

O script constrói as três ondas de cada vértice com as energias e momentos do modelo e avalia a expressão matricial
\[
V=\sum_{i=1}^3\left(2\,\mathrm{tr}(A_i)\mathrm{tr}(D_{jk})
+2t\,\mathrm{tr}(A_iD_{jk})\right),
\]
com
\[
A_i=i(k_ie_i^T+e_ik_i^T),\quad
D_{jk}=(\omega_j\omega_k-k_j\!\cdot k_k)
(e_je_k^T+e_ke_j^T).
\]
A quantidade-alvo nesta etapa é \(F(u)=\partial_\theta V_L(0)\,V_R(0)\).

## Verificações programadas

O verificador compara formalmente \(|r|\) com \(R_0\) e \(|s|\) com \(S_0\), imprime os resíduos do vértice esquerdo em \(\theta=0\), a derivada angular, o vértice direito e os coeficientes de \(F\). Também exige que a parte ímpar de \(F\) desapareça, conforme a simetria estabelecida na Etapa 148.

**Estado de execução:** o script foi publicado e relido no GitHub, mas não foi executado nesta sessão. Portanto, ainda não há coeficientes \(c_4,c_6\) certificados nesta etapa. A comparação independente com o avaliador da Etapa 133 permanece pendente.

## Classificação

- **Construção algébrica:** vetores físicos, derivadas angulares e polarizações foram traduzidos para jatos formais.
- **Verificações codificadas:** identidades das normas, resíduos do vértice e paridade da quantidade-alvo.
- **Em aberto:** execução integral, comparação independente e certificação exata dos coeficientes.

## Próximo passo

Executar o verificador em ambiente limpo, resolver qualquer discrepância e comparar coeficiente a coeficiente com a expansão independente do avaliador matricial.
