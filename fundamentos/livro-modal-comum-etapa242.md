# Livro modal comum dos blocos geométricos e variacionais não diretos — Etapa 242

## 1. Objetivo e alcance

Esta etapa reúne, numa única tríade ordenada de Fourier, os blocos já derivados separadamente nas Etapas 200, 204, 205, 230–232, 239–241. A meta é obter um livro de kernels sem alterar convenções ou declarar equivalência antes de comparar os funcionais completos.

Usamos g+r+s=0, g diferente de zero, polarização TT e modos espaciais exp(i k.x). O modo tensorial é parametrizado por gamma_ij=(e_ij/2)h_g, de modo que T_ij=dot(gamma)_ij/2=e_ij dot(h_g)/4, em concordância com a convenção T_g=e/4 usada na Etapa 231. O fundo a(t), H(t), phidot(t) e kappa são mantidos fixos na variação tensorial.

## 2. Lado geométrico: J_Lie + J_ext

Defina
E_ij(p)=p_i p_j chi_p-a^2 H alpha_p delta_ij,
X_i^j(p)=p_i p_j chi_p/a^2-H alpha_p delta_i^j.

O núcleo ordenado de Lie é
L_ij(p,q)=-(p.q/a^2)chi_p E_ij(q)
-(q_j q_k/a^2)chi_q E_ik(p)
-(q_i q_k/a^2)chi_q E_kj(p).
A convolução é a soma sobre todos os pares ordenados p+q=g. A projeção TT é aplicada somente no modo de saída g.

O núcleo extrínseco ordenado é
K_ij(p,q)=2 X_i^m(p)X_mj(q)-tr(X(p))X_ij(q)+H alpha_p X_ij(q).
A contribuição covariante com índices inferiores é a^2 Lambda_g[K(p,q)], somada sobre os pares ordenados. A forma contém o fator a^2 da conversão do bloco misto da equação ADM.

Assim, na convenção da Etapa 239,
J_nd(g)=Lambda_g sum_{p+q=g}[L(p,q)+a^2 K(p,q)],
e a fonte geométrica não direta é S_geom,nd=2 J_nd/a^2.

## 3. Lado variacional: A_shift, A_grav e B

Para cada tripla g+r+s=0, defina
S_i^j(r)=r_i r_j chi_r/a^2,
T_i^j(g)=e_i^j dot(h_g)/4.

A abreviação R^i_j da Etapa 200 é o termo misto gamma–chi da expansão de E^i_j, não um tensor de Ricci:
R^i_j(g,s)=a^-2[gamma^{ik}(g)(-s_k s_j)chi_s
+Gamma^m_{ell j}(g)(i s_m)chi_s delta^{i ell}],
com gamma_ij=e_ij h_g/2 e
Gamma^m_{ell j}(g)=i/4(g_ell e_mj+g_j e_mell-g_m e_ell j)h_g.
Escreva R^i_j=Rhat^i_j(g,s)h_g chi_s. A contração de traço satisfaz
tr Rhat(g,s)=-e_ij s_i s_j/(2a^2).

O coeficiente estático gravitacional é obtido diretamente dos três termos sem dot(h) da ação cúbica da Etapa 200. Para o canal ordenado:
A_grav(g;r,s)=a^3/(2kappa)[4H alpha_r tr(R(g,s))
+2 tr(S(r)R(g,s))-2 tr(S(r))tr(R(g,s))]/h_g.
Aqui S(r) já contém chi_r e R(g,s) já contém h_g chi_s; a divisão por h_g extrai o coeficiente que multiplica h_g. A soma sobre r,s percorre todos os canais ordenados, sem multiplicidade adicional.

O vértice matéria–shift dá
A_shift(g;r,s)=-(a phidot/2)e_ij(g)r_i s_j Q_r chi_s. O fator 1/2 vem de gamma_ij=e_ij h_g/2; o sinal negativo vem de i^2=-1.
O coeficiente temporal é mantido exatamente como estabelecido na Etapa 231:
B(g;r,s)=-a/(4kappa)e_ij(g)s_i s_j alpha_r chi_s.
A contribuição variacional tensorial completa deste setor é, portanto,
S_var,nd=8kappa/a^3 [sum(A_shift+A_grav)-d/dt sum(B)],
na convenção cossenoidal da Etapa 240. A derivada temporal atua sobre todos os fatores temporais de B, inclusive a, alpha, chi e qualquer coeficiente de polarização se a base escolhida depender do tempo. Nesta etapa a base e os momentos comóveis são fixos.

## 4. Resíduo comum e cancelamento direto

A expressão a auditar é
Delta_nd(g)=2/a^2 J_nd(g)
-8kappa/a^3 [A_shift(g)+A_grav(g)-dot B(g)],
com as somas ordenadas e as condições de realidade aplicadas uma única vez, conforme as Etapas 233–238.

O vértice direto não aparece neste resíduo: ele cancela exatamente entre 2kappa/a^2 Lambda[partial Q partial Q] e 4kappa/a^3 times (a/2)Lambda[partial Q partial Q], como nas Etapas 239–240.

A expressão acima é um livro de comparação, não uma identidade nula. Em particular:
- não se substituem as EOM escalares;
- não se mistura a fronteira [B delta h] com [fB], f=8kappa/a^3;
- não se somam separadamente coeficientes estáticos C_11 com diferenças EOM-proporcionais de dot(B);
- não se introduz fator dois por troca de slots ou por conjugação além do já definido na soma completa de Fourier.

## 5. Verificação simbólica e classificação

O verificador usa uma polarização TT unitária e uma tríade planar não colinear de controle para testar:
1. simetria, transversalidade e traço nulo da polarização de saída;
2. a identidade tr(Rhat)=-e_ss/(2a^2), decorrente da conexão linear e da parametrização gamma=e h/2;
3. a redução do coeficiente B obtido de -2 alpha tr(TS) à expressão da Etapa 231;
4. a decomposição do lado geométrico em kernels ordenados Lie e extrínseco;
5. o cancelamento algébrico do bloco direto na definição do resíduo não direto;
6. a presença obrigatória de -dot(B) e a distinção das fronteiras.

**Derivado por reunião das expressões anteriores:** o livro modal de J_Lie, J_ext, A_shift, A_grav e B, com a convenção comum de amplitude tensorial.

**Verificado simbolicamente nesta etapa:** contrações de traço, normalização de B, propriedades TT e organização do resíduo.

**Não demonstrado:** Delta_nd=0; equivalência off-shell dos funcionais completos; cancelamento on-shell; equivalência por redefinição de campos; compatibilidade FLRW global.

## 6. Próximo passo

Expandir Delta_nd para as tríades de 90° e 45° com os canais assinados completos, substituir as restrições lineares em cada slot e comparar os coeficientes independentes de Q_p, dot(Q_p), Q_q e dot(Q_q). Só depois será lícito testar se o resíduo é identidade, combinação das EOM ou termo de fronteira.
