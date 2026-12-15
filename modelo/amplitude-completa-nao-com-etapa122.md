# Etapa 122 — contato quártico e amplitude completa no ponto não-COM

## 1. Objetivo e dados mantidos

Esta etapa conclui o cálculo iniciado nas Etapas 119–121 para a mesma cinemática não-COM, agora incluindo o contato quártico e os três canais de troca de árvore.

Mantemos
\[
a=c_L=1/\sqrt3,\quad b=c_T=4/5,\quad P=1,\quad Q=7/10,
\]
\[
p=(-P,0,0),\quad q=(Q,0,0),\quad
s=(t(y),y,0),\quad r=(-(P-Q+t(y)),-y,0),
\]
com
\[
b\sqrt{(P-Q+t)^2+y^2}+a\sqrt{t^2+y^2}=a(P+Q).
\]
Os parâmetros EFT são os mesmos da Etapa 113:
\[
q_{\rm phys}=\Lambda_4=Z=1,\quad
c_1=g,\quad c_2=-g+p_*,
\]
\[
g=\frac{\sqrt3(3b^2-1)^2}{36\sqrt3b^2+96b-12\sqrt3},
\]
\[
p_*=\frac{-7102049903018285349+
93113590594547204800\sqrt3}{23376442270682068725300}.
\]
Numericamente, \(c_1=0.0152833576746803501\ldots\) e
\(c_2=-0.00868802472808964772\ldots\).

Todas as pernas externas entram nos vértices na ordem \((p,q,-r,-s)\). A polarização externa final é a transversal no plano:
\[
e_r=(-y,R,0)/\sqrt{R^2+y^2},\quad R=P-Q+t(y),
\]
e as outras três polarizações externas são longitudinais.

## 2. Vértice quártico de contato

A partir da ação da Etapa 54,
\[
F^{(4)}=\frac{c_1}{\Lambda_4}Y^2+
\frac{c_2}{\Lambda_4}\operatorname{Tr}(\delta B_2^2),
\qquad Y=\operatorname{Tr}\delta B_2,
\]
e com normalização canônica \(Z^{-2}\), o coeficiente de quatro ondas distintas é
\[
V_4=\frac{2}{\Lambda_4Z^2}
\sum_{(ab)(cd)}
\left[
c_1\operatorname{Tr}(D_{ab})\operatorname{Tr}(D_{cd})
+c_2\operatorname{Tr}(D_{ab}D_{cd})
\right],
\]
\[
D_{ab}=(\omega_a\omega_b-\mathbf k_a\cdot\mathbf k_b)
(e_ae_b^T+e_be_a^T),
\]
com os três pareamentos \((01)(23),(02)(13),(03)(12)\). Essa é a mesma expressão geral de contato registrada na Etapa 46, agora avaliada na configuração não-COM atual.

A avaliação em \(y=0\) dá \(V_4(0)=0\). A primeira derivada é não nula:
\[
\boxed{V_4(y)=-0.00814333757327723022659\,y+O(y^2).}
\]
O contato é, portanto, regular e de ordem \(y\); não pode cancelar um termo \(1/y\).

## 3. Soma dos canais de troca

Para cada partição \((ij)|(kl)\), foram construídos
\[
\mathbf Q_{ij}=-(\mathbf k_i+\mathbf k_j),\qquad
\Omega_{ij}=-(\omega_i+\omega_j),
\]
e somadas as três polarizações internas em 3D: L, T no plano e T fora do plano. A contribuição segue a convenção já fixada:
\[
\mathcal M_{ij|kl}^{(\lambda)}
=-\frac{V_{L,\lambda}V_{R,\lambda}}
{\Omega_{ij}^2-c_\lambda^2|\mathbf Q_{ij}|^2}.
\]

Os canais cruzados, das Etapas 121, são regulares e começam em ordem \(y\). Somando seus estados internos:
\[
\boxed{
\mathcal M_{03|12}(y)+\mathcal M_{01|23}(y)
=0.0170924154999446610004\,y+O(y^2).
}
\]
O canal \((02)|(13)\) contém o estado interno longitudinal degenerado, já calculado nas Etapas 119–120:
\[
\mathcal M_{02|13}^{(L)}(y)
=\frac{0.001212062358228488\ldots}{y}+O(y),
\]
enquanto os estados transversais internos são regulares ou nulos. O denominador longitudinal é quadrático em \(y\), e o numerador começa linearmente; seu resíduo no próprio denominador continua nulo.

## 4. Amplitude completa de árvore

Com a convenção de sinal estabelecida nas etapas anteriores,
\[
\mathcal M_{\rm árvore}
=V_4+
\sum_{\text{três partições}}
\sum_{\lambda=L,T\parallel,T\perp}
\mathcal M_{\text{partição}}^{(\lambda)}.
\]
Combinando os resultados:
\[
\boxed{
\mathcal M_{\rm árvore}(y)
=\frac{0.001212062358228488\ldots}{y}+O(y).
}
\]
Em particular,
\[
\boxed{
\lim_{y\to0^+}y\,\mathcal M_{\rm árvore}(y)
=0.001212062358228488\ldots\ne0.
}
\]
A contribuição de contato e os canais cruzados são \(O(y)\). Portanto, não cancelam o termo \(1/y\) da troca longitudinal do canal \((02)|(13)\).

A convergência foi verificada numericamente resolvendo a equação on-shell sem truncar \(t(y)\), com 50 dígitos:
| \(y\) | \(y\,\mathcal M_{\rm árvore}(y)\) |
|---:|---:|
| \(10^{-4}\) | \(0.00121206205231082215\ldots\) |
| \(5\times10^{-5}\) | \(0.00121206228174900564\ldots\) |
| \(10^{-5}\) | \(0.00121206235516930792\ldots\) |

A aproximação converge ao coeficiente \(C=0.001212062358228488\ldots\) obtido anteriormente para a contribuição longitudinal singular.

## 5. Verificador

O script verificadores/verificar_amplitude_completa_nao_com_etapa122.py implementa:
- \(V_3\) a partir de \(F^{(3)}\) e \(V_4\) a partir de \(F^{(4)}\), sem inserir amplitudes finais como dados;
- solução numérica não truncada da conservação de energia;
- as três partições e as três polarizações internas;
- derivadas em \(y=0\) do contato e da soma dos canais cruzados;
- convergência de \(y\mathcal M_{\rm árvore}\) para o coeficiente singular anterior.

A expressão quártica é comparada à fórmula independente da Etapa 46; não se afirma execução do script no GitHub Actions/CI. A checagem numérica independente em mpmath foi executada durante esta etapa.

## 6. Classificação epistemológica

**Demonstrado numericamente, para os parâmetros, ponto não-COM, canal externo e polarização declarados:** o contato é \(O(y)\); os canais cruzados são \(O(y)\); a soma completa de árvore mantém o coeficiente não nulo \(C/y\).

**Resultado restrito:** a divergência angular da amplitude completa de árvore sobrevive nesta curva on-shell e nesta escolha de polarização externa no plano. Isso é mais forte que a conclusão de uma contribuição de troca isolada, mas não estabelece uma singularidade física universal.

**Em aberto:** natureza analítica da divergência em coordenadas cinemáticas independentes, estabilidade sob deformações não coplanares, outras polarizações externas, outros pontos de parâmetros, loops e efeitos gravitacionais. O resíduo definido pelo denominador longitudinal continua zero; não se deve chamar o resultado de polo simples com resíduo não nulo.

**Não afirmado:** divergência universal, violação de unitariedade, validade ou invalidade UV da EFT, nem originalidade.

## 7. Literatura e escopo

Mantêm-se como referências metodológicas de amplitudes:
- S. Badger et al., “On-Shell Techniques for Tree-Level Amplitudes”, *Scattering Amplitudes in Quantum Field Theory*, LNP 1021 (2024), DOI: https://doi.org/10.1007/978-3-031-46987-9_2.
- A. Brandhuber, J. Plefka e G. Travaglini, “The SAGEX review on scattering amplitudes Chapter 1: Modern fundamentals of amplitudes”, *J. Phys. A* 55 (2022) 443002, DOI: https://doi.org/10.1088/1751-8121/ac8254.

São referências metodológicas gerais; não constituem auditoria bibliográfica exaustiva da EFT específica. Nenhuma reivindicação de originalidade é feita.

## 8. Próxima etapa

Estudar a geometria local da superfície \(D_L=0\) na variedade cinemática on-shell não-COM, introduzindo uma segunda coordenada independente. O objetivo é distinguir a divergência ao longo da curva tangente \(y\) de uma singularidade transversal genuína da amplitude completa.
