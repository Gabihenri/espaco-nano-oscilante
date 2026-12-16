# Redução pelas restrições escalares e regra da cadeia — Etapa 232

## 1. Objetivo e escopo

A Etapa 231 variou \(\alpha_{\mathbf r}\), \(\chi_{\mathbf s}\) e \(h_{\mathbf g}\) como amplitudes independentes. Agora comparamos essa variação com a variação do funcional após substituir as soluções lineares das restrições escalares, mantendo o fundo FLRW fixo.

Trabalhamos por canal ordenado \(\mathbf g+\mathbf r+\mathbf s=0\), com \(\mathbf r\) e \(\mathbf s\) tratados inicialmente como rótulos de modos independentes. As condições de realidade dos modos e a soma completa sobre canais exigem tratamento separado; não alteramos fatores de simetria nesta etapa.

## 2. Restrições usadas

Usamos as relações registradas na Etapa 226:
\[
\alpha_{\mathbf k}=A_k Q_{\mathbf k},\qquad
A_k:=\frac{\kappa\dot{\bar\phi}}{2H},
\]
\[
\chi_{\mathbf k}=K_k\left[
\dot{\bar\phi}\dot Q_{\mathbf k}
+V_\phi Q_{\mathbf k}
+2V\alpha_{\mathbf k}
\right],\qquad
K_k:=\frac{\kappa a^2}{2Hk^2}.
\]
Substituindo também \(\alpha_{\mathbf k}=A_kQ_{\mathbf k}\):
\[
\chi_{\mathbf k}
=K_k\left[
\dot{\bar\phi}\dot Q_{\mathbf k}
+W_k Q_{\mathbf k}
\right],\qquad
W_k:=V_\phi+2VA_k
=V_\phi+\frac{\kappa V\dot{\bar\phi}}{H}.
\]
Aqui \(V_\phi\) e \(V\) são avaliados no fundo \(\bar\phi(t)\). A derivada temporal de \(Q\) é mantida: a restrição do shift não é algébrica em \(Q\).

## 3. Funcional reduzido

Da Etapa 231,
\[
B_{\mathbf g\mathbf r\mathbf s}
=-\frac{a}{4\kappa}C_{\mathbf g\mathbf s}
\alpha_{\mathbf r}\chi_{\mathbf s},\qquad
C_{\mathbf g\mathbf s}=e_{ij}(\mathbf g)s_is_j.
\]
A substituição das restrições dá
\[
\boxed{
B_{\rm red}
=-\frac{\kappa a^3 C_{\mathbf g\mathbf s}\dot{\bar\phi}}
{16H^2s^2}\,
Q_{\mathbf r}
\left[
\dot{\bar\phi}\dot Q_{\mathbf s}
+W_s Q_{\mathbf s}
\right].
}
\]
O funcional reduzido do canal é
\[
S_{B,\rm red}^{(3)}=\int dt\,B_{\rm red}\dot h_{\mathbf g}.
\]
A dependência em \(\dot Q_{\mathbf s}\) significa que a equação reduzida para \(Q_{\mathbf s}\) contém uma derivada temporal adicional, proveniente da adjunta do operador de restrição.

## 4. Regra da cadeia funcional

Antes da redução, escreva as derivadas de Euler–Lagrange do canal isolado como
\[
\mathcal E_\alpha:=\frac{\delta S_B}{\delta\alpha_{\mathbf r}}
=B_{,\alpha}\dot h,\qquad
\mathcal E_\chi:=\frac{\delta S_B}{\delta\chi_{\mathbf s}}
=B_{,\chi}\dot h.
\]
Para rótulos independentes \(\mathbf r\ne\mathbf s\), as variações induzidas são
\[
\delta\alpha_{\mathbf r}=A_r\delta Q_{\mathbf r},
\]
\[
\delta\chi_{\mathbf s}
=K_s\left[
\dot{\bar\phi}\,\delta\dot Q_{\mathbf s}
+W_s\delta Q_{\mathbf s}
\right].
\]
Logo, integrando por partes o termo com \(\delta\dot Q_{\mathbf s}\), a regra da cadeia é
\[
\boxed{
\frac{\delta S_{B,\rm red}}{\delta Q_{\mathbf r}}
=A_r\mathcal E_\alpha,
\qquad
\frac{\delta S_{B,\rm red}}{\delta Q_{\mathbf s}}
=K_sW_s\mathcal E_\chi
-\frac{d}{dt}\left(K_s\dot{\bar\phi}\mathcal E_\chi\right).
}
\]
Todas as quantidades à direita são avaliadas após substituir as restrições. O segundo termo da expressão para \(Q_{\mathbf s}\) é indispensável: é a adjunta do operador diferencial que leva \(Q_{\mathbf s}\) a \(\chi_{\mathbf s}\).

Se \(\mathbf r=\mathbf s\), as duas dependências recaem sobre a mesma variável e devem ser somadas:
\[
\frac{\delta S_{B,\rm red}}{\delta Q_{\mathbf r}}
=A_r\mathcal E_\alpha
+K_rW_r\mathcal E_\chi
-\frac{d}{dt}\left(K_r\dot{\bar\phi}\mathcal E_\chi\right).
\]
A expressão depende da convenção de independência dos modos de Fourier; para campos reais, os pares \(\mathbf k\) e \(-\mathbf k\) devem ser tratados sem duplicar graus de liberdade.

## 5. Comparação das ordens de operação

A derivação simbólica mostra que **variar primeiro e depois puxar a variação pelas restrições** coincide com **substituir as restrições no funcional e variar o funcional reduzido**, desde que a regra da cadeia funcional completa seja aplicada.

O que não é equivalente é substituir as restrições nas equações independentes e simplesmente identificar \(\mathcal E_\chi\) com a equação de \(Q_{\mathbf s}\), omitindo
\[
-\frac{d}{dt}(K_s\dot{\bar\phi}\mathcal E_\chi).
\]
Esse termo não é opcional, pois \(\chi_s\) depende de \(\dot Q_s\).

## 6. Verificação e classificação

O verificador SymPy constrói o funcional reduzido e compara diretamente suas derivadas de Euler–Lagrange com as expressões de pullback. Testa também que a expressão para \(Q_s\) falha se o termo adjunto for omitido.

**Demonstrado neste modelo de canal:** a forma reduzida de \(B\) sob as restrições registradas, a regra da cadeia funcional e a igualdade entre as duas ordens corretas de operação para rótulos independentes.

**Em aberto:** soma sobre todos os canais, tratamento completo das condições de realidade e simetrias de Fourier, variação da ação ADM total, contribuições dos demais blocos e compatibilidade FLRW global. O resultado não prova equivalência entre as ações completas.

## 7. Reprodução

Comando: python verificadores/reducao-restricoes-variacao-B-etapa232.py

A CI dedicada instala SymPy e executa os testes. A verificação é simbólica e restrita ao canal definido acima.
