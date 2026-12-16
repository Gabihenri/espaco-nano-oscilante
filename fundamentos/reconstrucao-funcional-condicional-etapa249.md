# Reconstrução funcional condicional do resíduo — Etapa 249

## 1. Questão e limite lógico

A Etapa 248 mostrou que o resíduo de fonte persiste genericamente on-shell nas duas tríades de controle. A Etapa 249 pergunta se ele pode ser tratado como termo de fronteira ou cancelado pela variação escalar do funcional associado.

Há uma distinção indispensável: \(\Delta_{\rm nd}\) é uma diferença entre fontes nas equações tensoriais. Para convertê-la em diferença de ações, é preciso conhecer a medida temporal, a normalização da variável tensorial e o sinal com que a fonte entra na ação. Esses dados não podem ser deduzidos apenas da fórmula de \(\Delta_{\rm nd}\). Portanto, não se identifica aqui o funcional candidato com a diferença verdadeira entre as ações completas.

## 2. Funcional candidato com medida explícita

Escreva
\[
\Delta_g=G(t)(HP-\dot P),\qquad
G(t)=\frac{C_g}{a^2},
\]
onde \(C_g=4\sqrt2/5\) para 90° e \(2\sqrt2/5\) para 45°. Para uma medida temporal arbitrária \(\mu(t)dt\), considere apenas como teste condicional
\[
S_{\rm cand}=\int dt\,\mu(t)h_g(t)\Delta_g(t).
\]
Integração por partes dá
\[
S_{\rm cand}=[-\mu h_gGP]_{\rm fronteira}
+\int dt\,J_\mu(t)P(t),
\]
com
\[
\boxed{
J_\mu=\mu GHh_g+\frac{d}{dt}(\mu Gh_g)
=\mu GHh_g+\frac{d(\mu G)}{dt}h_g+\mu G\dot h_g.
}
\]
O bulk depende explicitamente de \(\mu\), \(h_g\) e \(\dot h_g\). Não é possível declarar o candidato uma fronteira independente da medida.

## 3. Pullback e equações escalares do candidato

Usando a Etapa 248:
\[
P=c_1Q_p\dot Q_q+c_3Q_q\dot Q_p+dQ_pQ_q,
\]
o bulk condicional é \(L_{\rm cand,red}=J_\mu P\). Sua variação fornece
\[
\boxed{
\mathcal E^{\rm cand}_p=
J_\mu(c_1-c_3)\dot Q_q+
[J_\mu d-\frac{d}{dt}(J_\mu c_3)]Q_q
}
\]
e
\[
\boxed{
\mathcal E^{\rm cand}_q=
J_\mu(c_3-c_1)\dot Q_p+
[J_\mu d-\frac{d}{dt}(J_\mu c_1)]Q_p.
}
\]
O resultado mostra acoplamentos cruzados de primeira ordem. O Hessiano em relação às velocidades \((\dot Q_p,\dot Q_q)\) é nulo para este candidato isolado: não há termo \(\dot Q_p\dot Q_q\) em \(P\). Isso não significa que a ação escalar total tenha Hessiano nulo; a ação quadrática escalar de fundo fornece seu próprio bloco cinético.

## 4. O que esta etapa permite concluir

1. A fonte residual, multiplicada por \(h_g\) e por uma medida arbitrária, não se torna uma fronteira automaticamente.
2. A parte bulk do candidato gera equações escalares cruzadas que dependem da medida e da evolução tensorial.
3. A comparação dos Hessianos da ação total não pode ser concluída sem a normalização/medida exata da ação tensorial e os demais termos cúbicos.
4. Não se pode alegar cancelamento entre setores apenas porque \(R_{11}\) é positivo: é necessário reconstruir o mesmo funcional, com os mesmos campos independentes, antes da variação.

## 5. Classificação

**Demonstrado:** identidade de integração por partes para medida arbitrária; variações de Euler–Lagrange do funcional candidato; ausência de Hessiano velocidade–velocidade no candidato isolado.

**Não demonstrado:** que \(S_{\rm cand}\) seja a diferença real entre as ações geométrica e variacional; cancelamento com outros blocos; igualdade dos Hessianos da ação completa; equivalência on-shell/off-shell dos funcionais completos.

**Em aberto:** recuperar da ação ADM original a medida e a normalização exatas, incluindo o termo \(h_g\Delta_g\) e os termos escalares/tensoriais restantes, então variar a ação total antes de comparar os Hessianos.

## 6. Verificação

O verificador SymPy testa as duas equações de Euler–Lagrange, os acoplamentos cruzados de primeira ordem, o Hessiano de velocidades e a dependência da integração por partes na medida \(\mu(t)\).

Reprodução: \`python verificadores/reconstrucao-funcional-condicional-etapa249.py\`.
