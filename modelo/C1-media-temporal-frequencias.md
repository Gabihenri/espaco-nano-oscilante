# C1 — média temporal, batimentos e degenerescência de frequências

**Escopo:** campo escalar canônico em ponto espacial fixo, patch local/Minkowski. A análise não inclui expansão cosmológica nem equações de Einstein acopladas.

## 1. Problema

Para
\[
\phi(t,\mathbf x)=\sum_a A_a\cos(\mathbf k_a\cdot\mathbf x-\omega_at+\theta_a),
\]
no ponto espacial escolhido, absorvemos \(\mathbf k_a\cdot\mathbf x\) em \(\theta_a\). Definimos \(b_{ai}=A_ak_an_{ai}\), de modo que
\[
G_{ij}(T)=\frac1T\int_{t_c-T/2}^{t_c+T/2}
\partial_i\phi\,\partial_j\phi\,dt
=\sum_{a,b}b_{ai}C_{ab}(T)b_{bj}.
\]

## 2. Covariância temporal exata

Usando \(\sin u\sin v=[\cos(u-v)-\cos(u+v)]/2\), obtemos
\[
C_{ab}(T)=\frac12\cos(\Delta\theta_{ab}-\Delta\omega_{ab}t_c)
\operatorname{sinc}\!\left(\frac{\Delta\omega_{ab}T}{2}\right)
-\frac12\cos(\Sigma\theta_{ab}-\Sigma\omega_{ab}t_c)
\operatorname{sinc}\!\left(\frac{\Sigma\omega_{ab}T}{2}\right),
\]
com \(\operatorname{sinc}(x)=\sin(x)/x\), \(\Delta\omega=\omega_a-\omega_b\), \(\Sigma\omega=\omega_a+\omega_b\), e definições análogas para as fases.

A expressão mostra que a média temporal suprime um termo cruzado quando \(|\Delta\omega|T\gg1\), mas não quando as frequências são degeneradas ou quase degeneradas na janela observada. O termo de soma é suprimido para frequências positivas quando \(\Sigma\omega T\gg1\).

## 3. Limites

**Frequências distintas, janela longa:** se todas as diferenças relevantes satisfazem \(|\omega_a-\omega_b|T\gg1\), então os termos cruzados tendem a zero e \(C_{ab}\to\delta_{ab}/2\). Recupera-se
\[
G\to\frac12\sum_a w_a\mathbf n_a\mathbf n_a^T.
\]

**Frequências degeneradas:** se \(\omega_a=\omega_b\), a diferença de frequência é zero. Para janela longa, o termo de diferença persiste:
\[
C_{ab}\to\frac12\cos(\theta_a-\theta_b).
\]
Portanto, média temporal não equivale a independência de fases.

**Quase degenerescência:** a escala de batimento é \(T_{\rm beat}\sim1/|\Delta\omega|\). Janelas menores que essa escala não resolvem a diferença de frequência e preservam interferência significativa.

## 4. Experimento computacional

Script `verificadores/C1_media_temporal_frequencias.py`; workflow `.github/workflows/C1-media-temporal-frequencias.yml`.
- 24 modos, direções fixas isotropicamente sorteadas e pesos espectrais decrescentes;
- frequências \(\omega_a=1+\delta a\), com \(\delta\in\{0,0.01,0.2\}\);
- janelas temporais \(T\in\{10,50,250\}\);
- comparação da matriz de covariância analítica com quadratura temporal de 32768 pontos;
- comparação adicional da norma dos termos fora da diagonal no caso degenerado e no caso separado.

## 5. Estado epistemológico

**DERIVADO:** expressão exata para a média temporal em janela finita e seus limites de degenerescência.

**TESTÁVEL:** concordância numérica entre quadratura e fórmula analítica nas configurações escolhidas.

**EM ABERTO:** espectro físico de frequências do modelo, evolução das frequências em FLRW, condições de ressonância e efeito da retroação métrica.

Não se infere que o modelo físico tenha frequências degeneradas, nem que a média temporal local seja a média cosmológica apropriada.
