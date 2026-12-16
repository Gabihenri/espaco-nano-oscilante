# Auditoria retroativa do pullback tensor–escalar e estabilidade do resíduo — Etapa 251

## 1. Escopo

A Etapa 250 identificou que a forma funcional da Etapa 244 omitia a amplitude tensorial nos termos estáticos. Esta etapa corrige a documentação e o verificador da Etapa 244 e audita se a conclusão de fonte das Etapas 246–248 depende desse erro de apresentação.

## 2. Corrigendum da Etapa 244

A forma independente correta é
\[
L_{\rm ind}=h_gA+B\dot h_g,
\]
com
\[
A=mQ_p\chi_q+g_1\alpha_p\chi_q+g_2\chi_p\chi_q,
\qquad B=b\alpha_p\chi_q.
\]
Logo
\[
\boxed{\mathcal E_h=A-\dot B.}
\]
A forma antiga \(A+B\dot h_g\) produzia \(-\dot B\) na variação tensorial e omitia exatamente \(A\). O arquivo de fundamento e o verificador da Etapa 244 foram atualizados para refletir a forma correta.

## 3. Auditoria dos dois ordenamentos

Para os dois canais ordenados, preservando coeficientes distintos:
\[
A_{\rm tot}=m_1Q_p\chi_q+g_{11}\alpha_p\chi_q
+m_2Q_q\chi_p+g_{12}\alpha_q\chi_p
+(g_{21}+g_{22})\chi_p\chi_q,
\]
\[
B_{\rm tot}=b_1\alpha_p\chi_q+b_2\alpha_q\chi_p.
\]
O funcional reduzido é \(L=h_gA_{\rm tot}+B_{\rm tot}\dot h_g\), com as restrições \(\alpha_k=A_kQ_k\) e \(\chi_k=K_k(\dot{\bar\phi}\dot Q_k+W_kQ_k)\).

A variação tensorial fornece \(A_{\rm tot}-\dot B_{\rm tot}\). As duas equações escalares coincidem com a regra da cadeia independente, incluindo todas as incidências de cada modo nos slots lapse e shift. O Hessiano modal contém os elementos mistos \((\dot Q_p,\dot Q_q)\), \((\dot Q_p,\dot h_g)\) e \((\dot Q_q,\dot h_g)\) documentados na Etapa 250.

## 4. As Etapas 246–248 permanecem válidas no escopo de fonte

A comparação da Etapa 246 não usa a equação escalar incorreta da Etapa 244. Ela constrói diretamente a fonte variacional
\[
S_{\rm var,nd}=\frac{8\kappa}{a^3}
(A_{\rm shift}+A_{\rm grav}-\dot B),
\]
que é exatamente a variação tensorial do funcional \(h_gA+B\dot h_g\), com \(A=A_{\rm shift}+A_{\rm grav}\). Portanto a correção da Etapa 244 não altera o resíduo de fonte calculado na Etapa 246.

A Etapa 247 decompõe algebricamente esse resíduo pelas EOM escalares; a Etapa 248 substitui as equações de fundo e obtém o coeficiente \(R_{11}\). Essas operações permanecem válidas como análise do resíduo entre fontes nas duas tríades, sob as convenções e kernels explicitados.

**Limite importante:** isso não valida retroativamente a antiga equação escalar derivada da forma incompleta da Etapa 244. Também não demonstra que a soma dos demais setores da ação completa não produza cancelamentos adicionais.

## 5. Conclusões classificadas

**Demonstrado:** o erro da forma funcional antiga da Etapa 244 é exatamente a omissão de \(h_g\) nos termos estáticos; a variação correta é \(A-\dot B\); a regra da cadeia para ambos os modos e os dois ordenamentos é consistente; a fonte variacional usada na Etapa 246 coincide com a variação tensorial correta.

**Mantido no escopo declarado:** resíduo geométrico–variacional das Etapas 246–248 para as duas tríades de controle, incluindo o resultado \(R_{11}>0\) quando \(u\ne0\).

**Não demonstrado:** cancelamento entre todos os setores da ação completa; equivalência funcional global; Hessiano físico total; estabilidade cosmológica ou compatibilidade FLRW global.

## 6. Arquivos atualizados e verificação

A Etapa 244 foi corrigida diretamente em:
- \`fundamentos/pullback-funcional-hQQ-etapa244.md\`
- \`verificadores/pullback-funcional-hQQ-etapa244.py\`

A auditoria da presente etapa é reproduzida por:
\`python verificadores/auditoria-retroativa-pullback-tensor-escalar-etapa251.py\`.

O verificador testa a variação tensorial, a diferença exata em relação à forma antiga, as duas regras da cadeia, os slots ordenados, o Hessiano conjunto e a identificação da fonte usada na Etapa 246.
