# Restauração do funcional tensor–escalar e variação conjunta — Etapa 250

## 1. Motivação: correção de consistência

A Etapa 242 define \(A_{\rm shift}+A_{\rm grav}\) como coeficiente estático que multiplica \(h_g\), e \(B\) como coeficiente que multiplica \(\dot h_g\). Logo a estrutura da ação modal é
\[
S^{(3)}_{\rm modal}=\int dt\,[h_g A_{\rm tot}+B_{\rm tot}\dot h_g].
\]
Sua variação tensorial é
\[
\boxed{\frac{\delta S^{(3)}_{\rm modal}}{\delta h_g}
=A_{\rm tot}-\dot B_{\rm tot}.}
\]
Na forma escrita na Etapa 244, os termos estáticos \(mQ_p\chi_q+g_1\alpha_p\chi_q+g_2\chi_p\chi_q\) aparecem sem o fator \(h_g\), enquanto a equação tensorial indicada é apenas \(-\dot B_{\rm red}\). Essa escrita não reproduz a estrutura de ação da Etapa 242. A Etapa 250 restaura o fator \(h_g\) e quantifica a diferença algébrica; não altera retroativamente os resultados geométricos das etapas anteriores.

## 2. Funcional reduzido com os dois slots

Para os dois ordenamentos independentes, escreva
\[
A_{\rm tot}=
m_1Q_p\chi_q+g_{11}\alpha_p\chi_q
+m_2Q_q\chi_p+g_{12}\alpha_q\chi_p
+(g_{21}+g_{22})\chi_p\chi_q,
\]
\[
B_{\rm tot}=b_1\alpha_p\chi_q+b_2\alpha_q\chi_p.
\]
Os coeficientes são os kernels por ordenamento das Etapas 242 e 245; a notação \(1,2\) preserva os slots e não introduz fator de multiplicidade adicional.

O funcional correto para a comparação é
\[
\boxed{
L_{\rm red}=h_g A_{\rm tot}+B_{\rm tot}\dot h_g.
}
\]
As restrições lineares são mantidas como pullback:
\[
\alpha_k=A_kQ_k,\qquad
\chi_k=K_k(\dot{\bar\phi}\dot Q_k+W_kQ_k).
\]

## 3. Equações de Euler–Lagrange

A variação tensorial resulta em
\[
\boxed{\mathcal E_h=A_{\rm tot}-\frac{dB_{\rm tot}}{dt}.}
\]
O termo estático \(A_{\rm tot}\) não pode ser omitido.

Definindo derivadas independentes antes do pullback:
\[
E_{\alpha_p}=h_gg_{11}\chi_q+\dot h_gb_1\chi_q,
\quad
E_{\alpha_q}=h_gg_{12}\chi_p+\dot h_gb_2\chi_p,
\]
\[
E_{\chi_p}=h_g[m_2Q_q+g_{12}\alpha_q+(g_{21}+g_{22})\chi_q]
+\dot h_gb_2\alpha_q,
\]
\[
E_{\chi_q}=h_g[m_1Q_p+g_{11}\alpha_p+(g_{21}+g_{22})\chi_p]
+\dot h_gb_1\alpha_p,
\]
a regra da cadeia fornece
\[
\boxed{
\mathcal E_p=h_gm_1\chi_q+A_pE_{\alpha_p}
+K_pW_pE_{\chi_p}
-\frac{d}{dt}(K_p\dot{\bar\phi}E_{\chi_p})
}
\]
e
\[
\boxed{
\mathcal E_q=h_gm_2\chi_p+A_qE_{\alpha_q}
+K_qW_qE_{\chi_q}
-\frac{d}{dt}(K_q\dot{\bar\phi}E_{\chi_q}).
}
\]
Essas expressões mantêm os dois slots e a contribuição adjunta de \(\chi_k\), que depende de \(\dot Q_k\).

## 4. Hessiano conjunto

Na base de velocidades \((\dot Q_p,\dot Q_q,\dot h_g)\), o funcional possui, genericamente, os elementos mistos
\[
\frac{\partial^2L}{\partial\dot Q_p\partial\dot Q_q}
=h_g(g_{21}+g_{22})K_pK_q\dot{\bar\phi}^{\,2},
\]
\[
\frac{\partial^2L}{\partial\dot Q_p\partial\dot h_g}
=b_2A_qQ_qK_p\dot{\bar\phi},
\qquad
\frac{\partial^2L}{\partial\dot Q_q\partial\dot h_g}
=b_1A_pQ_pK_q\dot{\bar\phi}.
\]
As diagonais são nulas para este funcional cúbico restrito. O Hessiano do setor não direto não é, portanto, o Hessiano nulo do candidato isolado da Etapa 249. Ainda não é o Hessiano da ação total: faltam os setores quadráticos, os demais vértices e a soma completa de Fourier.

## 5. Consequência da omissão

Se os termos estáticos forem escritos sem \(h_g\), a variação em \(h_g\) dá somente \(-\dot B_{\rm tot}\). Com o fator correto, a diferença é exatamente \(A_{\rm tot}\). Assim, a equação tensorial da Etapa 244, na forma publicada, não pode ser usada para reconstruir a fonte completa definida na Etapa 242 sem essa correção de consistência.

## 6. Classificação

**Demonstrado:** variação de \(h_gA_{\rm tot}+B_{\rm tot}\dot h_g\); regra da cadeia para os dois modos após as restrições; diferença \(A_{\rm tot}\) entre a forma com e sem o fator \(h_g\); elementos mistos do Hessiano do funcional modal não direto.

**Não demonstrado:** cancelamento do resíduo geométrico–variacional; equivalência off-shell ou on-shell das ações completas; Hessiano da ação total; estabilidade ou compatibilidade FLRW global.

**Em aberto:** revisar a implementação dos verificadores/derivações das Etapas 244–248 à luz da restauração de \(h_gA\), reconstruir a soma de Fourier com conjugados e acrescentar a ação quadrática e todos os demais vértices antes de classificar o Hessiano físico.

## 7. Verificação

Reprodução:
\`python verificadores/restauracao-funcional-tensor-escalar-etapa250.py\`.

O verificador testa as equações tensorial e escalares, a regra da cadeia e os elementos mistos do Hessiano por diferenciação simbólica exata.
