# Realidade dos modos de Fourier e regra da cadeia em coordenadas reais — Etapa 233

## 1. Objetivo e escopo

A Etapa 232 derivou a regra da cadeia funcional para um canal ordenado, deixando em aberto a soma completa e a realidade dos modos. Aqui isolamos o efeito da condição de realidade em um par de canais relacionado por inversão simultânea dos vetores de onda.

Não reconstruímos nesta etapa a soma ADM completa nem fixamos fatores de simetria para todos os canais. A conclusão é sobre a estrutura algébrica do par conjugado e sobre o pullback das restrições lineares quando os graus de liberdade independentes são coordenadas reais.

## 2. Convenções de realidade

Para campos espaciais reais, adotamos:
\[
Q_{-\mathbf k}=Q_{\mathbf k}^{*},\quad
\chi_{-\mathbf k}=\chi_{\mathbf k}^{*},\quad
\alpha_{-\mathbf k}=\alpha_{\mathbf k}^{*},\quad
h_{-\mathbf g}=h_{\mathbf g}^{*}.
\]
Escolhemos uma base de polarização compatível com a realidade,
\[
e_{ij}(-\mathbf g)=e_{ij}(\mathbf g)^{*}.
\]
Para polarizações lineares reais, isso se reduz a uma base par sob inversão. A contração satisfaz
\[
C_{-\mathbf g,-\mathbf s}
=e_{ij}(-\mathbf g)(-s_i)(-s_j)
=C_{\mathbf g\mathbf s}^{*}.
\]
Os coeficientes de fundo são reais; os coeficientes das restrições dependem de \(k^2\) e são pares.

As restrições da Etapa 232 preservam a realidade:
\[
\alpha_{-\mathbf k}=A_kQ_{-\mathbf k}
=(A_kQ_{\mathbf k})^{*}=\alpha_{\mathbf k}^{*},
\]
\[
\chi_{-\mathbf k}
=K_k[\dot{\bar\phi}\dot Q_{-\mathbf k}+W_kQ_{-\mathbf k}]
=\chi_{\mathbf k}^{*}.
\]

## 3. Par conjugado do canal B

Escreva o termo de um canal ordenado como
\[
L_{+}=B_{\mathbf g\mathbf r\mathbf s}\dot h_{\mathbf g},
\qquad
B_{\mathbf g\mathbf r\mathbf s}
=-\frac{a}{4\kappa}C_{\mathbf g\mathbf s}
\alpha_{\mathbf r}\chi_{\mathbf s},
\]
com \(\mathbf g+\mathbf r+\mathbf s=0\). Sob inversão simultânea,
\[
(\mathbf g,\mathbf r,\mathbf s)\mapsto
(-\mathbf g,-\mathbf r,-\mathbf s),
\]
as condições acima implicam
\[
B_{-\mathbf g,-\mathbf r,-\mathbf s}=B_{\mathbf g\mathbf r\mathbf s}^{*},
\qquad L_{-}=L_{+}^{*}.
\]
Assim, o par contribui
\[
L_{\rm par}=L_{+}+L_{-}=2\operatorname{Re}L_{+},
\]
e a contribuição é real. O canal isolado não precisa ser real.

A soma completa sobre a rede de Fourier já contém os dois membros do par. Se a soma for reescrita escolhendo apenas um representante de cada órbita \(\{\mathbf k,-\mathbf k\}\), deve-se inserir explicitamente \(L_++L_-\). A condição de realidade, por si só, não autoriza multiplicar essa contribuição por outro fator \(1/2\). Modos auto-conjugados exigem tratamento próprio; o modo homogêneo do shift é excluído pela inversão do Laplaciano no modelo adotado.

## 4. Coordenadas reais e pullback

Para um representante de cada par:
\[
Q_{\mathbf k}=x_{\mathbf k}+iy_{\mathbf k},
\qquad Q_{-\mathbf k}=x_{\mathbf k}-iy_{\mathbf k}.
\]
Os graus independentes são \(x\) e \(y\), não os dois coeficientes complexos tratados como independentes.

Representamos o par conjugado por coordenadas reais:
\[
\alpha=x_\alpha+iy_\alpha,\quad
\alpha^*=x_\alpha-iy_\alpha,
\]
\[
\chi=x_\chi+iy_\chi,\quad
\chi^*=x_\chi-iy_\chi.
\]
Com coeficientes reais \(A,K,p,W\), as restrições são
\[
x_\alpha=Ax_r,\quad y_\alpha=Ay_r,
\]
\[
x_\chi=K(p\dot x_s+Wx_s),\quad
y_\chi=K(p\dot y_s+Wy_s).
\]
Para cada coordenada real, a regra da cadeia dá
\[
\frac{\delta S_{\rm red}}{\delta x_r}
=A\mathcal E_{x_\alpha},\qquad
\frac{\delta S_{\rm red}}{\delta y_r}
=A\mathcal E_{y_\alpha},
\]
\[
\frac{\delta S_{\rm red}}{\delta x_s}
=KW\mathcal E_{x_\chi}
-\frac{d}{dt}(Kp\mathcal E_{x_\chi}),
\]
\[
\frac{\delta S_{\rm red}}{\delta y_s}
=KW\mathcal E_{y_\chi}
-\frac{d}{dt}(Kp\mathcal E_{y_\chi}).
\]
As quantidades \(\mathcal E\) são derivadas de Euler–Lagrange do funcional do par em relação às coordenadas independentes reais. O termo derivativo adjunto permanece em ambas as componentes do shift.

## 5. Verificação simbólica

O verificador SymPy:
1. constrói um canal e seu conjugado por inversão simultânea;
2. testa que o segundo é o conjugado complexo do primeiro e que a soma do par é real;
3. compara a variação após a substituição das restrições com o pullback em coordenadas reais;
4. testa separadamente as componentes real e imaginária do lapse e do shift;
5. confirma que omitir o termo derivativo adjunto do shift falha;
6. distingue soma na rede completa de soma por representantes de pares.

A CI verifica identidades algébricas gerais para coeficientes temporais reais, não uma soma numérica de todos os canais da ação ADM.

## 6. Conclusões e limites

**Demonstrado neste par de canais:** a inversão simultânea dos vetores produz o canal conjugado; a soma do par é real; as restrições lineares preservam a condição de realidade; e a regra da cadeia da Etapa 232 vale separadamente para as coordenadas reais e imaginárias.

**Convenção explicitada:** não se introduz um fator adicional \(1/2\) apenas por impor realidade quando a soma original percorre a rede completa de Fourier. A passagem para representantes de pares deve preservar exatamente a contagem da soma original.

**Em aberto:** soma completa de tríades ordenadas e não ordenadas, canais coincidentes ou auto-conjugados, normalização global da ação Fourier incluindo convenções de volume, e variação da ação ADM total. Nada nesta etapa prova equivalência cosmológica FLRW global ou uma previsão observável.

## 7. Reprodução

Executar o verificador verificadores/realidade-fourier-pullback-etapa233.py.
