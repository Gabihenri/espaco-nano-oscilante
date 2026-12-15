# Etapa 123 — geometria local do denominador na variedade on-shell

## 1. Objetivo

A Etapa 122 encontrou \(\mathcal M_{\rm árvore}\sim C/y\) ao longo de uma curva on-shell coplanar. Isso, por si só, não distingue uma singularidade transversal de uma aproximação tangencial a um conjunto degenerado. Nesta etapa introduzimos uma segunda coordenada cinemática independente e estudamos o denominador longitudinal do canal \((0,2)|(1,3)\).

## 2. Família on-shell bidimensional

Mantemos \(a=1/\sqrt3\), \(b=4/5\), \(P=1\), \(Q=0.7\), e variamos:
- \(y\): componente transversal do momento final \(s\);
- \(\delta\): ângulo do momento incidente \(q\) em relação ao eixo \(x\).

Os momentos de entrada são
\[
p=(-P,0),\qquad q=(Q\cos\delta,Q\sin\delta),
\]
e escolhemos
\[
s=(t,y),\qquad
-r=(P-Q\cos\delta+t,\,-Q\sin\delta+y).
\]
A variável \(t=t(y,\delta)\) é determinada pela conservação de energia:
\[
b\sqrt{(P-Q\cos\delta+t)^2+(-Q\sin\delta+y)^2}
+a\sqrt{t^2+y^2}=a(P+Q).
\]
A solução local é única pela condição de gradiente não nulo já demonstrada na Etapa 117. Assim, \(y\) e \(\delta\) são coordenadas independentes nesta carta cinemática local.

Para o canal longitudinal \((0,2)|(1,3)\):
\[
\mathbf Q_{02}=(Q\cos\delta-t,\ Q\sin\delta-y),
\]
\[
\Omega_{02}=b\sqrt{(P-Q\cos\delta+t)^2+(-Q\sin\delta+y)^2}-aP,
\]
\[
D_L(y,\delta)=\Omega_{02}^2-a^2|\mathbf Q_{02}|^2.
\]

## 3. Hessiana no ponto de referência

No ponto \((y,\delta)=(0,0)\), a derivada de primeira ordem é nula. A Hessiana calculada com solução on-shell não truncada é:
\[
H=
\begin{pmatrix}
\partial_y^2D_L & \partial_y\partial_\delta D_L\\
\partial_\delta\partial_yD_L & \partial_\delta^2D_L
\end{pmatrix}_{(0,0)}
=
\begin{pmatrix}
-0.8668474666267094972 & 0.4666666666666666667\\
0.4666666666666666667 & -0.2512296409254656295
\end{pmatrix}.
\]
O determinante é numericamente zero à precisão de 60 dígitos. A forma quadrática tem posto um, não dois:
\[
D_L^{(2)}(y,\delta)
=-0.4334237333133547486
\left(y-t_0\delta\right)^2,
\]
\[
t_0=0.5383492305545692061\ldots.
\]
Logo, a segunda coordenada não produz uma forma quadrática definida negativa. Existe uma direção nula da Hessiana, \(y=t_0\delta\).

## 4. Verificação ao longo da direção nula

Resolvendo a equação de energia numericamente sem truncamento e avaliando \(D_L(t_0\delta,\delta)\), obtemos:
\[
D_L(t_0\delta,\delta)=O(\delta^6)
\]
nos testes numéricos realizados. A razão \(D_L/\delta^6\) aproxima:
\[
-0.0458289\ldots
\]
para \(\delta\) pequeno. Isto indica que o termo quadrático se anula nessa direção e que os termos de ordem superior passam a controlar o denominador.

Não se afirma que \(y=t_0\delta\) seja o conjunto exato \(D_L=0\), nem que a ordem seis seja a ordem líder rigorosa. A curva nula exata pode ter correções \(y=t_0\delta+c_2\delta^2+\cdots\), que esta etapa não determinou.

## 5. Interpretação

O resultado corrige uma possível leitura excessiva da Etapa 122. A divergência \(1/y\) não pode ser interpretada simplesmente como um polo transversal ordinário com denominador quadrático positivo-definido em duas coordenadas. A Hessiana é degenerada: há uma direção cinemática independente na qual o termo quadrático desaparece.

Isso não resolve ainda a natureza da singularidade da amplitude. É necessário:
1. calcular a curva exata \(D_L=0\) na carta \((y,\delta)\);
2. expandir o numerador longitudinal nessa carta;
3. determinar o comportamento da amplitude em direções genéricas e ao longo da curva degenerada;
4. incluir a geometria dos demais canais e o contato na mesma carta.

## 6. Verificação reproduzível

O script \`verificadores/verificar_geometria_denominador_etapa123.py\` resolve a conservação de energia em cada ponto, calcula a Hessiana por diferenciação de alta precisão, testa a forma quadrática de posto um e verifica a escala observada ao longo da direção nula. A execução usa mpmath com 60 dígitos.

## 7. Classificação

**Estabelecido numericamente com alta precisão nesta carta:** a Hessiana do denominador longitudinal tem posto um; a forma quadrática é proporcional a \((y-t_0\delta)^2\); ao longo da direção nula, os testes exibem supressão até ordem aparente \(\delta^6\).

**Ainda em aberto:** conjunto exato \(D_L=0\), coeficiente rigoroso de ordem superior, numerador em duas variáveis e limite da amplitude completa em direções independentes.

**Não afirmado:** polo físico simples, singularidade transversal genérica, universalidade ou originalidade.

## 8. Próxima etapa

Determinar simbolicamente ou por expansão implícita de ordem superior a curva \(D_L=0\) na carta \((y,\delta)\), em vez de seguir apenas a direção nula linear da Hessiana. Em seguida, avaliar o numerador longitudinal sobre essa curva e fora dela.
