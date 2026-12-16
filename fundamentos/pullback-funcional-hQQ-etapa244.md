# Pullback variacional do funcional tensor–escalar–escalar completo por canal — Etapa 244

> **Corrigendum incorporado na Etapa 251:** os coeficientes estáticos \(m,g_1,g_2\) multiplicam \(h_g\). A forma funcional correta é \(h_gA+B\dot h_g\), e não \(A+B\dot h_g\). A variação tensorial correta é \(A-\dot B\). A derivação abaixo substitui a forma funcional e as equações correspondentes da versão inicial.

## 1. Objetivo e limite

A Etapa 243 separou os suportes em jatos do resíduo estático e das diferenças EOM-proporcionais de \(\dot B\). Esta etapa reconstrói, para um canal ordenado genérico, a dependência funcional conjunta dos blocos \(A_{\rm shift}\), \(A_{\rm grav}\) e \(B\dot h\), substitui as restrições lineares e calcula as equações de Euler–Lagrange reduzidas.

Esta é uma identidade de pullback variacional para um canal com rótulos independentes \(p\ne q\). Não é ainda a soma de todas as tríades de Fourier, nem uma nova derivação dos kernels geométricos.

## 2. Forma independente antes da redução

Agrupamos os coeficientes geométricos:
\[
A=m Q_p\chi_q+g_1\alpha_p\chi_q+g_2\chi_p\chi_q,
\qquad B=b\alpha_p\chi_q.
\]
A ação modal por canal é
\[
\boxed{L_{\rm ind}=h_g A+B\dot h_g.}
\]
Aqui \(m\) representa o coeficiente direto matéria–shift, \(g_1,g_2\) os coeficientes gravitacionais e \(b\) o coeficiente temporal. A dependência temporal explícita dos kernels, se houver, é mantida.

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
O funcional reduzido é
\[
L_{\rm red}=h_g[mQ_p\chi_q+g_1A_pQ_p\chi_q+g_2\chi_p\chi_q]
+bA_pQ_p\chi_q\dot h_g.
\]

## 4. Derivadas independentes e regra da cadeia

Antes do pullback:
\[
E_\alpha=\frac{\partial L}{\partial\alpha_p}
=h_g g_1\chi_q+b\chi_q\dot h_g,
\]
\[
E_{\chi_p}=h_g g_2\chi_q,
\qquad
E_{\chi_q}=h_g(mQ_p+g_1\alpha_p+g_2\chi_p)
+b\alpha_p\dot h_g.
\]
A regra da cadeia completa fornece:
\[
\boxed{
\mathcal E_p=m h_g\chi_q+A_pE_\alpha
+K_pW_pE_{\chi_p}
-\frac{d}{dt}(K_p\dot{\bar\phi}E_{\chi_p})
}
\]
e
\[
\boxed{
\mathcal E_q=K_qW_qE_{\chi_q}
-\frac{d}{dt}(K_q\dot{\bar\phi}E_{\chi_q}).
}
\]
As quantidades \(E\) são avaliadas depois do pullback. O termo adjunto é obrigatório porque \(\chi_k\) depende de \(\dot Q_k\).

Para a variável tensorial:
\[
\boxed{
\mathcal E_h=A_{\rm red}-\frac{dB_{\rm red}}{dt}.
}
\]
O termo estático \(A_{\rm red}\) é indispensável. Se \(p=q\), todas as incidências do mesmo modo devem ser somadas. Para modos conjugados de um campo real, a condição de realidade e a contagem dos graus de liberdade são aplicadas somente depois da variação.

## 5. Verificação simbólica

O verificador corrigido usa coeficientes temporais arbitrários e compara:
1. Euler–Lagrange do funcional reduzido com o pullback das derivadas independentes para \(Q_p\);
2. a mesma igualdade para \(Q_q\);
3. a equação tensorial \(A_{\rm red}-\dot B_{\rm red}\);
4. a necessidade dos termos adjuntos;
5. a soma das contribuições dos dois slots quando \(p=q\).

A identidade é algébrica para funções temporais suaves arbitrárias dentro do ansatz do canal. Ela verifica a regra da cadeia do funcional reconstruído, não os valores independentes de \(m,g_1,g_2,b\).

## 6. Classificação

**Demonstrado:** equivalência entre variar o funcional reduzido e puxar a variação independente pelas restrições para a forma funcional corrigida; equação tensorial \(A-\dot B\); soma dos slots coincidentes.

**Corrigido:** a forma inicial sem \(h_g\) nos termos estáticos e a equação tensorial \(-\dot B\) isolada não representam a variação do funcional definido na Etapa 242.

**Não demonstrado:** soma completa de canais ordenados e conjugados; igualdade entre fonte geométrica ADM e equações variacionais totais; equivalência off-shell/on-shell das ações.

**Em aberto:** soma dos canais com a convenção de realidade das Etapas 233–238 e comparação dos funcionais completos incluindo todos os termos de fronteira.

## 7. Reprodução

\`python verificadores/pullback-funcional-hQQ-etapa244.py\`
