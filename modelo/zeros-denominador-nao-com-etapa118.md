# Etapa 118 — zeros e degenerescência de (D_L) fora do COM

## 1. Estado inicial
Branch `main`; HEAD inicial verificado: `45a60606a886814c45220cbe6eab016f5c2a34f6`. A Etapa 117 foi relida. Nesta etapa resolvemos (F=0) e (D_L=0) em uma configuração não-COM e determinamos a ordem do zero ao longo da curva on-shell.

## 2. Identidade exata sobre toda a cinemática on-shell do canal
Mantemos (L(p)+L(q)\to T(r)+L(s)), com
[
p+q=r+s,qquad a(|p|+|q|)=b|r|+a|s|.
]
Para o canal interno longitudinal ((0,2)|(1,3)),
[
D_L=(b|r|-a|p|)^2-a^2|q-s|^2.
]
A conservação de energia dá
[
b|r|-a|p|=a(|q|-|s|).
]
Logo, sem qualquer hipótese COM ou colinear,
[
egin{aligned}
D_L
&=a^2left[(|q|-|s|)^2-|q-s|^2ight]\\
&=-2a^2left(|q||s|-q\cdot sight)\\
&=\boxed{-2a^2|q||s|(1-\cos\delta)\leq0},
end{aligned}
]
onde (delta) é o ângulo entre (q) e (s). Esta identidade é válida para momentos (q,s
e0). Portanto, o zero ocorre precisamente quando (q) e (s) são paralelos e apontam no mesmo sentido. Não há zero com orientação antiparalela.

Este é um resultado mais forte que uma busca numérica isolada: descreve exatamente o conjunto de zeros de (D_L) sobre a superfície on-shell deste canal.

## 3. Solução explícita não-COM
Escolhemos eixos de modo que
[
p=(-P,0),qquad q=(Q,0),qquad P>Q>0,
]
e procuramos o zero com (s=(t,0)), (t>0). A conservação de momento fixa
[
r=(-(P-Q+t),0).
]
A conservação de energia torna-se
[
b(P-Q+t)+at=a(P+Q),
]
cuja solução é
[
oxed{t_0=\frac{a(P+Q)-b(P-Q)}{a+b}}.
]
Além disso,
[
|r|=P-Q+t_0=\frac{2aP}{a+b}>0.
]
Se (t_0>0), todas as quatro pernas têm momento não nulo. O momento total incidente é
[
K=(Q-P,0)\ne0,
]
portanto esta solução não pertence ao COM.

Para (a=1/\sqrt3), (b=4/5), (P=1), (Q=7/10):
[
t_0\approx0.5383492306,qquad |r|\approx0.8383492306,
]
com (K_x=-0.3). A configuração é admissível e estritamente não-COM.

## 4. Ordem do zero ao longo da curva on-shell
Fixamos (p,q) acima e escrevemos (s=(t(y),y)). A condição on-shell é
[
F(t,y)=b\sqrt{(P-Q+t)^2+y^2}
+a\sqrt{t^2+y^2}-a(P+Q)=0.
]
No ponto ((t_0,0)),
[
\partial_tF(t_0,0)=a+b>0,qquad
\partial_yF(t_0,0)=0.
]
Pelo teorema da função implícita, existe (t(y)) analítica localmente, e (t'(0)=0). A variável (y) é uma coordenada tangencial regular da curva on-shell; a direção vertical é transversal à semirreta (s=tq/Q).

Pela identidade exata,
[
D_L(y)=2a^2Q\left(t(y)-\sqrt{t(y)^2+y^2}\right).
]
Como (t(y)=t_0+O(y^2)),
[
\boxed{D_L(y)=-\frac{a^2Q}{t_0}y^2+O(y^4).}
]
O coeficiente é estritamente negativo. Assim,
[
D_L(0)=0,\qquad D_L'(0)=0,\qquad
D_L''(0)=-\frac{2a^2Q}{t_0}<0.
]
O zero é quadrático ao longo da curva on-shell, não transversal/simples. Isso não é uma peculiaridade do COM: há uma configuração não-COM explícita com a mesma degenerescência angular, agora caracterizada geometricamente pela colinearidade de (q) e (s).

## 5. Limites da conclusão
A identidade determina o denominador, mas não o numerador (N_L). Ainda não sabemos se (N_L) também se anula no ponto não-COM, em que ordem o faz, nem se a contribuição longitudinal isolada diverge. Tampouco foi somada a amplitude de todos os canais e polarizações. Portanto, não se conclui singularidade da amplitude total nem polo físico.

## 6. Verificação computacional
O verificador `verificadores/verificar_zeros_denominador_nao_com_etapa118.py` confirma:
- a solução colinear on-shell e a não nulidade do momento total;
- a identidade (D_L=-2a^2(|q||s|-q\cdot s));
- a expansão quadrática local e seu coeficiente;
- os valores positivos da configuração numérica escolhida.

A álgebra foi verificada com SymPy nesta sessão. O script foi publicado; não se afirma execução pelo GitHub Actions/CI.

## 7. Classificação
- **Demonstrado:** identidade exata e não positividade de (D_L) em toda a cinemática on-shell deste canal; caracterização do conjunto de zeros por colinearidade paralela de (q,s).
- **Demonstrado:** existe solução não-COM explícita com pernas não nulas; o zero de (D_L) é quadrático ao longo da curva on-shell nessa configuração.
- **Em aberto:** ordem de anulação do numerador no ponto não-COM; comportamento da contribuição longitudinal; soma dos canais/polarizações; interpretação física.
- **Não afirmado:** polo simples, polo físico, divergência da amplitude total ou originalidade.

## 8. Próximo passo
Avaliar os dois vértices cúbicos da Etapa 113 na configuração não-COM explícita. Determinar (N_L(y)) até a primeira ordem não nula e compará-la com (D_L(y)=O(y^2)). Se o numerador não for linear, registrar a ordem correta; não extrapolar o resultado da fatia COM.
