# Pullback variacional do funcional tensor–escalar–escalar completo por canal — Etapa 244

## 1. Objetivo e limite

A Etapa 243 separou os suportes em jatos do resíduo estático e das diferenças EOM-proporcionais de \(\dot B\). A presente etapa dá o próximo passo legítimo: reconstruir, para um canal ordenado genérico, a dependência funcional conjunta dos blocos \(A_{\rm shift}\), \(A_{\rm grav}\) e \(B\dot h\), substituir as restrições lineares e calcular as equações de Euler–Lagrange reduzidas.

Esta é uma identidade de pullback variacional para um canal com rótulos independentes \(p\ne q\). Não é ainda a soma de todas as tríades de Fourier, nem uma nova derivação dos kernels geométricos.

## 2. Forma independente antes da redução

Agrupamos os coeficientes geométricos constantes no tempo do canal em quatro funções de fundo/kernel:
\[
L_{\rm ind}=m Q_p\chi_q+g_1\alpha_p\chi_q
+g_2\chi_p\chi_q+b\alpha_p\chi_q\dot h_g.
\]
Aqui:
- \(m\) representa o coeficiente direto em \(Q_p\chi_q\), incluindo o vértice matéria–shift;
- \(g_1\) representa o coeficiente de \(\alpha_p\chi_q\) do bloco gravitacional;
- \(g_2\) representa o coeficiente de \(\chi_p\chi_q\) do bloco gravitacional;
- \(b\alpha_p\chi_q\) é o coeficiente \(B\) do setor temporal.

Os quatro coeficientes podem depender do canal e dos momentos comóveis; sua dependência temporal explícita, se houver, é mantida. Não se atribuem valores numéricos sem reavaliar a contração geométrica da tríade específica.

## 3. Pullback pelas restrições lineares

Usamos:
\[
\alpha_p=A_pQ_p,\qquad
\chi_k=K_k(\dot{\bar\phi}\dot Q_k+W_kQ_k),
\]
\[
A_p=\frac{\kappa\dot{\bar\phi}}{2H},\quad
K_k=\frac{\kappa a^2}{2Hk^2},\quad
W_k=V_\phi+\frac{\kappa V\dot{\bar\phi}}H.
\]

O funcional reduzido do canal é:
\[
L_{\rm red}=mQ_p\chi_q+g_1A_pQ_p\chi_q
+g_2\chi_p\chi_q+bA_pQ_p\chi_q\dot h_g.
\]
A dependência em \(\dot Q_p\) e \(\dot Q_q\) é preservada através dos shifts \(\chi_p,\chi_q\).

## 4. Derivadas de Euler–Lagrange e regra da cadeia

Defina as derivadas independentes do funcional:
\[
E_\alpha=\frac{\partial L_{\rm ind}}{\partial\alpha_p}
=g_1\chi_q+b\chi_q\dot h_g,
\]
\[
E_{\chi_p}=\frac{\partial L_{\rm ind}}{\partial\chi_p}
=g_2\chi_q,
\]
\[
E_{\chi_q}=\frac{\partial L_{\rm ind}}{\partial\chi_q}
=mQ_p+g_1\alpha_p+g_2\chi_p+b\alpha_p\dot h_g.
\]

A regra da cadeia completa fornece:
\[
\boxed{
\frac{\delta S_{\rm red}}{\delta Q_p}
=m\chi_q+A_pE_\alpha
+K_pW_pE_{\chi_p}
-\frac{d}{dt}(K_p\dot{\bar\phi}E_{\chi_p})
}
\]
e
\[
\boxed{
\frac{\delta S_{\rm red}}{\delta Q_q}
=K_qW_qE_{\chi_q}
-\frac{d}{dt}(K_q\dot{\bar\phi}E_{\chi_q}).
}
\]
Em ambas, as quantidades \(E\) são avaliadas depois do pullback. O termo adjunto é obrigatório porque \(\chi_k\) depende de \(\dot Q_k\).

Para a variável tensorial:
\[
\boxed{
\frac{\delta S_{\rm red}}{\delta h_g}
=-\frac{d}{dt}(bA_pQ_p\chi_q)
=-\dot B_{\rm red}.
}
\]
O resultado preserva a distinção entre a derivada do coeficiente \(B\) e as fronteiras produzidas pela variação de \(B\dot h\).

Se \(p=q\), \(Q_p\) recebe simultaneamente a contribuição dos slots \(\alpha_p,\chi_p\) e a contribuição direta; elas devem ser somadas. Se os rótulos representam modos conjugados de um campo real, a condição de realidade e a contagem dos graus de liberdade devem ser aplicadas somente depois da variação, sem duplicar canais.

## 5. Verificação simbólica

O verificador SymPy usa coeficientes temporais arbitrários e compara:
1. Euler–Lagrange de \(L_{\rm red}\) com o pullback das derivadas independentes para \(Q_p\);
2. a mesma igualdade para \(Q_q\);
3. a equação tensorial com \(-\dot B_{\rm red}\);
4. a necessidade do termo adjunto;
5. a soma das contribuições dos dois slots quando \(p=q\).

A igualdade é algébrica e vale para funções temporais suaves arbitrárias dentro do ansatz do canal. Ela verifica a regra da cadeia do funcional reconstruído, não a correção independente dos valores de \(m,g_1,g_2,b\).

## 6. Classificação

**Demonstrado nesta etapa:** a equivalência entre variar o funcional reduzido e puxar a variação independente pelas restrições, para a forma genérica de canal acima; a expressão tensorial \(-\dot B_{\rm red}\); e a necessidade de somar os slots coincidentes.

**Não demonstrado:** a soma completa de canais ordenados e conjugados; a identificação explícita de \(m,g_1,g_2,b\) para cada geometria; a igualdade entre fonte geométrica ADM e equações variacionais totais; equivalência off-shell/on-shell das ações.

**Em aberto:** inserir os coeficientes geométricos explícitos das tríades 90° e 45° no funcional comum, somar os canais com a convenção de realidade das Etapas 233–238, e comparar os funcionais completos incluindo todos os termos de fronteira.

## 7. Reprodução

\`python verificadores/pullback-funcional-hQQ-etapa244.py\`
